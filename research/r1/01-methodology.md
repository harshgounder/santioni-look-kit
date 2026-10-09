# L1 methodology: how studios build sites like this (2026-10-09)

## sources (all opened by the main session)

| # | source | date | what it is | verified |
|---|---|---|---|---|
| 1 | https://lbbonline.com/news/the-notturno-experience-how-we-built-santioni-spirits-launch | 2026-09-17 | Active Theory's own Santioni making-of | VERIFIED, full text read |
| 2 | https://www.awwwards.com/igloo-inc-case-study.html | 2024-10-31 | Abeto, igloo inc process | VERIFIED, excerpts |
| 3 | https://medium.com/lusion-ltd/from-concept-prototyping-to-production-in-a-creative-studio-f2083e96c4b9 | 2017-10-24 | Lusion process: mood board, concept prototype, production | VERIFIED, excerpts (old but still the same shape) |
| 4 | https://www.awwwards.com/case-study-david-whyte-experience-by-immersive-garden.html | not dated on page | Immersive Garden: watercolor art, Blender scene, three.js shaders, fluid sim mouse effect | VERIFIED, excerpts |
| 5 | https://thefwa.com/cases/active-theory-v6 | 2024-01-25 | FWA lists Santioni as an FWA (87 points) by Active Theory and Plan8 | VERIFIED |
| 6 | https://github.com/luruke/awesome-casestudy | list, newest entry 2022 | index of WebGL case studies, incl. old Active Theory Medium posts | VERIFIED (index only) |

## how Active Theory actually made Santioni (source 1, their own words)

```
1 reference mode, "days ... before touching a single line of code"
  old illustration, brute colour, ultra contrast, heavy ink, comic panel layouts, Belgian comics
2 story script (saint, monolith, cathedral, 3 bottles, sip, vortex, red night)
  colour timeline idea from a Pixar talk: colourless at first, colour breaks in when he drinks
3 storyboard with Midjourney + hand sketches + collage, about 1 week -> "a scrollable storyboard"
  lesson: they gave the model too much control at first; shots came out generic
4 character design (hood, robe, bare feet, religious clothing + pattern details)
5 prototype the render style (custom shader) + the scrollable comic-frame system, in the browser
  "we also started on the walk cycle early, since it made a good MVP test for whether this
   particular art style ... would actually hold up in motion"
6 budget: 3 hero moments get most of the interaction work (portal, drink, transformation)
  every scene still gets a baseline: camera tilt, parallax, cursor-driven displacement,
  easter eggs, environmental interaction
7 live tuning: design + dev leads "tweak values live in Hydra until it felt right" (the UIL file we found)
8 2D/3D bridge: the floor of the last 3D scene masks in the DOM type layout
9 sound: Plan8 score, scroll-triggered layers. AI voice (ElevenLabs) was rejected on staging,
  replaced by a hired human voice
```

## what the other studios add

| studio | practice | source |
|---|---|---|
| Abeto (igloo) | grey mockups + sketches for the user journey first; "previs" untextured animations for hard sections; then code + 3D art in parallel **in the browser** with tools that hot-update shaders, textures, models | 2 |
| Abeto | UI text in WebGL (SDF) because glitch and scramble effects are cheap there | 2 |
| Lusion | mood board, then a concept prototype in Houdini/C4D to lock the look, then rebuild in real time; "learn to give up" on ideas that don't survive | 3 |
| Immersive Garden | camera and scene set up in Blender, rebuilt in three.js with custom shaders; one fluid sim per paper sheet with a stencil atlas | 4 |

## verdict on our plan (one scene at a time, start to finish)

- CONFIRMED in direction: Active Theory's own first build step was exactly that kind of test: shader + comic frames + **walk cycle as the MVP**, to prove the art style holds up in motion before anything else (source 1).
- CORRECTION 1: for every new site, story + storyboard + picking the hero moments comes **before** slices (sources 1, 2, 3). our slice 1 is fine as the kit's technique test, but the kit must also include a "story → storyboard → hero moments" front end, or new sites will be technique demos with no story.
- CORRECTION 2: a live tweak panel is a day-1 tool, not polish (sources 1, 2). add lil-gui or Tweakpane plus hot reload of shaders to slice 1.
- ADD: the baseline interaction list (tilt, parallax, cursor displacement, easter eggs, environment) becomes a kit checklist for every scene.
- ADD: AI is for ideation (storyboards, first character sketches), not final assets (source 1). that matches our setup: codex image_gen for boards and concepts, code for the final render.

## leads not followed yet

- LBBOnline work items "Prototypes" (2026-09-17) and "About Section" by Active Theory, https://lbbonline.com/work/182395 and /182394: may be Santioni prototype videos. UNVERIFIED.
- old Active Theory Medium case studies (Thorne, Our Planet, Acura) for their pipeline in more detail.

## making-of videos (found 2026-10-09, saved in original/lbb/)

Active Theory posted 6 clips on LBB. downloaded each page's own video and made contact sheets.

| LBB id | title | what it shows | grade |
|---|---|---|---|
| 178357 | Santioni Spirits - The Notturno Experience | 80 s case film: comic panels, Midjourney-style boards, character turnaround sheets, hatch tests | VERIFIED (watched as 16-frame sheet) |
| 182393 | WalkCycle | **Blender** viewport. rig named `mixamo_trudge_rig_NOTORSO`, `fps: 24`, a **Wiggle 2** add-on panel (jiggle bones for the robe tail), toggling between a green clay view and a flat white/black toon preview | VERIFIED from `walk-last.png` (text readable in frame) |
| 182395 | Prototypes | early style frames: inked hand + beige spot color, NOTTURNO title over a walking figure, 3D wasteland with stairs to the monolith in hatch shading | VERIFIED (sheet) |
| 182446 | DDD - Part One | hand scene with the fluid sim shown raw (yellow/red on black, before compositing) | VERIFIED (sheet) |
| 182392 | DDD Part Two | pour scene with a debug magenta stream on red | VERIFIED (sheet) |
| 182394 | About Section | red type section, poster card with glass, product carousel | VERIFIED (sheet) |

what this proves for our pipeline:
- the character is a normal Blender mesh, animated with a **Mixamo** walk ("trudge") on a Mixamo rig, plus Wiggle 2 for secondary motion on the cloth. all three tools are free. so our S3 (own character) uses the same route they did, minus the modelling skill.
- they checked the look in Blender with a flat toon preview before the web shader.
- they debug effects in loud colors (magenta, yellow) before compositing. good habit for our lab.
