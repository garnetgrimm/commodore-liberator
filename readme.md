# Commodore Liberator

## Credit

Full credit to Jose Briones for [the original guide](https://docs.google.com/document/d/1Ug6vrUbd20VlOhH7UJeF6hAOgBDTiB6HJFipwhPTuX4/edit?tab=t.0#heading=h.39gfye38hu3c) this repo is based on.

Before I get up on my soapbox, I would like to acknowledge that my perspective differs significantly:

> I hope Commodore patches this and makes it harder to install apps, that’s why I am releasing this to the public so they can see it and patch it.

## Soap box

I would also like to say that I greatly respect what Peri and co. have done to revive the Commodore brand. Furthermore, I think they've actually created a beautiful and elegant device that I would love to use as my daily driver. That being said, I find it gravely disappointing that they have gone through such extensive lengths to lock the phone down. As something of a luddite myself, I really do appreciate the emphasis on mindfulness. However, I ultimately believe it should be *my choice* what mindfulness means to me, and personally I find it fairly demeaning that they don't believe I'm capable of maintaining that for myself on this device. 

Most importantly, I feel that locking down the phone's bootloader is a complete betrayal of the DIY, hack-it-yourself community that inspired Peri to revive the brand in the first place. Truthfully, I purchased the device primarily as a challenge. The optimist in me believes this product was one big test to see if the spirit of hacking is still alive, but the pessimist in me thinks that, if that were true, they would have unlocked the bootloader. Maybe someday soon I'll figure out how to unlock it. For now, I will have to settle for the satisfaction of using my commodore callback unrestricted. 

## Usage

The Python helper opens one interactive root shell, so you can run commands without reconnecting for each operation.

1. On your phone, go to **Settings → System → Developer mode**, turn it on, and set a Developer password.
2. Make sure **Remote connection** is enabled, and note the phone's IP address.
3. On your PC, open a terminal in the folder containing `liberate.py` and run:

   ```sh
   python3 liberate.py 192.168.2.15
   ```

   Replace `192.168.2.15` with your phone's IP address. On Windows, use `py` instead of `python3` if that's how Python is installed:

   ```powershell
   py liberate.py 192.168.2.15
   ```
4. Enter your Developer password at both prompts: first to connect over SSH, then again for root access. The helper opens an interactive shell and lists these commands:

   - `allow_web`
   - `allow_open`
   - `allow_install`
   - `allow_all` (runs all three allow commands)
   - `status`
   - `reset`
   - `reboot`
   - `exit`