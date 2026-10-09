# Task Run Results

**Run ID:** trun_c47f3b07f8f245aeb61c8416767c3c73
**Status:** ✅ completed
**Processor:** ultra
**Created:** 2026-10-09T12:14:59.344445Z
**Modified:** 2026-10-09T12:20:40.151561Z

## Output

# Beyond Tonal Maps: Ink Rendering Lessons From Asian Creators

## Executive Summary

- **Hatching From Noise**: A CEDEC 2025 Silicon Studio presentation turns noisy, single-sample ray-traced ambient occlusion into hatch-like marks by blurring it horizontally and vertically, then multiplying the results. Its contribution is a source for marks other than a prepared hatch atlas; the demonstrated ray-tracing pipeline is **not** a ready-made mid-range browser solution. [18] -> Prototype the directional-filtering idea with inexpensive rasterized inputs before considering browser ray tracing.
- **Structure-Guided Strokes**: A Chinese Unity experiment steers hatch textures with an image structure tensor, adjusts directions around corners, and combines the result with XDoG contours. This goes beyond choosing Tonal Art Map levels by brightness alone, but incurs multiple passes. [6] -> Test a reduced-resolution, two-stage browser version rather than transplanting the complete pipeline.
- **Illustration As A Live Texture**: ICS MEDIA's Nikon site feeds Lottie canvas frames into PixiJS/WebGL and restores hand-drawn irregularity and gradients at render time. It demonstrates an actual browser production route, not merely a proposed shader. [23] -> Separate animation authoring from the treatment that makes it look printed or drawn.
- **Production Cost Matters**: In a CEDEC 2026 account of *Monster Hunter Stories 3*, an initial all-forward rendering approach reportedly reached **7 FPS** in its worst case before the team moved relevant work into a deferred pipeline. This is a game-engine result, **not** a browser benchmark. [9] -> Budget stylization as part of the lighting and data pipeline, not as an unlimited stack of effects.
- **Manga Tone Is Cheap, Authenticity Is Not**: A Japanese URP halftone article supplies a complete shader whose dot size follows lighting; its arithmetic is straightforward to port to WebGL2. It does not, by itself, solve stroke direction, temporal stability, or editorial composition. [7] -> Use screen tone as one art-directed layer, not as a synonym for woodcut or ink drawing.
- **Scroll Is A Rendering Input**: Garden Eight's **July 2026** case study maps scroll to a unified progress value controlling camera and scene effects, while rebuilding the mobile experience around vertical reading. Its subject is stylized **3D**, not a comic. [5] -> Borrow its chapter timing and mobile restraint for an illustrated story without mislabeling the site as manga rendering.
- **Translation Is Not Invention**: A **June 2026** Korean toon-rendering index explicitly marks prominent face-SDF and UE5 articles as translations of Chinese work. [13] -> Follow the attribution chain before calling a rediscovered technique a Korean original.
- **Late-2026 Claims Need Restraint**: A **September 28, 2026** Chinese post advertises a general hand-painted shader, but the examined page did not establish a downloadable implementation or license. [21] -> Treat it as a design proposal, not a verified new rendering package. No comparably evidenced October 2026 breakthrough was identified in these sources.

## CEDEC 2025 Turns Noisy Occlusion Into Ink-Like Marks

The strongest recent, technically specific hatching lead is Silicon Studio researcher Minako Yamahiro's CEDEC 2025 presentation, *リアルタイムレイトレーシングを用いたNPRペイント風レンダリング*. The session describes using GPU ray tracing as an artistic tool rather than aiming exclusively for physically accurate images. Its published slides are more useful than a session abstract: they show a paint-oriented filtering pipeline, including an edge-preserving Kuwahara filter, and explicitly propose keeping low-sample ray-tracing noise as part of the appearance instead of smoothing it all away. [12][18]

**Case study - Silicon Studio's occlusion experiment.** Start with noisy ambient occlusion produced at one sample. Blur the result independently along horizontal and vertical directions, then multiply those two outputs. The slides label the appearance *hatching-like*, not an automatically convincing woodcut. They also discuss depth-aware bilateral filtering and observe that a filter which retains visible grain can sometimes be more useful for conspicuous marks than one that removes every speckle. The decision reveals a useful reversal of the usual denoising brief: structured imperfection can be signal. [18]

