# art gate results (gate v2, lab/tools/gate_beats.py), 2026-10-11

first run of gate v2 on the story beats (every earlier "pass" was gate v1). frames: `node tools/beats.mjs --at 0.1,0.5,0.8,0.9` (1280x800 page screenshots, live boil), measured INSIDE the panel; figure-only: `shot.mjs --scene hatch` at walk t 0.3 and 0.9. reproduce: `python3 -I lab/tools/gate_beats.py lab/shots/gate-beats2 lab/shots/gate-figure-0.3.png lab/shots/gate-figure-0.9.png`.

first run (before fixes): 3 fails. fog black 40.6 / 35.5 (calm band 25-33: the ink sky over a low fog), night plate 86.3 at 0.9 (the top gouges were still open when the red panel slid in). fixes in lab/src/scenes/story.js: fog beat fogAmp 0.46 (swept 0.32-0.5), night gouge ramp -0.55 + 2.94k (closes the top at k = 0.8). second run below: all hard checks pass.

| beat | at | check | value | band | verdict |
|---|---|---|---|---|---|
| title | 0.1 | grey areas | 0.0 | 0-6 | PASS |
| title | 0.1 | crosshatch region | 1 | 0-12 | PASS |
| title | 0.1 | black in-panel | 66.2 | 62-72 | PASS |
| title | 0.1 | info: black / white / spot / solid | 66.2 / 33.1 / 0.0 / 99.2 |  |  |
| title | 0.5 | grey areas | 0.0 | 0-6 | PASS |
| title | 0.5 | crosshatch region | 4 | 0-12 | PASS |
| title | 0.5 | black in-panel | 63.7 | 62-72 | PASS |
| title | 0.5 | info: black / white / spot / solid | 63.7 / 35.6 / 0.0 / 99.3 |  |  |
| title | 0.8 | grey areas | 0.0 | 0-6 | PASS |
| title | 0.8 | crosshatch region | 1 | 0-12 | PASS |
| title | 0.8 | black in-panel | 65.3 | 62-72 | PASS |
| title | 0.8 | info: black / white / spot / solid | 65.3 / 34.0 / 0.0 / 99.4 |  |  |
| title | 0.9 | grey areas | 0.0 | 0-6 | PASS |
| title | 0.9 | crosshatch region | 1 | 0-12 | PASS |
| title | 0.9 | black in-panel | 67.4 | 62-72 | PASS |
| title | 0.9 | info: black / white / spot / solid | 67.4 / 31.9 / 0.0 / 99.5 |  |  |
| fog | 0.1 | grey areas | 0.4 | 0-6 | PASS |
| fog | 0.1 | crosshatch region | 2 | 0-12 | PASS |
| fog | 0.1 | black (calm) | 29.9 | 25-33 | PASS |
| fog | 0.1 | colour | 0.1 | 0-8 | PASS |
| fog | 0.1 | info: black / white / spot / solid | 29.9 / 68.1 / 0.1 / 91.8 |  |  |
| fog | 0.5 | grey areas | 0.3 | 0-6 | PASS |
| fog | 0.5 | crosshatch region | 3 | 0-12 | PASS |
| fog | 0.5 | black (calm) | 30.6 | 25-33 | PASS |
| fog | 0.5 | colour | 0.3 | 0-8 | PASS |
| fog | 0.5 | info: black / white / spot / solid | 30.6 / 59.9 / 0.3 / 86.8 |  |  |
| fog | 0.8 | grey areas | 0.3 | 0-6 | PASS |
| fog | 0.8 | crosshatch region | 2 | 0-12 | PASS |
| fog | 0.8 | black (calm) | 31.0 | 25-33 | PASS |
| fog | 0.8 | colour | 0.2 | 0-8 | PASS |
| fog | 0.8 | info: black / white / spot / solid | 31.0 / 60.1 / 0.2 / 88.2 |  |  |
| fog | 0.9 | grey areas | 0.4 | 0-6 | PASS |
| fog | 0.9 | crosshatch region | 2 | 0-12 | PASS |
| fog | 0.9 | black (calm) | 27.1 | 25-33 | PASS |
| fog | 0.9 | colour | 0.3 | 0-8 | PASS |
| fog | 0.9 | info: black / white / spot / solid | 27.1 / 63.4 / 0.3 / 84.4 |  |  |
| night | 0.1 | grey areas | 0.0 | 0-6 | PASS |
| night | 0.1 | crosshatch region | 2 | 0-12 | PASS |
| night | 0.1 | info: black / white / spot / solid | 20.4 / 75.8 / 0.4 / 40.1 |  |  |
| night | 0.5 | grey areas | 0.0 | 0-6 | PASS |
| night | 0.5 | crosshatch region | 1 | 0-12 | PASS |
| night | 0.5 | info: black / white / spot / solid | 80.5 / 18.5 / 0.1 / 78.2 |  |  |
| night | 0.8 | grey areas | 0.0 | 0-6 | PASS |
| night | 0.8 | crosshatch region | 0 | 0-12 | PASS |
| night | 0.8 | info: black / white / spot / solid | 92.1 / 4.6 / 2.9 / 99.1 |  |  |
| night | 0.9 | grey areas | 0.0 | 0-6 | PASS |
| night | 0.9 | crosshatch region | 0 | 0-12 | PASS |
| night | 0.9 | black (night plate) | 89.7 | 88-100 | PASS |
| night | 0.9 | info: black / white / spot / solid | 89.7 / 4.9 / 4.9 / 99.0 |  |  |
| red | 0.1 | grey areas | 0.0 | 0-6 | PASS |
| red | 0.1 | crosshatch region | 2 | 0-12 | PASS |
| red | 0.1 | red ground | 74.8 | 50-90 | PASS |
| red | 0.1 | info: black / white / spot / solid | 18.7 / 3.4 / 74.8 / 68.9 |  |  |
| red | 0.5 | grey areas | 0.0 | 0-6 | PASS |
| red | 0.5 | crosshatch region | 1 | 0-12 | PASS |
| red | 0.5 | red ground | 66.0 | 50-90 | PASS |
| red | 0.5 | info: black / white / spot / solid | 17.6 / 7.0 / 66.0 / 64.0 |  |  |
| red | 0.8 | grey areas | 0.0 | 0-6 | PASS |
| red | 0.8 | crosshatch region | 1 | 0-12 | PASS |
| red | 0.8 | red ground | 64.7 | 50-90 | PASS |
| red | 0.8 | info: black / white / spot / solid | 20.4 / 7.0 / 64.7 / 72.1 |  |  |
| red | 0.9 | grey areas | 0.0 | 0-6 | PASS |
| red | 0.9 | crosshatch region | 2 | 0-12 | PASS |
| red | 0.9 | red ground | 63.4 | 50-90 | PASS |
| red | 0.9 | info: black / white / spot / solid | 19.6 / 8.8 / 63.4 / 70.8 |  |  |
| map | 0.1 | grey areas | 0.0 | 0-6 | PASS |
| map | 0.1 | crosshatch region | 2 | 0-12 | PASS |
| map | 0.1 | solid share of black | 81.7 | 70-91 | PASS |
| map | 0.1 | info: black / white / spot / solid | 39.3 / 59.2 / 0.0 / 81.7 |  |  |
| map | 0.5 | grey areas | 0.0 | 0-6 | PASS |
| map | 0.5 | crosshatch region | 2 | 0-12 | PASS |
| map | 0.5 | solid share of black | 82.3 | 70-91 | PASS |
| map | 0.5 | info: black / white / spot / solid | 43.6 / 54.7 / 0.0 / 82.3 |  |  |
| map | 0.8 | grey areas | 0.0 | 0-6 | PASS |
| map | 0.8 | crosshatch region | 1 | 0-12 | PASS |
| map | 0.8 | solid share of black | 81.7 | 70-91 | PASS |
| map | 0.8 | info: black / white / spot / solid | 44.2 / 54.3 / 0.0 / 81.7 |  |  |
| map | 0.9 | grey areas | 0.0 | 0-6 | PASS |
| map | 0.9 | crosshatch region | 3 | 0-12 | PASS |
| map | 0.9 | solid share of black | 81.3 | 70-91 | PASS |
| map | 0.9 | info: black / white / spot / solid | 43.6 / 54.8 / 0.0 / 81.3 |  |  |
| figure | gate-figure-0.3.png | grey areas | 0.1 | 0-6 | PASS |
| figure | gate-figure-0.3.png | crosshatch region | 3 | 0-12 | PASS |
| figure | gate-figure-0.3.png | coarse share | 12.2 | 0-25 | PASS |
| figure | gate-figure-0.3.png | median spacing px | 4.5 | 3.5-5.5 | PASS |
| figure | gate-figure-0.3.png | info: width / spacing q25-50-75 | [1.0, 2.0, 3.0] / [3.5, 4.5, 5.0] |  |  |
| figure | gate-figure-0.9.png | grey areas | 0.1 | 0-6 | PASS |
| figure | gate-figure-0.9.png | crosshatch region | 3 | 0-12 | PASS |
| figure | gate-figure-0.9.png | coarse share | 19.3 | 0-25 | PASS |
| figure | gate-figure-0.9.png | median spacing px | 4.5 | 3.5-5.5 | PASS |
| figure | gate-figure-0.9.png | info: width / spacing q25-50-75 | [1.0, 2.0, 3.0] / [4.0, 4.5, 5.5] |  |  |

figure median spacing band 3.5-5.5 px: rule 4 says 4-4.5 (fine) and 7.5-8.5 (broad, sleeves); the band is this tool's choice around the fine value. coarse share <= 25 is the bible gate.

band notes: title: bible: "about 67%"; tolerance +-5 is this tool's choice; fog: regime a calm 25-33; fog: regime a colour 0-8; night: night plate 88-100 once the gouges have closed; red: regime c ground 50-90; map: deliberate engraved band 77-79 (bible 2: 85-91 for figures); floor 70 is this tool's choice

PASS all hard checks
