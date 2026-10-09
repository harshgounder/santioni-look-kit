# X (Twitter) posts: Santioni Spirits and hatching / NPR shaders on the web

Date of research: 2026-10-09. Scope: X posts only, plus the pages those posts point to.
Method: Parallel search with x.com / twitter.com terms, then each post text fetched through
the X syndication endpoint (cdn.syndication.twimg.com, read only) or the web_fetch tool.
"verified" below means I read the post text and its date myself. "unverified" means a search
snippet only. No post was run, no account followed or logged into.

Not repeated here: /home/liebert511/site-clones/santioni/research/decode-01-character-shader.md

## 0. Corrections to the brief (verified)

- Santioni did not launch in Aug-Oct 2026. Active Theory posted the launch on 2026-07-30
  (post below). landing.love listed it 2026-07-29, FWA of the Day 2026-08-18 (87 points,
  FWA of the Month Aug 2026), CSS Design Awards WOTD 2026-08-26, Awwwards SOTD 2026-10-05
  (8.09). Sources: thefwa.com/cases/santioni-spirits-the-notturno-experience-p2,
  cssdesignawards.com/sites/santioni-spirits/50008, awwwards.com/sites/santioni-spirits.
- No Active Theory staff post explaining the build was found on X. The "how it was built"
  text is a long case study by Active Theory (not on X): LBB, 2026-09-17,
  https://lbbonline.com/news/the-notturno-experience-how-we-built-santioni-spirits-launch
  (verified, I read it). An X snippet says the studio account posted "Step inside The
  Notturno Experience. Our latest article pulls back the curtain..." but I could not get
  that status URL or its date (see gaps).

## 1. Santioni Spirits on X

| author | post url | date | what it shows | linked demo / code | status |
|---|---|---|---|---|---|
| @active_theory | https://x.com/active_theory/status/2082858765758632349 | 2026-07-30 | Launch post. Text: "Santioni Spirits came to us with a name and a bottle... We didn't just create an identity, but a whole story. A world. A reason to stay. The Notturno Experience is the result." 80 s video (4:5), 2,065 views, 38 likes at fetch | santionispirits.com only | verified |
| @JoyBoy_hl | https://x.com/JoyBoy_hl/status/2104408503968584028 | 2026-09-27 (11:11 PM) | Uncredited screen capture of the site: "sorry but ChatGPT Astra can't do this... time to learn 3D web development". 181K views, 3.1K likes, 234 replies at fetch. Video content not viewed by me, link to Santioni made by the next row | none | verified (text); that the video is Santioni is verified only through the next row |
| @edo_lunardi | https://x.com/edo_lunardi/status/2104493723551940713 | 2026-09-28 | Quote of the post above: "Time to learn to credit other people's work... This storytelling masterpiece is Santioni Spirits by @active_theory" + santionispirits.com. Edo's bio: Awwwards jury, creative web engineer. 9K views, 109 likes | santionispirits.com | verified |
| @JoyBoy_hl | https://x.com/JoyBoy_hl/status/2104532516506079267 | 2026-09-28 | Follow-up: "This is not my content... found it in a random webpage" (admits no credit). 6.1K views | none | verified |
| @JoyBoy_hl | https://x.com/JoyBoy_hl/status/2104500955161198668 | 2026-09-28 | Reply to Edo, defensive, no technical content | none | verified |
| @emilioguce | https://x.com/emilioguce/status/2104476144062083304 | 2026-09-28 | Reply under the viral clip: "Am I the only one who thinks a simple proper website works better than these complex ones?" 5.9K views, 87 likes. Useful as a usability counterpoint | none | unverified (seen as excerpt inside the JoyBoy page, not opened) |

What this tells you: the one large X moment for Santioni (181K views, 2026-09-27/28) was
an uncredited clip, and the only technical context on X is the studio's launch video. The
real build notes sit in the LBB article and the Abduzeedo write-up
(https://abduzeedo.com/active-theory-unveils-santioni-spirits-notturno-experience, 2026-10-06,
verified), not in tweets.