This is **not** evidence that the presented DXR/RTX implementation will run acceptably on a mid-range WebGL2 or WebGPU machine: the slides discuss desktop ray-tracing APIs and hardware, and publish no browser performance result or reusable source-code license. [18] A browser experiment could instead generate coarse AO or another noisy shading field through raster passes, then apply the directional filters. That is a proposed adaptation, not something Silicon Studio claims to have shipped. Compared with standard English Tonal Art Maps, the novel question here is **where marks come from**: scene-derived visibility noise rather than a fixed library of stroke textures.

| Finding and source | Mid-range browser assessment | Code and license in the cited material | Increment beyond the standard recipe |
|---|---|---|---|
| Silicon Studio, CEDEC 2025: filtered noisy AO [18] | **Not as demonstrated**; a raster-input adaptation merits testing in WebGL2/WebGPU | Slide PDF, not a code release; marked all rights reserved [18] | Occlusion noise becomes the mark generator, rather than a tonal atlas |
| Chinese Zhihu Unity experiment: structure-guided hatching [6] | **Conditional** in WebGL2/WebGPU with fewer, smaller passes; no browser benchmark | Method described; no verified redistributable project license | Local image direction and corner structure guide strokes |
| Japanese URP halftone shader [7] | **Likely feasible** as a WebGL2 fragment effect; port required | Shader printed in article; separate reuse license not established | Lighting changes print-dot coverage, not merely cel-band color |
| Chinese *Zenless Zone Zero* fan recreation: controlled outline [8] | **Likely feasible** as a mesh pass in WebGL2; test fill rate | Article links a GitHub project; repository license not verified [8] | Screen-width correction and artist-adjustable vertex control refine inverted hull |
| ICS MEDIA/Nikon: Lottie frame treated in PixiJS [23] | **Yes**, demonstrated with WebGL; assess assets on target devices | Implementation excerpts in article; no standalone open-source license established | Drawn irregularity is reconstructed during playback |
| Garden Eight, HONKA: scroll-directed 3D [5] | **Yes**, an existing Three.js/WebGL site; its GPU particles still need device testing | Production case study; site source license not offered | One editorial progress signal directs camera, typography and scene |
| Capcom, CEDEC 2026: engine-wide toon pipeline [9] | **No direct port** of the RE ENGINE implementation | Production reporting, not released browser code | Pipeline architecture and lighting data, not another outline filter |

The browser judgments in this table are **engineering assessments**, not measured frame rates. The easiest effects to prototype are fragment-space dots and carefully bounded mesh outlines; the most interesting new hatch source is also the least portable unchanged. Decide first whether the project needs authentic, persistent marks, inexpensive manga cues, or a production lighting architecture - these sources answer different questions.

## Chinese Hatching Follows Structure, Not Just Brightness

An earlier but unusually substantive Chinese-language Zhihu experiment explains why a static hatch texture often reads like an overlay: brightness chooses *how much* ink appears but does not explain *which way* it should run. Its author estimates local orientation using a **structure tensor**, quantizes that direction according to drawing preferences, considers **Harris corners** as special locations, rotates the tonal texture accordingly, and pairs the hatches with **XDoG** contours. The author also discusses approximating expensive diffusion through bilateral filtering. A real-time result is shown, but the article is a Unity exploration rather than a licensed browser package. [6]

**Case study - the Zhihu stroke field.** The important decision is to derive hatch orientation from image structure before sampling the stroke texture. That makes the mark respond to forms and corners instead of merely darkening along a globally fixed diagonal. The outcome reported is a real-time sketch-style rendering example; the source does not establish an independent cross-device FPS result. For a WebGL2 sketch, render the required geometry and lighting fields once, estimate orientation at reduced resolution, then composite a limited number of stroke layers. Repeated full-resolution bilateral, corner and edge passes could erase the performance advantage of a simple Tonal Art Map. [6]

A separate Chinese-language *Zenless Zone Zero* outline walkthrough is valuable for a smaller, more transferable reason. It is a **fan recreation, not a miHoYo technical disclosure**. It keeps an inverted-hull outline at more consistent apparent width by accounting for clip/NDC coordinates and aspect ratio; it describes vertex-color alpha as a possible per-vertex width control, and adds noise to break mechanical uniformity. Its linked repository is useful for inspection, but neither the article's game reference nor the presence of a GitHub link establishes permission to reuse game assets or a code license. [8]

