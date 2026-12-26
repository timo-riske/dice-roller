# Dice Roller

A tiny single-page dice roller (`index.html`, no dependencies, no build step).

- Tap **Roll** (or press Space/Enter) to roll; choose 1–6 dice with − / +.
- Two visuals, switchable at the top (the choice is remembered): **Dice** with pips, or a
  roulette-style **Wheel** with 24 pockets (each number 1–6 four times) that spins down under a
  pointer.
- **Game mode** (one device passed from player to player; "Start a game"). Each turn is one
  roll of one die/wheel. So far only round 1 is implemented:
  - **Round 1:** players take turns until everyone has rolled a six. In the first go-around each
    player enters their name before rolling; right after a roll the next player can enter theirs.
    When the phone is back with the first player, they tap "I'm <first player> again". From then on
    players who already have a six are skipped (shown green in the player list). At the end the
    app lists the order in which players got their six.
  - The game is saved in the browser (`localStorage`), so a reload doesn't lose it.
  - **Settings (⚙, top right) → "Hand-over step between players"** (on by default):
    - on: after each roll, tap "Pass the phone to …"; a shake then only rolls once the new player
      has held the phone still for about a second, so the handover doesn't roll by accident;
    - off: the next player's turn starts as soon as the die lands, and the next shake rolls.
  - One long shake rolls only once: shaking must pause for about a second before it counts again.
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