Facts from those two pages that matter for a kit (verified, both are Active Theory's own
words or a summary of them):
- Pipeline named by the studio: references (comic, Belgian comic artists, Mad Max, 2001) ->
  written story -> Midjourney storyboard -> scrollable storyboard in the browser -> saint
  character with a custom shader "hatching, lighting, and frame masking" -> walk cycle as the
  first MVP test of the style -> three hero interactions (portal, pour, vortex).
- "Tweak values live in Hydra" (their in-house engine tool) during the vortex scene.
- Floor of the last 3D scene used as a mask to reveal the type layout (3D to 2D bridge).
- Abduzeedo: ink-brush grain and bleeding black edges come from a custom shader texture
  behind every panel. This is Abduzeedo's reading; treat as secondary.

## 2. Hatching / NPR / toon posts by creative developers

Only items from the last 12 months are marked current. Older ones are kept when they are the
direct source of a technique and are tagged "may be outdated".

| author | post url | date | what it shows | linked demo / code | status |
|---|---|---|---|---|---|
| @IOivm (AluanWang, generative artist, Taipei) | https://x.com/IOivm/status/2088179288730165461 | 2026-08-14 | Text: "I used to rely on buffer-generated textures to make my work feel a little more analog. This time I went further. Diagonal hatching, horizontal strokes, wobbly concentric rings, chaotic scribbles - each baked into its own material, and every object in the scene picks one at [random]". 8.8 s video, 8.4K views, 134 likes. The tweet text is cut by a t.co link, so the end of the sentence is not seen | none in post | verified (text cut at "picks one at") |
| @DrCapsoul (Evan) | https://x.com/DrCapsoul/status/2082172805152719256 | 2026-07-28 | "one of our portfolio companies asked for a stylized anime look in three.js". 21 s video, 42K views, 701 likes. Reply from @MaximeHeckel: "lovely :)" | animeshader.vercel.app (author reply 2026-07-28; HTTP 200 when I checked, page not opened further). Reply says it has "shaders and the weather reactive environment" | verified |
| @taylor_sntx (Taylor) | https://x.com/taylor_sntx/status/2099892615160201384 | 2026-09-15 | "I'm getting so into toon shaders in threejs, this is such a great aesthetic for scifi and runs well in the browser". 48K views, 1.8K likes. A reply (seen in a search snippet only) says character design is the hard part: "Humans and other animals get very tricky. Especially on hair and lighting." | none in post | verified (post); reply quote unverified |
| @MaximeHeckel | https://x.com/MaximeHeckel/status/1873650202621469093 | 2024-12-30 | Year review listing "Moebius style shader study" as done. The study itself is the blog post below | https://blog.maximeheckel.com/posts/moebius-style-post-processing (2024-03-26): Sobel outlines with wobble, three shadow patterns (tonal, raster, crosshatch) in a post-process pass in R3F | verified (tweet); may be outdated (2024), still the clearest write-up |
| @_Thibka (via @threejs RT) | https://x.com/i/status/1586845541383536640 | 2022-10-30 | "Created a cheap screen space #hatching to go with the inverted hull outline" | none seen | unverified, may be outdated |
| @pissang1 | https://x.com/pissang1/status/861867687495876610 | 2017-05-09 | Buildings in cross-hatching style, shader ported from Jaume Sanchez (@thespite) clicktorelease cross-hatch | clicktorelease.com/code/cross-hatching | unverified, outdated, kept only for lineage |
| @peteborks (Pedro Borges) | https://x.com/peteborks | 2024-10-08 (pinned) | Not web: Unreal Engine 5 proof of concept in a Spider-Verse look. Breakdown thread lists cel shading + hatching lines + weighted outlines + painted stylized normals + motion smearing. 300K views on the pinned post | none | verified from profile page; engine is UE5, may be outdated, useful as a recipe list only |

Code and demo pages these authors point to or that the search returned alongside them
(repo checks by gh api, 2026-10-09):