The **October 17, 2025** Unity China community article *宋代水墨国漫3D:动态镜头笔触连贯的开发拆解* makes a more ambitious claim: a library of **120** Song-painting-related brush examples, organized to maintain strokes across moving-camera shots, with a claimed CPU lookup delay below **20 ms**. Those figures are the contributor's account, **not** reproduced measurements; the examined page did not provide a verifiable shader repository or license. Its useful design question is temporal coherence - how strokes remain attached to a shot as viewpoint and scale change - but it cannot support an assertion that the proposed implementation works in a browser. [24] This distinction matters for woodcut as well: the sources document hatching, screen tone and ink-wash ideas, not a verified 2025-2026 woodcut renderer with licensed browser code.

## Nikon Rebuilds Hand-Drawn Frames Inside WebGL

**Case study - ICS MEDIA's Nikon special site.** The Japanese production account begins with a familiar contradiction: After Effects/Lottie is convenient for authoring an illustration's motion, but its exported shapes look too clean for a hand-drawn treatment. ICS MEDIA compared SVG and a WebGL route, then used PixiJS with the Lottie canvas output as a texture updated on animation frames. The WebGL route applies image irregularity and reconstructs some gradient treatment from animation data in the rendering process. Its stated practical concern included smooth operation on older PCs and smartphones. This is a stronger browser precedent than a still shader demo because it addresses both an illustrator's source animation and the running site. [23]

The transferable insight is **keep art direction downstream of the animation export**. Illustration teams can iterate timing in Lottie while the renderer controls jitter, pigment or paper appearance. The risk is texture-update and compositing cost: a browser implementation should profile the update frequency, pixel area, memory transfers and the user's actual interaction responsiveness rather than assume that any Lottie-plus-WebGL combination is cheap. The Japanese article includes explanatory implementation code, but publication of an article is not itself an open-source license for its production code or artwork. [23]

Two older Japanese examples clarify the lower-cost alternative. The **2022** Zenn URP halftone tutorial implements manga-like dots by comparing fragment positions with a repeated grid and varying the coverage threshold with `dot(normal, light)`. The full shader is printed, although Unity HLSL needs conversion to GLSL or WGSL and no separate reuse license is established. [7] KAYAC's **2017** WebGL sprite-animation write-up instead advances through frames in a single atlas using elapsed time and UV arithmetic. It is not a new ink algorithm; it suggests a low-risk way to animate authored scratch lines, panel reveals or paper flecks without building a full real-time stroke solver. Its article provides code examples, with no verified stand-alone license for production assets. [25]

The choice is editorial as much as technical. Use authored atlases where specific ink shapes and continuity matter, fragment halftone for responsive shadows, and the Nikon-style live-texture route when already-authored animation needs a unifying drawn finish. None of these should be described as a demonstrated real-time **woodcut** algorithm simply because the output can look printed.

## Capcom's 7 FPS Lesson Separates Style From Scalability

**Case study - Capcom's *Monster Hunter Stories 3* presentation.** The Japanese CEDEC 2026 account describes anime-oriented characters within richly rendered environments. It reports `NdotL`-based color separation, particular treatment of shadows and rim/fill lighting, and specially controlled lights alongside the environment's physically based rendering. The stylized result is a combination of art direction, lighting inputs and rendering stages, not a post-process Sobel button. [9]

The production team's initial forward-heavy approach reportedly fell to **7 FPS** at worst. Its response was to move toward deferred lighting with relevant G-buffer data and customizable lighting, so effects could be developed while the rendering architecture caught up. This is a caution against copying a console pipeline into a website, but also a clue for browser design: share whatever depth, normals or material masks several stylistic passes need instead of redundantly reconstructing them for each effect. That latter recommendation is an inference, not a claimed Capcom WebGL implementation. [9]

Korean and Russian sources help delimit what is genuinely new. Hanbyori's Korean toon-rendering primer, marked as last revised **August 26, 2024**, explicitly cautions that toon rendering has no single universal lighting equation; it is a solution shaped by the requested appearance. That art-direction caveat is valuable, but the examined introductory material does not establish a distinctive, reusable Korean hatch renderer. [22] A Korean index dated **June 4, 2026** prominently labels its 360-degree face-SDF and UE5 toon-lighting articles as **translations** from Chinese author Yu-ki016; its CC BY-NC-ND notice concerns that Korean publication, not permission to reuse the original engine modifications. [13]

