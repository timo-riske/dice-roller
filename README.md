# Dice Roller

A tiny single-page dice roller (`index.html`, no dependencies, no build step).

- **German and English:** chosen automatically from the phone's language, switchable in ⚙ → Sprache/Language.
- Tap **Roll** (or press Space/Enter) to roll; choose 1–6 dice with − / +.
- Two visuals, switchable at the top (the choice is remembered): **Dice** with pips, or a
  roulette-style **Wheel** with 24 pockets (each number 1–6 four times) that spins down under a
  pointer.
- **Game mode** (one device passed from player to player; "Start a game"). Each turn is one
  roll of one die/wheel. "Start a game" (and "New game") first asks how the names are entered:
  - **Names at first roll:** in the first go-around each player enters their name before rolling;
    right after a roll the next player can enter theirs. When the phone is back with the first
    player, they tap "I'm <first player> again".
  - **Enter names now:** all players are typed in before the game, in the order of play (↑ ↓ to
    reorder, ✕ to remove; at least 2). The game knows the order from the first roll. The list is
    prefilled with the players of the current game or the last list entered.

  The choice is remembered for the next game.
  - **Round 1:** players take turns until everyone has rolled a six. Players who already have a
    six are skipped (shown green in the player list). At the end the app lists the order in which
    players got their six.
  - **Round 2** (timer, length in the settings, default 5 min): the phone goes around in the same
    order, now with every player, starting with the player after the one who finished round 1
    last. Whenever a good number comes up, the screen flashes green and shows "Pass the gifts
    around!" for a few seconds. Rolling only works while the timer runs (Start/Pause/Resume); a roll under way when
    time runs out still counts.
  - A 🎁 above the player list tracks player 1's gift: it starts at player 1 and moves one player on
    with every pass. The round only ends once every player has had every gift (their own included)
    and the gifts aren't back where they started: with N players at least N + 1 passes, and never
    on a multiple of N. If that isn't reached when time is up, **overtime** runs until it is.
  - **Round 3** (timer, length in the settings, default 5 min): continues the turn order with the
    player after the one who rolled last in round 2. On a good number the screen flashes green and
    shows "X may swap their gift with anyone!". Each player's swaps are counted (badge in the player
    list); when time is up, the game ends with a luck ranking. No overtime.
  - **On a phone:** starting a game switches to full screen (with a full-screen button next to ⚙ if
    it was left, e.g. after a reload) and keeps the screen on. During a game the page is exactly
    one screen tall: the die/wheel shrinks to the space left, so all buttons stay visible; the
    Dice/Wheel choice moves into ⚙. Pull-to-refresh is blocked while playing.
  - **Portrait/landscape** is switched by hand with the corner button (shown in full screen; Android
    only allows locking the orientation there), never by turning the phone, so passing it around
    doesn't flip it. Landscape puts the die on the left and everything else on the right, which
    fills the TV when mirroring the phone to a Chromecast.
  - The game is saved in the browser (`localStorage`), so a reload doesn't lose it.
  - **Settings (⚙, top right) → "Hand-over step between players"** (on by default):
    - on: after each roll, tap "Pass the phone to …"; a shake then only rolls once the new player
      has held the phone still for about a second, so the handover doesn't roll by accident;
    - off: the next player's turn starts as soon as the die lands, and the next shake rolls.
  - **Settings → "Good numbers"** (default: 6 only): the numbers that finish a player in round 1.
    Texts adapt ("Everybody has rolled a 5 or 6 already"); results show each player's number.
  - One long shake rolls only once: shaking must pause for about a second before it counts again.
- **Shake to roll:** on phones with a motion sensor, shaking the device rolls the dice
  (Chrome on Android works without a permission prompt; on iPhone the first tap on
  Roll asks for motion access).
- Shake detection needs a secure context (HTTPS or `localhost`). Served over plain
  `http://<LAN-IP>`, the button works but shaking does not.

## Showing the game on a TV (Chromecast)

The phone stays the controller; a Chromecast shows a big TV view (die or wheel on the left,
round, timer, players and prompts on the right, the green flash and banners on a good number).

- Tap the **Cast icon** at the top right (next to ⚙; shown only when a Chromecast is on the same
  network) and pick the TV. Works from Chrome on Android and Chrome on a computer.
- The TV page is our own Cast app: `tv/index.html`, registered in the Google Cast SDK Developer
  Console as Custom Receiver **802C06C3** (published, so any Chromecast can run it; the receiver
  URL is <https://timo-riske.github.io/dice-roller/tv/>).
- The phone sends the TV the current view after every change (texts already translated) and
  every roll with its result and timing, so the TV animates the same roll at the same time.
  Channel: `urn:x-cast:dice-roller`. The TV counts the timer down by itself between updates.
- While casting, the phone pings the TV every 2 s and shows the round trip at the bottom left
  (`TV <last> ms · max <highest of the last 30 s> ms`). As soon as the phone starts moving it sends
  an extra ping, so Wi-Fi on both devices is awake before the roll goes out (Wi-Fi power saving
  otherwise delays the first message after a pause).
- Mirroring the whole phone screen also works (use landscape, see above) but lags more.
- `tv-test/` holds the test pages used to find this route (Presentation API, Cast app launch,
  connection and round-trip time to our Cast app).

## Local server

| Batch file              | Server                         | Port |
|-------------------------|--------------------------------|------|
| `start_dice_server.bat` | `py dice_roller_server.py 8010` | 8010 |

The batch file opens PowerShell in this folder with the command in the clipboard:
paste it, press Enter, then open <http://localhost:8010/>.

## Hosting

Live at <https://timo-riske.github.io/dice-roller/> (GitHub Pages, served from `main`, repo root;
every push to `main` redeploys within about a minute).