| item | url | note |
|---|---|---|
| spite/sketch (Jaume Sanchez, @thespite) | https://github.com/spite/sketch | 327 stars, last push 2026-08-02, MIT. Folders: cross-hatch-i..viii, lines-i..vi, post-cross-hatch-i..iii, scribble-i..iii, post-cartoon-i..vi, post-hope, post-cmyk-halftone. Live: https://spite.github.io/sketch/. Needs WebGL2. Known |
| mayacoda/pencil-lines | https://github.com/mayacoda/pencil-lines | Codrops tutorial 2022-11-29: Sobel on normal+diffuse buffers, cloud texture to distort lines. Last push 2022, MIT. Demo https://pencil-lines.vercel.app |
| buggzeth/three-js-toon-shader | https://github.com/buggzeth/three-js-toon-shader | Gradient-map cel shading + depth/normal edge post-process with distance fade. Created 2025-11-23, 5 stars |
| Tauhoo/three-manga | https://github.com/Tauhoo/three-manga | Manga-like shader lib for three.js, 22 stars. Not checked for activity |
| Sayandeep1013/Martini-Recreation | https://github.com/Sayandeep1013/Martini-Recreation | Third-party study of santionispirits.com: offline mirror + Next.js/GSAP DOM rebuild, last push 2026-08-21, 3 stars. Its README says the rebuild cannot show the characters or 3D scenes. Not run, not read past the README excerpt |
| three.js forum "Hand drawn effect" | https://discourse.threejs.org/t/work-in-progress-hand-drawn-effect/86624 | 2025-09-01, edges simplified then redrawn as lines, boxes only; replies ask for code, none given as of 2026-06-30 |

## 3. Pipeline threads (art -> 3D -> shader -> story)

Nothing on X matched this well. The posts I found that touch "pipeline" were generic AI
build-a-3D-site posts (for example @himanshubuildss 2026-09-09, @AnatoliKopadze 2026-04-29,
unverified, snippet only) and are not about illustrated or hatched work, so I do not list
them as sources. The best pipeline evidence is the Active Theory case study (section 0),
not a thread.

## 4. Techniques that came up more than once

| technique | where it appears (cited) | what to take from it |
|---|---|---|
| Hatching decided per object or per material, not only as one screen filter | Active Theory case study: "custom shader" for the saint with "hatching, lighting" (LBB 2026-09-17); @IOivm 2026-08-14: hatch/stroke/ring/scribble patterns "baked into its own material", one per object | Two ways to build a kit: material-level hatch (stays attached to the mesh, good for a moving character) vs post-process hatch on luminance (Heckel Moebius post, spite/sketch post-cross-hatch). Santioni's own wording points to material level |
| Screen-space hatch/shadow pattern keyed to light value | @MaximeHeckel Moebius post (tonal, raster, crosshatch tiers); spite/sketch post-cross-hatch-i..iii; @_Thibka 2022 | Cheap to prototype, can look flat on characters; patterns swim when the camera moves unless sampled in object or view space |
| Toon/cel ramp plus an outline | @taylor_sntx 2026-09-15; @DrCapsoul 2026-07-28; buggzeth repo; @_Thibka inverted hull | Most common base layer. Outline method choice: inverted hull (cheap, per mesh) vs depth/normal Sobel (handles inner edges) |
| Hand-wobbled lines from a noise texture | Heckel Moebius post; Maya pencil-lines (Codrops 2022); Abduzeedo on Santioni ("bleeding black edges", ink grain) | Distort the sampling UV with a smooth noise texture, not the draw position, so lines stay unbroken |
| Texture grain/paper layer behind everything | @IOivm ("buffer-generated textures" to feel analog); Abduzeedo on Santioni ink-brush grain; spite/sketch paper packs | One shared grain texture ties scenes together |
| Character design is the limit, not the shader | @taylor_sntx reply (snippet); Active Theory built the walk cycle first as the style test (LBB) | Test the style on a moving humanoid early in the kit's life |
| Live value tuning with design and dev together | Active Theory used Hydra for the vortex (LBB); Heckel and Maya ship sliders in demos | Kit should expose every shader constant in a debug panel |

## 5. People worth following for this style