Similarly, the Russian Habr sources examined include a **2022** cel-shading overview and a **2021** discussion of assembling effects from simpler shader components. They are useful introductions, but they do not establish a new Russian hatching or browser woodcut implementation beyond familiar cel-shading ingredients. [16][14] This is a limit of the verified findings, **not** a claim that Korean NDC, Russian DTF, or French and German creative developers have done no such work. No additional dated French or German case survived the same specificity test here.

## Three Japanese Story Sites Reveal What Awards Do Not Prove

An illustrated website requires decisions about how long to hold an image, when to move the viewpoint, and what survives on a narrow screen. The Asian site leads are uneven: one is a verified hand-drawn WebGL production, one a verified WebGL scroll-led **3D** story, and one an awarded Japanese-language story whose browser graphics API is not confirmed by the cited materials. That distinction is more useful than a longer list of attractive sites incorrectly labeled "comic WebGL." [23][5][1][19]

| Site and maker | Illustrated/story evidence and rendering status | Award evidence | Code and rights status |
|---|---|---|---|
| **Nikon special-site work, ICS MEDIA**: production account at https://ics.media/entry/230119/ | Japanese account demonstrates hand-drawn Lottie treatment through PixiJS/**WebGL**. [23] | No award established by the cited case | Explanatory code only; site assets and implementation are not supplied under a verified general reuse license |
| **HONKA RE:FRAME!, Garden Eight**: https://school.dhw.co.jp/p/honka_reframe/ ; Japanese studio case https://patio.garden-eight.com/case-studies/honka-reframe | A **2026** scroll story using Three.js/**WebGL** and GPU particle simulation; stylized 3D rather than comic ink. Desktop changes axis within its chapters; mobile remains vertical. [5] | No award for **HONKA** established by this case | Production explanation, not an offered licensed codebase |
| **SPIN A TALE, ivress/Utsubo**: https://brand.ivress.co.jp/ | Japanese-language, chapter-like narrative with a traveler and successive story scenes. Utsubo describes it as a Three.js storytelling site; **WebGL versus WebGPU for this particular site is not established here**. [19][1] | Studio reports **FWA Site of the Month, May 2026**, for ivress. [1] | No verified public source-code or artwork license |

These cases support a practical sequence: compose the panels or scenes first, connect illustration and type to one scroll-progress model, then decide which layers truly require continuous GPU animation. For HONKA, Garden Eight explicitly judged a desktop-style horizontal passage less readable on mobile and redesigned the mobile reading path vertically; its WebGL camera, fog, particles and character motion respond to the same scroll progression. [5]

**Award attribution requires particular care.** Garden Eight separately reports that its *ANAI* corporate website won an Awwwards **Site of the Day** and **Developer Award** in **May 2024**. That award is evidence about *ANAI*, **not HONKA**; the cited announcement does not establish *ANAI* as an illustrated WebGL comic. [3] Utsubo's celebration page also describes a separate **WebGPU** dragon-boids demo, intended for recent desktop browsers; that demo should not be mistaken for proof of ivress's renderer or mobile performance. [1] Credibly documented Chinese- or Korean-studio **illustrated WebGL story sites with specific awards** were not established by the sources examined, so none are assigned invented awards here.

## September 2026 Posts Are Leads, Not Ready-Made Toolkits

A CSDN article published **September 28, 2026**, titled *把任意贴图实时改造成手绘质感:一套通用绘画感Shader方案*, proposes tone quantization, normal- or depth-based edge detection, and UV noise/parallax disturbance to unify differently sourced textures. Those are workable shader ingredients, but the examined article's promise of runnable Unity code did not establish a downloadable project, reproducible demonstration or explicit license. Its `floor(color * steps) / (steps - 1)` expression also calls for testing at endpoints before adoption; it is not evidence of a newly proven ink system. [21]

