# Dice Roller

A tiny single-page dice roller (`index.html`, no dependencies, no build step).

- Tap **Roll** (or press Space/Enter) to roll; choose 1–6 dice with − / +.
- Two visuals, switchable at the top (the choice is remembered): **Dice** with pips, or a
  roulette-style **Wheel** with 24 pockets (each number 1–6 four times) that spins down under a
  pointer.
- **Shake to roll:** on phones with a motion sensor, shaking the device rolls the dice
  (Chrome on Android works without a permission prompt; on iPhone the first tap on
  Roll asks for motion access).
- Shake detection needs a secure context (HTTPS or `localhost`). Served over plain
  `http://<LAN-IP>`, the button works but shaking does not.

## Local server

| Batch file              | Server                         | Port |
|-------------------------|--------------------------------|------|
| `start_dice_server.bat` | `py dice_roller_server.py 8010` | 8010 |

The batch file opens PowerShell in this folder with the command in the clipboard:
paste it, press Enter, then open <http://localhost:8010/>.

## Hosting

Live at <https://timo-riske.github.io/dice-roller/> (GitHub Pages, served from `main`, repo root;
every push to `main` redeploys within about a minute).
