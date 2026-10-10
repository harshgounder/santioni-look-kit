# visual quality audit v1 (2026-10-11): our beats next to the reference

method: `lab/tools/beats.mjs` (one frame per beat at 20/50/80% of its pinned scroll, tiled) next to the reference
frames of the same story role (live capture, research/m1/frames/run5: 00350 title, 01400 walk + insets, 10850
night, 14450 red, 07700 interaction). the side-by-side image holds reference frames, so it stays local:
`original/ours-vs-ref-2026-10-11.png` (git-ignored). judged by eye; the D5 gates already pass, so this is what
the gates cannot see.

| beat | what the reference does | ours | gap |
|---|---|---|---|
| all | an illustrated, characterful figure; profile, back and low views; small in a large landscape; insets frame a face, a hand, feet | frontal mannequin, centered, one medium shot everywhere; insets crop a hat brim and a sleeve | BIGGEST: character design + staging |
| title | brushed, streaky ink sky (not flat); cloud with holes and spray; title fills the width | flat ink sky, clean puffs | medium: sky texture |
| night | an environment-only plate of vertical gouge streaks dissolving into black | the figure standing on black with a fog bank | big: no gouge texture, wrong subject |
| red | textured red ground (wood-grain gouges), architecture (columns), figure from behind, feet inset | flat red fill, frontal close-up | big: ground texture + staging |
| interaction | a hand reaching across wood-grain red, badge "HOLD & MOVE" | a clean engraved map on paper | medium: texture, no hand |

liveness (beats.mjs): every beat changes between frames, but the map beat only by its 8 fps boil (2.3%): 4 screens of scroll with nothing moving unless the reader holds. the dead threshold (0.5%) was too lax: boil alone gives ~2%.

## fix order (impact per effort)
1. engraved ground textures in the compositor: vertical gouge streaks (night), wood grain (red ground), brushed sky (title); a kit feature with knobs.
2. staging: per-beat camera rigs (profile walk across the frame, back view, low angle), insets aimed at bones (head, hand, feet), figure smaller in the landscape; map beat drifts/zooms with scroll.
3. the character: hood + robe trail + face detail. options to be laid out for the user after 1 and 2 (may need a hosted image-to-3D run or more Blender modelling).
