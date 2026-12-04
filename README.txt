SCHNOECKEL THE DESTROYER — V13.0 POLICE & HEALTH
Playable development build / December 2026

PLAY
Extract the ZIP and open index.html in a recent browser. The generated HTML
contains all code and assets. No installation or network connection required.
The three existing modes are unchanged: Classic (60 seconds), Endless (no timer;
finish via pause menu), Food Rush (30 seconds initially, positive food extends
remaining time by 1.5 seconds per point, maximum 60 seconds remaining).

CONTROLS
WASD / arrows: move. Hold Shift to sprint, with a rechargeable stamina bar.
Mouse click: aim and shoot a hamburger. Space: shoot forward.
E: smash nearby food cart. Escape: pause. Touch: direction buttons, hold RUN,
tap city to shoot, tap SMASH CART when nearby. Eating is automatic.

EXPLORATION
168 blocks (14 x 12) across a 5040 x 4320 game-unit city, versus V11's 72 blocks.
Five districts: North Market, Downtown, West Residential, East End, South Gardens.
Different building heights/palettes, more gardens, roadside parking, planters,
and 58 moving vehicles. 292 starting pedestrians, plus security as chaos rises.
Camera is closer; pedestrians steer toward reachable local destinations and
look ahead to avoid obstacles. This is a stylized city, not a real-world scale map.
263 possible food search sites in the current city layout, located by takeaway
entrances, benches, alleys and picnic paths. Each round starts with up to 65
loose foods across the whole city, plus a random subset of food carts. A starter
burger is guaranteed near a takeaway at the starting junction. The map provides
street layout and general district clues, not exact food, cart or NPC positions.
Restocks use existing search sites away from the player, not arbitrary drops.
Sprinting increases current movement speed by 38%, drains stamina in about 3.5
seconds, and restores it in about 6 seconds at rest or normal speed.

COMBAT AND PROGRESSION
Shots cost one burger and two points. Burgers +2, sausages +1, pizza +3,
broccoli and watermelon -5. Golden burger +15, 3 ammo, speed boost. Each
pedestrian can be hit once, dropping a burger and pizza, sometimes a third food,
then falls and disappears. Smash carts with E or a projectile for three foods.
Three carts smashed earns +8 points. Existing chaos, combo, security, XP,
outfits, achievements, personal bests, and sound effects are retained.
Progress saves when a round finishes, subject to browser storage availability.
The same storage keys are preserved from V11. Different file paths/browser
profiles may not share storage. V12 files were not modified.

V13 SURVIVAL
Start each round with 100 HP. Health never regenerates; food does not heal.
Police no longer deduct food points or chaos. Officers have a red pulsing beacon,
a visible warning and 0.38-second wind-up, followed by a swing and recovery.
A successful strike deals 15 HP; seven hits defeat the player. A swing can miss
if you move out of reach, behind the officer, or behind an obstacle. A knocked-down
officer cannot strike. The HUD shows health, damage feedback and final health.
Zero health ends the round in all existing modes. The original city is unchanged.
For GitHub Pages, upload the generated index.html to the repository root.

BUILD
Editable modular source and assets are included. Run python build.py to generate
standalone index.html. No third-party JavaScript dependencies.

VERIFICATION
Node syntax checks; Chromium tests with embedded HTML and Canvas fallback.
V11 regression suite checks mode timers, pause, projectile hits, one-hit rewards,
cart rewards, XP, outfit selection, achievements and simulated save restoration.
V13 tests verify 100 initial HP, exact damage and no food deduction, attack
wind-up/recovery, dodge and knockdown cancellation, no healing, pause, defeat
in all three modes, and desktop/mobile HUD. V11 and V12 regressions passed.
V12 tests check 12 randomized rounds, starter burgers, valid search locations,
food cap, distant restock policy, sprint speed/stamina, mobile controls and JS
errors. Tests require Playwright and Chromium (path /usr/bin/chromium in test
scripts). Direct local-file navigation and WebGL hardware testing were unavailable
in this environment. Actual GPU frame rate, audible sound quality and local-file
storage behavior are unverified. Canvas fallback can show depth sorting artifacts.

SCOPE
This is an improved playable prototype, not a commercial-quality finished game.
Procedural low-poly architecture, local pedestrian steering (not navmesh AI),
no building interiors or realistic vehicle physics. No new game modes added.