Another trap is assuming a repository title establishes reusable implementation. The GitHub project *Ink-wash-Rendering* describes Unity ink-wash rendering, yet the inspected repository listing exposed only `.gitattributes` and a README, with no shader files or stated license in that listing. Its **2018** creation date also makes it an inappropriate 2026 breakthrough. [20] For the October 2025 Song-ink article, the **120-example** library and **under-20-ms CPU** claim should likewise remain attributed claims until a project and measurement conditions are available. [24]

For a mid-range browser prototype, the defensible order is: **(1)** author stable art or an atlas for hero marks; **(2)** add cheap lighting-linked halftone and controllable mesh outlines; **(3)** use an image-structure field only where directional strokes materially improve the shot; **(4)** animate editorial progress separately from shader time; and **(5)** measure both frame time and response to input on target devices. This is a proposed synthesis, not a benchmark from the cited sites. It avoids promising that WebGPU ray tracing, expensive diffusion, or an award-winning desktop 3D scene will automatically work on a mid-range phone.

## Synthesis

| Approach | Mark-making mechanism and scope | Main trade-off and evidence base | Sensible horizon |
|---|---|---|---|
| **Silicon Studio** | Noisy visibility transformed into painterly marks, including AO-derived hatching [18] | Technically detailed **2025** slide deck, but demonstrated with desktop ray tracing, not a browser | Research prototype for alternate mark sources |
| **Chinese Zhihu experiment** | Structure tensor, corners, texture orientation and contours [6] | Specific real-time Unity experiment, older and potentially pass-heavy | Selective browser adaptation where form-following hatch matters |
| **ICS MEDIA/Nikon** | Author in Lottie, apply imperfect drawn finish in PixiJS/WebGL [23] | Actual browser case; per-frame image handling and artwork rights remain constraints | Near-term illustrated site production |
| **Capcom** | Art-directed lighting and deferred pipeline across an entire anime-style game [9] | Production-scale account and a **7 FPS** failed prototype; not a portable shader | Architectural warning before multiplying passes |
| **Garden Eight** | Scroll progress orchestrates 3D storytelling rather than making ink strokes [5] | Verified WebGL site, but **not** an illustrated comic | Near-term interaction and mobile-reading model |
| **Korean translations and Russian primers** | Explain or relay toon-rendering methods rather than establishing new reusable hatch code in the cited items [13][16] | Useful learning channels; attribution and originality must be distinguished | Background reading, not a licensed implementation shortcut |

The central tension is **procedural authenticity versus authored control**. Silicon Studio and the Chinese experiment offer new ways for rendered structure to generate marks; Nikon and KAYAC show why authored timing and texture can be a better fit for an illustration-led website. Capcom demonstrates that richer style also creates architectural costs, while Garden Eight demonstrates that a convincing story may depend more on controlling *when* the reader encounters a scene than on increasing the complexity of its shader. The resulting recommendation is deliberately hybrid: author crucial strokes and panels, generate secondary tonal or directional marks selectively, and let scroll position govern both narrative and visual emphasis. [18][6][23][25][9][5]

## References

