# M1 motion grammar v2 (2026-10-10): live capture of the running site

v1 (`MOTION.v1.md`) was built from the bundle + Awwwards clips only, because I wrongly concluded the age gate "never appears" in automated browsers. it does appear: the gate is drawn in WebGL and its DOM text copy stays at opacity 0 by design, so my detector was watching the wrong layer. v2 is a real capture. reference data only, our words, nothing ships; frames stay local (`frames/run5/`, git-ignored).

## 0. how the capture works (`lab/tools/capture.mjs`)

| problem | what others do | what worked here |
|---|---|---|
| loader stalls at ~70% in headless | - | the ~20 .ogg audio loads stay pending forever in headless Brave; serve them whole from Node via request interception |
| age gate never "appears" | stealth plugins, real-browser CDP attach | it does appear, in WebGL. wait until the YES box is drawn (pixel check inside the DOM copy's rect), hover, then click like a person; prove it by one test scroll; retry up to 4x |
| Xvfb shows "browser not supported" | Xvfb + software GL | their GPU blocklist rejects SwiftShader; headless on the real GPU (ANGLE EGL, PRIME offload) is the route |
| frame-perfect timing | timesnap / timecut (fake the page clock), puppeteer-capture (`HeadlessExperimental.beginFrame`, needs chrome-headless-shell) | not needed for layout; keep in reserve for exact transition timing |
| where are the scenes? | film and guess | every scene has a DOM UI block in the story column: read y and height directly |

## 1. layout: 18 scenes in one 34-screen scroll (1440 x 900 viewport)

| # | scene | starts at y | height | screens |
|---|---|---|---|---|
| 0 | Wander | 0 | 2250 | 2.50 |
| 1 | Profile | 2250 | 1125 | 1.25 |
| 2 | Approach | 3375 | 1711 | 1.90 |
| 3 | Near (portal) | 5086 | 2491 | 2.77 |
| 4 | Hand | 7577 | 1350 | 1.50 |
| 5 | Target | 8927 | 1440 | 1.60 |
| 6 | Transition | 10277 | 1740 | 1.93 |
| 7 | Cathedral | 11567 | 3600 | 4.00 |
| 8 | DrinkSelection | 15167 | 2250 | 2.50 |
| 9 | DrinkPour | 17417 | 3600 | 4.00 |
| 10 | AntiGravity (drink + vortex) | 21017 | 1776 | 1.97 |
| 11 | PillarCrumble | 22793 | 1125 | 1.25 |
| 12 | Colosseum | 23918 | 2925 | 3.25 |
| 13 | Taste | 26843 | 917 | 1.02 |
| 14 | Collection | 27760 | 1013 | 1.13 |
| 15 | Products | 28774 | 1128 | 1.25 |
| 16 | Retail | 29902 | 580 | 0.64 |
| 17 | Footer | 30482 | 343 | 0.38 |

total 30,825 px = 34.3 screens. the two interaction scenes with a hold (Cathedral walk, DrinkPour) get the most room (4 screens each); simple beats get 1.25. Transition overlaps the next scene by 450 px (Transition ends 12017, Cathedral starts 11567).
kit rule: size each beat in screens (1.25 for a single image beat, 2-2.5 for a walk or a pick, 4 for a hold interaction), story total about 30-35 screens.

## 2. scroll feel

- one wheel tick moves the scroll target; the shown position closes **half the remaining distance every frame** (100, 150, 175, 187.5, 193.75 ... of 200 px at 60 fps): 90% in 64 ms, 99% in 114 ms. snappy, no long glide.
- a 150 px wheel step lands exactly 150 px after 250 ms (197 of 200 steps).
- kit rule: `y += (target - y) * 0.5` per 60 fps frame (frame-rate independent form: `1 - 0.5^(dt*60)`).

## 3. transitions seen in the frames

- each scene is a framed comic panel; scrolling slides the next panel up from below while the current one is still on screen (scene triggers overlap by 0.25 screen, v1 section 2).
- inset panels (close-ups) rise inside the current panel (y 1400, 4550, 13100, 14450).
- one full-screen dissolve: vertical ink streaks eat the frame to black, then red rises through the streaks (y 9950 -> 11300).
- the title plate reappears mid-story on the red ground (y 23900-24800) as a chapter card.

## 4. colour arc along the scroll (measured per frame, % of frame)

| y range | scene | black | colour | what |
|---|---|---|---|---|
| 0-4550 | Wander, Profile, Approach | 5-36 (67 on the title) | tan 2-7 | ink only + low-chroma skin (regime a) |
| 5000-6800 | Near | 6-11 | red 17-19 | red arrives as ONE OBJECT (the portal disc), not a ground |
| 7250-8150 | Hand | 10-14 | red 39-75 | first red ground |
| 8600-9500 | Target | 9-24 | red 12-23 | red object again |
| 9950-10850 | Transition | 9 -> 48 -> 89 | 0 | night plate: ink eats the frame |
| 11300-14450 | Cathedral | 15-68 | red 30-76, tan ~5 | red ground + tan figure |
| 14900-16250 | DrinkSelection | 5-31 | red 15-52, blue 0.2-2.4 | blue first appears ON THE PRODUCT |
| 16700-18500 | DrinkPour | 19-53 | red 40-68, blue 0.9-5.4 | blue liquid accent on red ground (regime c + accent) |
| 18950-20300 | AntiGravity (drink) | 27-42 | blue 0-5.2, tan 2.6-8.7 | blue moves onto the character at the drink |
| 20750-22100 | vortex | 42-62 | blue 0.3-3.5 | black + paper + small blue (regime b) |
| 22550-24800 | PillarCrumble + chapter card | 2-10 | red 36-71 | red sky ground |
| 25250-26150 | Colosseum | 7-21 | blue 1-13.6 | after the reveal, blue GROWS (robe 13.6%) |
| 26600-29300 | Taste, Collection, Products | 0-31 | red 57-95, blue 0-4.5 | UI pages on a red field |
| 29750 | Retail | 18 | 8 | paper page |

what this adds to the art bible (D5 rules):
1. red has two jobs: first an object (portal disc, ~18%), later a ground (40-95%). D5's "nothing sits at 10-25%" holds for grounds and accents, not for a hero object.
2. the accent hue enters in three steps: on the product (~2%), on the character at the key moment (~5%), then grows after it (~14%). "saturation is the reveal" becomes "the accent travels: product -> hero -> world".
3. exactly one night plate (ink 89%) separates act one (paper + tan) from act two (red).

## 5. still unknown

- per-scene easing curves inside each scene (would need frame-perfect capture: puppeteer-capture / timesnap).
- the 10 Hz component in clip 01.
- sound timing against scroll (audio was served but not recorded).