| handle | why | evidence |
|---|---|---|
| @active_theory | Owner of the Santioni build. Posts few technical threads, but links case studies | launch post 2026-07-30; LBB case study 2026-09-17 |
| @edo_lunardi | Awwwards jury, creative web engineer, publicly called Santioni a "storytelling masterpiece"; posts web-engineering demos (e.g. 2026-07-20 "Ringwriter", 48K views, from profile page) | https://x.com/edo_lunardi/status/2104493723551940713 |
| @thespite (Jaume Sanchez) | Long-running author of cross-hatch, engraving, scribble, halftone experiments in three.js, code is public and still updated | https://github.com/spite/sketch (push 2026-08-02). I did not fetch his X posts; the handle comes from the repo and offscreencanvas.com |
| @MaximeHeckel | Writes the most readable NPR shader essays for R3F (Moebius 2024, halftone 2026-02-10, painterly 2024). Replied to the anime-shader post | https://blog.maximeheckel.com/ (RSS fetched, entries dated) |
| @DrCapsoul (Evan) | Stylized anime look in three.js with a live demo and weather reaction, 2026-07 | https://x.com/DrCapsoul/status/2082172805152719256 |
| @taylor_sntx (Taylor) | Posting toon-shader work in three.js, with real reach (48K views) | https://x.com/taylor_sntx/status/2099892615160201384 |
| @IOivm (AluanWang) | Generative artist who bakes hatch and stroke patterns per material, posts often (5.8K posts) | https://x.com/IOivm/status/2088179288730165461 |
| @peteborks | Tech artist; Spider-Verse style breakdown with hatching and smear (UE5, not web) | pinned post 2024-10-08 |
| @mayacoda (Maya Nedeljkovic Batic) | Pencil-lines and toon-shader repos for three.js, Codrops author. Handle from the repo owner name, X account not fetched | github.com/mayacoda/pencil-lines |

## 6. Gaps

- X is login-walled. Profile pages (x.com/active_theory, /IOivm, /DrCapsoul) return only a
  few pinned or old posts through the fetch tool. xcancel.com returned HTTP 451, nitter.net
  did not connect. x.com/activetheory (no underscore) is a different, empty account.
  The public syndication timeline for @active_theory returned a stale cache that stops in
  Dec 2024, so recent studio posts could not be listed.
- Not found: the Active Theory post that links the case study ("Step inside The Notturno
  Experience...") as a status URL; any post by an individual Active Theory designer or
  developer about Santioni; any Awwwards or FWA tweet about it; any X thread breaking down
  hatching in WebGL for an illustrated site. The Awwwards credits page lists only the
  studio (Active Theory) and Plan8 (music), no individual names. The names on that page are
  jurors.
- Search engines index X poorly. Queries for "hatching shader", "crosshatch", "engraving",
  "woodcut", "linocut", "Kuwahara", "Moebius" on x.com returned mostly GitHub, blogs and the
  three.js forum. Only 2 current X posts on hatching or toon (IOivm, taylor_sntx) plus the
  anime-shader post came back. Expect many more posts exist that this method cannot surface.
- Not viewed: the actual video in any post (I read text and metadata, not frames). So I do
  not know how close IOivm's, DrCapsoul's or taylor_sntx's look is to Santioni.
- Not checked: whether animeshader.vercel.app is open source; reply threads under the
  IOivm post (6 replies) and the taylor_sntx post (80 replies); the Reddit thread
  https://www.reddit.com/r/webdesign/comments/1un3hke (title "The Notturno Experience -
  WebGL", date shown as 2026-07-04 which conflicts with the 07-29 listing; comments not read).
- "Pipeline thread" request: no matching thread found; see section 3.

## main-session review (2026-10-09)

| claim | check | verdict |
|---|---|---|
| Active Theory launch post 2026-07-30 | cdn.syndication.twimg.com tweet-result for 2082858765758632349: active_theory, 2026-07-30T16:00:02Z, text matches | CONFIRMED |
| IOivm 2026-08-14, hatch/stroke/rings/scribble baked per material | syndication for 2088179288730165461: IOivm, 2026-08-14T08:21:53Z, text matches | CONFIRMED |
| Edo Lunardi credits Santioni 2026-09-28 | syndication for 2104493723551940713: edo_lunardi, 2026-09-28T08:49:37Z, text matches | CONFIRMED |
| not re-checked | DrCapsoul, taylor_sntx view counts, Sayandeep1013/Martini-Recreation README, Abduzeedo date | left as graded |