1. *Utsubo is FWA of the Month*. https://fwa.utsubo.com/
2. *Updates | Garden Eight Patio*. https://patio.garden-eight.com/updates/
3. *受賞 – Awwwards: Site of the Day “ANAI” | Update | Garden Eight Patio*. https://patio.garden-eight.com/updates/award-awwwards-site-of-the-day-anai
4. *Garden Eight | aircord*. https://garden-eight.com/cases/aircord
5. *HONKA RE:FRAME! | Case Study | Garden Eight Patio*. https://patio.garden-eight.com/en/case-studies/honka-reframe
6. *Unity中实现素描排线（Hatching）的后处理 - 知乎*. https://zhuanlan.zhihu.com/p/124202200
7. *【Unity】ハーフトーンシェーダーでコミック風の表現(URP)*. https://zenn.dev/flankids/articles/75b407d868382a
8. *URP星见雅绝区零渲染(二) : 描边 - 知乎*. https://zhuanlan.zhihu.com/p/1948494678707115552
9. *『モンスターハンターストーリーズ3』のアニメ調表現はこうして作られた。光と陰影表現の工夫、処理工程の大幅改造【CEDEC2026】 | ゲーム・エンタメ最新情報のファミ通.com*. https://www.famitsu.com/article/202608/83946
10. *20260421 水墨画笔触2D、3D实现调研 - 泥烟的客栈*. https://knight02-bit.github.io/site/blog/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A/20260421%20%E6%B0%B4%E5%A2%A8%E7%94%BB%E7%AC%94%E8%A7%A62D%E3%80%813D%E5%AE%9E%E7%8E%B0%E8%B0%83%E7%A0%94
11. *Going Home - The FWA*. https://thefwa.com/cases/going-home
12. [
      リアルタイムレイトレーシングを用いたNPRペイント風レンダリング | CEDEC2025
    ](https://cedec.cesa.or.jp/2025/timetable/detail/s6792ff0814ddd/)
13. [[INDEX] 카툰 렌더링 : Update](https://techartnomad.tistory.com/347)
14. *Поговорим о шейдерах, их проектировании и Unity / Хабр*. https://habr.com/ru/articles/564892/
15. [[Blender] 툰쉐이더Toon Shader (2) - UV Mapping과 툰쉐이더, 아웃라인 만들기](https://velog.io/@zlekfl0311/Blender-%ED%88%B0%EC%89%90%EC%9D%B4%EB%8D%94Toon-Shader-2-UV-Mapping-%EC%95%84%EC%9B%83%EB%9D%BC%EC%9D%B8-%EB%A7%8C%EB%93%A4%EA%B8%B0)
16. *Cell Shading. Имитация плоского в объёме или как сделать аниме без аниме / Хабр*. https://habr.com/ru/companies/ruvds/articles/660585/
17. *ハッチングシェーダー - ねこおもちのおもち屋さん - BOOTH*. https://booth.pm/ja/items/4453677
18. *リアルタイムレイトレーシングを用いた ペイント風レンダリング NPR*. https://www.siliconstudio.co.jp/rd/presentations/files/CEDEC2025/CEDEC2025_NPR_MinakoYamahiro.pdf
19. *SPIN A TALE ー 紡ぐ物語 ー｜株式会社イヴレス ブランドサイト*. https://brand.ivress.co.jp/
20. *GitHub - HakuWang/Ink-wash-Rendering: using Unity3d and shader codes to achieve Chinese ink-wash rendering effects · GitHub*. https://github.com/HakuWang/Ink-wash-Rendering
21. *把任意贴图实时改造成手绘质感：一套通用绘画感Shader方案-CSDN博客*. https://blog.csdn.net/weixin_29011395/article/details/166819080
22. *카툰 렌더링*. https://hanbyori.github.io/ToonShader/
23. *制作事例：Lottieのアニメーションを手描き風に動かしたい！SVGとWebGLを使った2つのアプローチ - ICS MEDIA*. https://ics.media/entry/230119/
24. *《宋代水墨国漫3D：动态镜头笔触连贯的开发拆解》 - 技术专栏 - Unity官方开发者社区*. https://developer.unity.cn/projects/68f1eb1eedbc2a001dc78f88
25. *【WebGL】シェーダーを使って3D空間でスプライトアニメーションさせる - KAYAC Engineers' Blog*. https://techblog.kayac.com/webgl-sprite-animation
26. *HONKA RE:FRAME! | Case Study | Garden Eight Patio*. https://patio.garden-eight.com/case-studies/honka-reframe

---

## main-session review (2026-10-09)
Parallel deep research (ultra) report, saved verbatim. read in full (26,872 chars). checks:
| claim | check | verdict |
|---|---|---|
| Capcom, Monster Hunter Stories 3, CEDEC 2026: per-pixel approach fell to 7 FPS worst case | famitsu.com article dated 2026-08-14, text "最悪のケースでは7FPSにまで落ちる" | CONFIRMED |
| ICS MEDIA: Lottie output fed to PixiJS as a texture and treated with a fragment shader for a hand-drawn look | ics.media/entry/230119 | CONFIRMED, but the article is dated 2023-01-19 (the report does not say so) and the excerpt does not name Nikon: client name UNVERIFIED |
overlap: the Silicon Studio CEDEC 2025 hatching-from-noise item is already in D3 (Table B2). new vs D3: Zhihu structure-tensor hatching, ZZZ outline width, Song-ink Unity article, CSDN 2026-09-28 post, Garden Eight HONKA, Capcom 7 FPS.
not re-checked: Zhihu pages, Korean index, CSDN post, Unity China article claims (120 examples, under 20 ms).
