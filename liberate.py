#!/usr/bin/env python3
"""Back up, check, restore, or reboot a Sailfish OS phone over SSH."""

import re
import subprocess
import sys

REMOTE_SCRIPT = """BASE=/home/defaultuser/.local/share/callback-liberator

setup_base() {
    mkdir -p "$BASE" && chown defaultuser "$BASE" && chmod 700 "$BASE"
}

backup() {
    if [ ! -f "$2" ]; then
        cp -p "$1" "$2" || return 1
    fi
}

allow_web() {
    mkdir -p /etc/systemd/resolved.conf.d || return 1
    : > /etc/commodore-empty-blocked-domains.txt || return 1
    printf '[Resolve]\\nBlockedDomainFile=/etc/commodore-empty-blocked-domains.txt\\n' > /etc/systemd/resolved.conf.d/70-feature-commodore.conf || return 1
    systemctl restart systemd-resolved
}

allow_open() {
    setup_base || return 1
    backup /usr/libexec/sailfish-desktop-audit "$BASE/sailfish-desktop-audit" || return 1
    cat > /usr/libexec/sailfish-desktop-audit <<'EOF' || return 1
#!/bin/sh
printf '%s\\n' '{"outcome":"no-objection","packageName":"","reason":"policy-accepted","version":1}'
exit 0
EOF
    chmod 755 /usr/libexec/sailfish-desktop-audit || return 1
}

allow_install() {
    setup_base || return 1
    backup /usr/libexec/sailfish-verified-auditor "$BASE/sailfish-verified-auditor" || return 1
    cat > /usr/libexec/sailfish-verified-auditor <<'EOF' || return 1
#!/bin/sh
exit 0
EOF
    chmod 755 /usr/libexec/sailfish-verified-auditor || return 1
}

allow_all() {
    allow_web && allow_open && allow_install
}

status() {
    if [ -f /etc/commodore-empty-blocked-domains.txt ] || [ -f /etc/systemd/resolved.conf.d/70-feature-commodore.conf ]; then echo "allow-web: ran"; else echo "allow-web: not run"; fi
    if [ -f "$BASE/sailfish-desktop-audit" ]; then echo "allow-open: ran"; else echo "allow-open: not run"; fi
    if [ -f "$BASE/sailfish-verified-auditor" ]; then echo "allow-install: ran"; else echo "allow-install: not run"; fi
}

reset() {
    if [ ! -f /etc/commodore-empty-blocked-domains.txt ] && [ ! -f /etc/systemd/resolved.conf.d/70-feature-commodore.conf ] && [ ! -f "$BASE/sailfish-desktop-audit" ] && [ ! -f "$BASE/sailfish-verified-auditor" ]; then echo "Nothing to reset" >&2; return 1; fi
    if [ -f /etc/commodore-empty-blocked-domains.txt ] || [ -f /etc/systemd/resolved.conf.d/70-feature-commodore.conf ]; then
        rm -f /etc/commodore-empty-blocked-domains.txt /etc/systemd/resolved.conf.d/70-feature-commodore.conf || return 1
        systemctl restart systemd-resolved || return 1
    fi
    if [ -f "$BASE/sailfish-desktop-audit" ]; then cp -p "$BASE/sailfish-desktop-audit" /usr/libexec/sailfish-desktop-audit || return 1; fi
    if [ -f "$BASE/sailfish-verified-auditor" ]; then cp -p "$BASE/sailfish-verified-auditor" /usr/libexec/sailfish-verified-auditor || return 1; fi
    echo "Reset complete."
}

reboot() {
    setup_base || return 1
    systemctl reboot
}

help() {
    printf '%s\\n' \
        "Available commands:" \
        "  allow_web      Enable the web configuration" \
        "  allow_open     Replace the desktop auditor" \
        "  allow_install  Replace the verified auditor" \
        "  allow_all      Run all allow commands" \
        "  status         Show current configuration state" \
        "  reset          Remove web files and restore auditor backups" \
        "  reboot         Reboot the phone" \
        "  exit           Leave this shell"
}

if [ "${PHONE_SSH_CHECK_INTERACTIVE:-}" = "1" ]; then
    help
else
    PHONE_SSH_CHECK_INTERACTIVE=1
    export PHONE_SSH_CHECK_INTERACTIVE
    ENV=$0
    export ENV
    exec /bin/sh -i
fi
"""

def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <host>", file=sys.stderr)
        return 2
    host = sys.argv[1]
    if not re.fullmatch(r"[A-Za-z0-9.:-]+", host):
        print("Invalid host.", file=sys.stderr)
        return 2

    remote = f"""script_path=$(mktemp /tmp/phone-ssh-check.XXXXXX) || exit 1
cat > "$script_path" <<'PHONE_SSH_CHECK_EOF'
{REMOTE_SCRIPT}
PHONE_SSH_CHECK_EOF
chmod 700 "$script_path" || exit 1
devel-su /bin/sh "$script_path"
result=$?
rm -f "$script_path"
exit "$result"
"""
    try:
        return subprocess.run(
            ["ssh", "-tt", "-o", "BatchMode=no", f"defaultuser@{host}", remote]
        ).returncode
    except OSError as error:
        print(f"Could not start SSH: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
