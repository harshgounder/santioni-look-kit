# Task Run Results

**Run ID:** trun_c47f3b07f8f245ae97e933c7ebb77190
**Status:** ✅ completed
**Processor:** ultra
**Created:** 2026-10-09T12:14:44.649455Z
**Modified:** 2026-10-09T12:20:30.856796Z

## Output

# An Ink-Craft Art Bible for Scrollable Web Comics

## Executive Summary

- **Build Tone With Geometry**: A relief block prints its raised surface; cutting exposes paper, while wood engraving can preserve black lines or carve white ones [1]. -> Store paper, solid ink, and hatch geometry as separate layers, not a single noisy grayscale image.
- **Choose The Right Ancestors**: Bewick-style engraving, Ward's wordless narratives, Booth's pen imitation of engraving, and modern lino each solve a different design problem [1][12][8][15]. -> Borrow mechanisms, not an undifferentiated vintage filter.
- **Anchor The Actual Commission**: Active Theory describes Belgian comics, fantasy, mythology, heavy ink, and ultra-contrast as references; its opening is near-colorless and its color intensifies at the drink [21]. -> Plan that reveal as an authored story beat, not random scroll-dependent saturation. **September 2026 source.**
- **Keep Inking Dialects Distinct**: Ligne claire's even contours, Moebius's airy drawing, and dense engraved hatching are useful opposites, not interchangeable instructions [22][23][14]. -> Give each scene one dominant ink grammar.
- **Treat Spot Ink As A Plate**: Risograph's colors require separate passes and can misregister; a comic color hold instead recolors selected black linework [20][26]. -> Maintain independent color and ink masks; choose overprint or hold deliberately.
- **Design The Gutter In Time**: Active Theory used a scrollable storyboard, comic-panel shader, walk-cycle prototype, and scroll/cursor-responsive camera [21]. -> Make reveal distance and resting states part of the storyboard.
- **Audit Model Claims**: Midjourney style-reference codes are version-sensitive; model adapters differ in base model and license [6][29][36]. -> Record exact code, software version, weight, adapter terms, and human corrections with every production asset.
- **Measure A House Style, Not A Historical Law**: The numerical coverage and line-ratio limits below are proposed production tolerances, not measurements attributed to Bewick, Mignola, or Active Theory. -> Proof at actual mobile scale and revise the tolerances against approved frames.

## 1. Relief Printing: Make Every Mark Explain Its Light

### Bewick and the block: two ways to leave a line

In relief printing, ink transfers from the uncut, raised surface: a cut reads as paper-white. A side-grain woodcut or linocut encourages confident broad gouges, standing black masses, and visible tool decisions; end-grain wood engraving permits much finer marks with engraving tools. Linoleum has no wood grain to steer the cut. These are material distinctions, not names for the same Photoshop texture [1][2][13].

The Wood Engravers' Network distinguishes **white-line** engraving, where each incised mark is light, from **black-line** engraving, where the artist clears around a retained raised line. Bewick is the crucial historical model for a white mark that opens up darkness. Doré is also a warning about attribution: an illustration credited to Gustave Doré could be engraved by another craftsman, including Hélidore-Joseph Pisan; separate image designer from block cutter when citing a historical print [1][9].

For a hooded face, begin with a contiguous black under the brim. Lift narrow white cuts for the rim light, then leave a field of paper for the cheek. If instead the image demands white ground and dark hatches, draw surviving black strokes as if the background were carved away. Escher's museum explains that fine crosshatching in an engraving creates apparent grays, while lithography better accommodated some of his more extensive gray tonal effects. Therefore, a continuous gray airbrush under a woodcut filter defeats the mechanism [14].

### Ward and Masereel: darkness can carry a wordless plot

Frans Masereel made wordless woodcut narratives including *The Book of Hours*; Lynd Ward encountered Masereel's example while studying in Leipzig, then published *Gods' Man*, a wordless wood-engraved novel, in **October 1929**. Their relevance is sequential storytelling: silhouettes and cuts must carry action even with no caption to rescue an unclear pose [11][12]. Franklin Booth achieved a related appearance using **pen and ink** rather than a block, having learned from reproduced engravings. That is particularly useful for a digital kit: reproduce the logic of light and mark, not falsely label a simulated pen drawing a print [8].

Contemporary lino offers a practical proofing model. Angie Lewin discusses deciding between black drawn lines and cut-out white ones; Ben Sands describes each cut as letting another streak of light into a block; Eric Gaskell stresses repeated proofs. Make the equivalent digital proof at final viewport size, and reject any hatch band that becomes a gray blur or loses its directional cuts [15]. **Decision:** specify whether every scene is fundamentally a carved-white-on-black scene or a retained-black-on-paper scene before generating assets.

## 2. Comic Inking: Assign Each Scene One Legible Grammar

Active Theory's own **September 17, 2026** account names Belgian comic artists, fantasy, mythology, *Mad Max*, and *2001* among the project inspirations; it does **not** establish that every artist below was on its moodboard. Its stated visual target is brute colors, ultra-contrast, and heavy ink, organized as comic panels [21]. The comparisons below are design analyses to test, not rules quoted from those artists.

| Tradition / artist | Working visual rule for this kit | Appropriate job and risk |
|---|---|---|
| Mike Mignola / *Hellboy* | Make silhouette and connected, spotted shadow read before adding fine detail. Reserve hatching for secondary texture; do not fill every black with etching. | Hood, face, doorways; a literal character or uniquely recognizable composition would become imitation rather than craft analysis. |
| Moebius / Jean Giraud | Keep distant contours and interiors fine, preserve broad unmarked sky or architecture, and allow color to matter: Moebius described color as important to his work [23]. | Breath and distance between dark passages; avoid calling all Moebius work monochrome. |
| Hergé / Joost Swarte, ligne claire | Use clean, relatively even contours and clearly resolved objects; Swarte identifies the Belgian lineage and describes his even contour approach [22]. | Navigable props and readable miniature panels; uniform strokes everywhere flatten a dramatic shadow. |
| Sergio Toppi | Let an asymmetric figure, patterned areas, and page composition work as one graphic shape; his *Sharaz'de* belongs to his striking black-and-white sequential practice [38][37]. | Ornamental inset or mythic interlude; too much pattern competes with the focal silhouette. |
| Bernie Wrightson | Use meticulous pen texture selectively for gothic surfaces; his *Frankenstein* illustration project is a reference for unusually sustained pen-and-ink detail [18]. | One close-up, not every scrolling frame. |
| Jorge Zaffino | Favor apparently spontaneous brush/pen energy backed by sound drawing; Michel Fiffe emphasizes the construction underlying the apparent looseness [25]. | A rough frame or action beat; random wobble cannot substitute for anatomy. |
| Sean Phillips / Scott Williams | Phillips describes refined pencils followed by brush and nib, with black ink; Williams describes the practical distinction between brush, crowquill, and ruled strokes [41][24]. | Contemporary counterexamples to indiscriminate algorithmic hatching: choose tools and edges by function. |

The takeaway is **selective borrowing**. The proposed house hybrid uses Mignola-like shadow *logic*, white-line relief *logic*, ligne-claire readability for interface-critical objects, and occasional engraving-like form hatches. It should not reproduce any living artist's signature character, arrangement, or purported personal brushwork. Treat contour as a boundary, interior strokes as descriptions of volume or material, and the spotted black as a single lighting decision; a hatch must bend with the plane it describes rather than form an all-over diagonal screen.

**Case study - the hooded entrance.** First check the figure as a thumbnail in pure black and paper white: if the hood does not read, finer hatching cannot fix it. In the next pass, add directional short cuts only where they explain the hat brim, sleeve turn, or rough stone. In the final pass, reserve even-lined contours for bottles and clickable objects. This makes each source tradition perform a different job rather than blending three incompatible line systems into one synthetic texture.

## 3. One Spot Ink And A Color Script With A Payoff

### Active Theory's reveal is a narrative change, not a tint slider

The studio describes an initially neutral, almost colorless world whose color becomes intense at the moment of drinking; its walkthrough includes entry into a cathedral and the reveal of three bottles [21]. A separate **October 2026** design write-up describes red-and-black passages and a blue accent, so **one spot color per scene is this kit's proposed constraint, not a claim that the original always uses one** [5].

Pixar's color-script teaching describes planning color over a story's emotional progression rather than treating frames independently [16]. Apply that principle to a scroll map: ink-and-paper establishing scene; small isolated spot on a clue; hold a near-monochrome anticipation panel; make one controlled color event at the drink; then permit a changed accent regime in the aftermath. The blackout immediately before the reveal matters as much as the reveal itself. **Decision:** approve the color progression as thumbnails before calibrating WebGL shader values.

| Device | Physical or comics mechanism | Digital implementation and caveat |
|---|---|---|
| One-color relief | Ink and bare substrate supply strong binary contrast [1]. | Paper and black masks; do not introduce hidden neutral grays. |
| Risograph spot plates | Each color prints in its own pass; small registration shifts can occur [20]. | A separate spot mask and optional controlled offset. Misregistration must be purposeful, not global blur. |
| Duotone / overprint | A second ink changes a selected region and its overlap with black. | Define one accent layer and an explicit overlap rule; simulate its result in sRGB but proof against print references. |
| Comic color hold | Select black linework is printed or displayed in another color rather than simply coloring beneath it [26]. | Tag particular contours, such as the bottle glint, for recoloring; preserve all other outlines. |

Riso's slight registration drift is a consequence of multiple passes, not permission to move all channels on every asset. A single precise color hold at a dramatic focal point often gives a stronger cue than spreading semi-transparent red through every hatch. Also give the event a caption or motion cue: accessibility guidance says color cannot be the sole conveyor of information [43].

## 4. Turn Panel Grammar Into Scroll-Dependent Timing

Scott McCloud's transitions offer a useful editing vocabulary: **moment-to-moment** holds attention; **action-to-action** advances an act; **subject-to-subject** changes viewpoint in the same situation; **scene-to-scene** jumps place or time; **aspect-to-aspect** tours an atmosphere; and **non sequitur** rejects an obvious narrative connection. Treat those as a classification exercise from *Understanding Comics*, not six visual filters. Eisner's sequential-art tradition likewise makes framing, staging, and reading order central to the experience [44][17].

A print gutter asks a reader to infer omitted motion between two fixed pictures. A vertical web gutter also consumes **scroll time**: increasing its height can delay the answer to a question in the panel above, while a tightly grouped cluster can accelerate an exchange. McCloud's account of the digital canvas challenges the assumption that a screen must imitate a paper page; nevertheless, a narrow mobile viewport still makes readable panel width, caption order, and a finite loading budget essential [17]. Do not pretend that one pixel-to-second conversion holds across all scrolling devices.

**Case study - the cathedral and drink.** Active Theory made a scrollable storyboard, built a custom shader for comic panels, tested an early walk cycle, and used scroll-responsive camera tilt/parallax and cursor displacement [21]. Translate that into four controllable beats: (1) a broad establishing panel with a long pause; (2) two short subject-to-subject panels linking figure and bottle; (3) a tall uninked gutter that withholds the gesture's outcome; (4) a larger close-up with the spot-color event. Lock caption boxes to their panel's semantic text rather than baking words into an AI-generated image.

**Interaction rule:** scrolling determines reveal order; WebGL may add depth but must never change which action occurs. Keep an HTML reading sequence and still-image fallback, allow reduced motion, and do not make cursor movement mandatory on touch devices. A rough hand-inked frame can change width at corners and join imperfectly, but stable panel edges and generous whitespace make the visual irregularity intentional. **Decision:** test the whole story both as a motionless, single-column comic and as an interactive scene; if the former fails, another parallax layer is not the remedy.

## 5. Use 2025-2026 Image Tools As Drafts, Not Printmasters

Active Theory says Midjourney helped its storyboard, which is evidence for AI in **previsualization**, not proof that the final inks were an unedited model output [21]. Midjourney's official documentation accepts an image or numeric code via `--sref`; `--sw` adjusts reference strength over **0-1000**, with **100** the documented default. Its style-reference versions affect code appearance, so archive `--sv` alongside the code and a rendered approval frame [6].

A community page labels `--sref 4149639536` a teal-orange, spot-black noir-comics / Mignola-homage treatment, but its label is **not a controlled test, license, or assurance of a one-color result** [45]. No comparably verified, version-pinned numeric codes for woodcut, lino, Doré-like engraving, or Moebius-like ink are established in the sources used here. Prefer your own permitted reference image, or generate with `--sref random`, select a result by a reproducible visual test, and log its code and version [6]. Do not put living artists' names in production prompts merely to evade art direction.

| Adapter or community asset | Model / trigger | Listed license and production verdict |
|---|---|---|
| Civitai, *Woodcut/Etching/Engraving Print Art Style*; **2024-08-08** [29] | Stable Diffusion 1.5; `woodcut, monochrome` [29]. | CreativeML Open RAIL-M Addendum is listed [29]. Creator flags anatomy and blur problems [29]; use for textures or reference, not unattended people. |
| Civitai, *Ink Art XL*; **2024-01-03** [28] | SDXL 1.0; `ink art`, `line art` [28]. | CreativeML Open RAIL++-M Addendum is listed [28]; test whether it actually delivers contiguous blacks. |
| Civitai, *Crosshatch Drawing Style*, v1.1; **2025-01-25** [36] | FLUX.1-dev-fp8; `crosshatch drawing`; creator suggests approximately **0.7-1** weight [36]. | FLUX.1-dev noncommercial base terms are identified [36]. Do **not** assume a freely viewable adapter clears commercial deployment. |
| Hugging Face, *engraving-sdxl-lora-001*; date not stated | SDXL 1.0; card provides `<s0><s1>` embedding tokens [27]. | Card lists `openrail++` [27]. Verify both embedding and adapter files and their permissions. |
| Hugging Face, *manga-ink-screentone*; date not stated | SDXL; `m4ng41nk` [33]. | `openrail++` tag [33]; **reject for clean woodcut master art** if its screentone masquerades as carved marks. |
| Hugging Face, *krea-2-inked-comic-crosshatch-lora*; date not stated | Krea-2 Turbo [32]. | Card lists `krea-2-community-license` [32]; inspect original terms before commercial use. |

These are **card metadata, not independent print-quality endorsements**; their dates refer to posted versions where stated, not to the current status of permissions. Search tags such as engraving and crosshatch are not evidence that an adapter respects a specific artist's technical practice. The newer crosshatch asset is useful to test as a form-texture proposal, but its base-license restrictions and line-density behavior make it a poor unreviewed final-asset dependency.

Use a controlled descriptive prompt such as: `black ink on warm uncoated paper, hand-cut white-line highlights, large contiguous solid-black hood shadow, sparse curved parallel hatching following sleeve form, clear unmarked white background, one opaque vermilion spot-ink layer on bottle only, three readable comic panels, hand-inked irregular borders; no gradients, gray wash, halftone dots, photorealism or lettering`. Prompts are **requests, not guarantees**. Produce a silhouette pass, remove false gray and stray texture by thresholding/manual drawing, rebuild the hatch field as editable vectors, and apply the color mask and text separately.

| Failure seen in candidate output | Why it fails the craft test | Correction before release |
|---|---|---|
| Gray mush or smoky gradients | Tone has no identifiable retained ink or cut-paper geometry [1]. | Redraw values as black, white, and deliberate hatch bands. |
| Fake halftone / all-over AI texture | Dot screens and local hatches serve different reproduction logics; surface noise erases focal hierarchy [14]. | Reject dot layers unless a separately specified print-comics effect. |
| Dense crossing lines on every plane | Engraving's fine marks merge at display scale. | Reserve crossing for a named deep fold; prove at device size [15]. |
| Distorted face, hands, bottle or type | Model-specific creator reports anatomy and blur problems [29]. | Draw critical anatomy and lettering by a human; check silhouette and captions independently. |

**Decision:** approve outputs by topology and readability tests, not by whether the prompt contains the word `woodcut`.

## 6. Separate Craft Borrowing From Artist And License Risk

The US Copyright Office's **January 2025** copyrightability report says prompt instructions alone do not necessarily give a human sufficient control over expressive elements; protection can attach to human-authored selection, arrangement, or modifications on the facts of a particular work [7]. Its **May 2025 prepublication** training report distinguishes an unprotected style in itself from reproducing protected expression and discusses potential market harm from stylistic imitation [35]. These reports do not grant a blanket right to train on or copy any living artist, nor establish that every stylistic resemblance infringes.

For a commercial reusable kit, document reference permissions, actual model/base-model/adapter terms, and the human edits on each approved asset. Describe operations such as `connected shadow mass`, `white-cut rim light`, and `form-following parallel hatches` instead of requesting a living artist's exact recognizable drawing. Commission an illustrator for the key figure and source hero image; use permitted model drafts for iteration. That approach also solves an aesthetic problem: a hand-adjusted bottle contour and consciously placed black shadow are more repeatable than a generic model's decorative noise. **Decision:** ship process-defined geometry and licensed assets, not prompts naming a living creator as the product specification.

## 7. Production Art Bible: Explicit, Testable House Limits

The values in this table are **proposed acceptance thresholds for this project**, not historical measurements or rules asserted by any cited artist. Relief-print and comic references justify what to measure; viewport proofs determine whether the chosen numbers work [1][15][21]. Measure black occupancy **after hatch strokes have been rasterized**, excluding the separate color layer; therefore black and bare-paper percentages sum to 100% on the uncolored panel.

| Control | Proposed acceptance limit | Rationale / reject condition |
|---|---|---|
| Tone vocabulary | **3 mark states**: paper, contiguous black, directional hatch; optional second crossing band only in localized deep shadow. No continuous grayscale in master ink. | Cut versus raised surface should be legible [1][14]. |
| Bright / dark black occupancy | Bright narrative panel **20-35%** black, **65-80%** paper; dramatic panel **40-55%** black, **45-60%** paper. Count at final display size. | House targets for strong silhouette while keeping room to breathe, not universal art-history statistics. |
| Line hierarchy | Main silhouette contour **2-3x** interior description stroke; frame stroke **1.5-2.5x** interior; never let an interior mark compete with a focal outline. | Separates composition from texture; target ratio must survive raster proof. |
| Hatch fill | First family follows local plane or volume. Try gap:stroke-width **4:1**, **2:1**, or **1:1**, approximating **20%**, **33%**, and **50%** ink coverage in an ideal repeated parallel field. | Coverage follows `w/(w+gap)`, an idealized geometry formula; printed or sampled lines require proof. |
| Crosshatching | If needed, second family crosses at about **45-75 degrees**, confined to **under 10%** of panel area. Use solid black instead of repeatedly crossing large shadow areas. | A restrained proposed limit prevents moire and gray mush; Escher shows crossings can create optical grays [14]. |
| Spot color | **One hue per scene** on its own mask. Suggested pre-reveal coverage **0-5%** of visible panel; dramatic reveal **10-25%**. Black remains a distinct ink layer. | Protect the authored reveal; Active Theory's actual color trajectory changes at the drink [21]. |
| Roughness | Irregular border edges only, with a stable caption safe zone. No uniform random wobble across every object; no generated text in image plates. | Rough framing must not compromise reading order. |
| Motion and accessibility | All action/captions readable without WebGL; reduce animation when requested; provide a non-color cue for any plot-essential accent. | Scroll effects enhance an already coherent sequential comic [21][43]. |

**Implementation:** keep layers named `paper`, `black_mass`, `contour`, `hatch_1`, `hatch_2`, `spot`, `frame`, and `caption`. The image generator may propose shapes, but the approved deliverable is an editable, resolution-tested mask set; a shader may animate the color mask while HTML owns the caption. For each frame, review a 64-pixel-wide silhouette thumbnail, the intended phone viewport, and a magnified technical proof. If the thumbnail loses the protagonist, remove hatching before increasing it.

**Case study - three states of the same bottle.** Establishing panel: paper bottle and spare black contour, no spot. Approach panel: a black doorway directs the eye toward one small accent glint. Drinking panel: a connected shadow anchors the figure while a larger opaque spot enters as an unmistakable event. Those are proposed storyboard decisions, not a claim about the exact frame-by-frame source-site artwork; the actual production account supports the near-colorless-to-intense story transition [21].

## Synthesis: A Hybrid That Preserves Its Contradictions

| Strategy | What makes it work | Scope / trade-off | Role in this kit |
|---|---|---|---|
| Wood engraving / Bewick logic | Carved white cuts model light on retained black [1]. | Precise texture; fine cuts may collapse on phones. | Hood rim lights and isolated form bands. |
| Woodcut / Ward-Masereel logic | Broad relief silhouettes carry wordless action [12][11]. | Powerful readability; less fine modeling. | Story-defining figures and large black masses. |
| Ligne claire / open-air drawing | Clean contours aid object recognition; Moebius also treats color as significant [22][23]. | Clarity can weaken gothic weight if used everywhere. | Props, navigation, and pauses. |
| Mignola-style shadow analysis / contemporary ink | Connected shadows and selective brush/nib strokes create dramatic hierarchy [41]. | Too much darkness hides the interaction target; direct mimicry brings ethical risk. | Focal shadow decisions, not copied compositions. |
| Riso plate / color script | Separate ink can structure a story-level emotional turn [20][21]. | Misregistration or excess accent becomes visual noise. | One authored color reveal per scene. |
| Image-model draft / human finishing | Rapid previsualization is compatible with studio storyboarding [21]. | Version, licensing, anatomy, and texture drift require oversight [6][29]. | Explore first; redraw, proof, and own the final geometry. |

The non-obvious tension is that **engraving seeks tonal granularity while a scroll comic needs instant silhouette recognition**. The solution is not an averaged style: broad relief shapes own the first reading, selective white cuts own the second reading, and form hatches reward a third. Similarly, ligne claire should clarify the bottle while rough ink can destabilize the surrounding cathedral; neither must govern the entire picture. Active Theory's documented scrollable storyboard and near-colorless-to-intense arc demonstrate why the strongest specification is a **sequence of decisions**, not a single global style prompt [21].

## References

1. *The Wood Engraving Process - Wood Engravers Network*. https://woodengravers.org/aboutwen/about-the-process/
2. *Wood Engraving - Letterpress Commons*. https://letterpresscommons.com/wood-engraving
3. *Not Supported*. https://santionispirits.com/
4. *Santioni Spirits - Awwwards SOTD*. https://www.awwwards.com/sites/santioni-spirits
5. *Active Theory Unveils Santioni Spirits' Notturno Experience*. https://abduzeedo.com/active-theory-unveils-santioni-spirits-notturno-experience
6. *Style Reference – Midjourney*. https://docs.midjourney.com/hc/en-us/articles/32180011136653-Style-Reference
7. *Copyright and Artificial Intelligence, Part 2 Copyrightability Report*. https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf
8. *Franklin Booth - Illustration History*. https://www.illustrationhistory.org/artists/franklin-booth
9. *Hélidore-Joseph Pisan - Les Eaux Chaudes (Basses-Pyrénées), from "Les Modes Parisiennes" - The Metropolitan Museum of Art*. https://www.metmuseum.org/art/collection/search/397189
10. *François Pannemaker | Artist | Royal Academy of Arts*. https://www.royalacademy.org.uk/art-artists/name/adolphe-francois-pannemaker
11. *The Written Image and the Wordless Novel | Unframed*. https://unframed.lacma.org/2014/10/20/written-image-and-wordless-novel
12. *Collection: Lynd Ward Collection | Archives and Special Collections at Rutgers*. https://archives.libraries.rutgers.edu/repositories/11/resources/389
13. *Linocut | Tate*. https://www.tate.org.uk/art/art-terms/l/linocut
14. *Wood engraving | Museum Escher in The Palace*. https://www.escherinhetpaleis.nl/en/about-escher/techniques/wood-engraving
15. *Top Linocut Tips from Leading Printmakers - Jackson's Art Blog*. https://www.jacksonsart.com/blog/2023/02/02/top-linocut-tips-from-leading-printmakers
16. *Khan Academy | Khan Academy*. https://www.khanacademy.org/computing/pixar/art-of-lighting/introduction-to-virtual-lighting/v/colorscripts
17. *scottmccloud.com - The "Infinite Canvas"*. https://scottmccloud.com/4-inventions/canvas
18. *Biography – Bernie Wrightson*. https://www.berniewrightson.com/biography
19. *Risograph Printing – Imaging Center*. https://campus.collegeforcreativestudies.edu/imaging-center/tag/risograph-printing
20. *Riso Printing Guide & Online Quote | Duplikat, Margate*. https://www.duplikat.co.uk/riso-print-guide
21. *The Notturno Experience: How Active Theory Built Santioni Spirits' Launch | LBBOnline*. https://www.lbbonline.com/news/the-notturno-experience-how-we-built-santioni-spirits-launch
22. *Joost Swarte’s “Smart Design” | The New Yorker*. https://www.newyorker.com/culture/cover-story/cover-story-2018-05-14
23. *The Last Moebius Interview - Heavy Metal Magazine*. https://www.heavymetal.com/post/the-last-moebius-interview
24. *BI24_COV*. https://www.twomorrows.com/media/Draw22Preview.pdf
25. *Jorge Zaffino – Michel Fiffe*. https://michelfiffe.com/?p=486
26. *3 Ways To Color Lineart (Color Hold/Knock Out a Color) - Learn CSP*. https://www.pipelinecomics.com/learncsp/how-to-do-color-holds-on-hair
27. *MaxNoichl/engraving-sdxl-lora-001 · Hugging Face*. https://huggingface.co/MaxNoichl/engraving-sdxl-lora-001
28. *Ink Art XL - v1.2 | Stable Diffusion XL LoRA | Civitai*. https://civitai.com/models/245878/ink-art-xl
29. *Woodcut/Etching/Engraving Print Art Style - v1.0 | Stable Diffusion 1.x LoRA | Civitai*. https://civitai.com/models/630799/woodcutetchingengraving-print-art-style
30. *k2styles/krea-2-inked-comic-crosshatch-lora · Hugging Face*. https://huggingface.co/k2styles/krea-2-inked-comic-crosshatch-lora
31. *LICENSE.md · black-forest-labs/FLUX.1-dev at main*. https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md
32. *ilkerzgi/krea-2-inked-comic-crosshatch-lora · Hugging Face*. https://huggingface.co/ilkerzgi/krea-2-inked-comic-crosshatch-lora
33. *strkyyy/manga-ink-screentone · Hugging Face*. https://huggingface.co/strkyyy/manga-ink-screentone
34. *Copyright and Artificial Intelligence | U.S. Copyright Office*. https://www.copyright.gov/ai
35. *Copyright and Artificial Intelligence, Part 3: Generative AI Training Pre-Publication Version*. https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-3-Generative-AI-Training-Report-Pre-Publication-Version.pdf
36. *Crosshatch Drawing Style - v1.1 | Flux LoRA | Civitai*. https://civitai.com/models/1042061/crosshatch-drawing-style
37. *The Toppi Gallery (Series) - Magnetic Press*. https://www.magnetic-press.com/toppi-gallery
38. *Sergio Toppi - Lambiek Comiclopedia*. https://www.lambiek.net/artists/t/toppi_sergio.htm
39. *Creators 101 :: What is CANVAS?*. https://www.webtoons.com/en/creators101/webtoon-canvas
40. *“Thank God for Comics”: The Daniel Warren Johnson Interview - The Comics Journal*. https://www.tcj.com/thank-god-for-comics-the-daniel-warren-johnson-interview
41. *"We Get To Do Whatever We Want!": An Interview with Sean Phillips - The Comics Journal*. https://www.tcj.com/we-get-to-do-whatever-we-want-an-interview-with-sean-phillips
42. *A Deep Dive into Midjourney SREF codes | SREF Codes Library | Midlibrary*. https://midlibrary.io/midguide/deep-dive-into-midjourney-sref-codes
43. *Understanding Success Criterion 1.4.1: Use of Color | WAI | W3C*. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color
44. *Comics and Sequential Art - willeisner.com*. http://www.willeisner.com/library/comics-and-sequential-art.html
45. *Teal-Orange Spot-Black Noir Comics --sref 4149639536*. https://promptsref.com/srefcodedetail/--sref%204149639536

---

## main-session review (2026-10-09)
Parallel deep research (ultra) report, saved verbatim. read in full (31,229 chars). checks:
| claim | check | verdict |
|---|---|---|
| Midjourney `--sw` 0 to 1000, default 100; `--sv` versions matter for codes | docs.midjourney.com Style Reference page via Parallel fetch | CONFIRMED. extra: in V7, `--sv 6` is default; sref codes only work with `--sv 4` and `--sv 6` |
| wood engraving: a mark makes a non-printing "white line"; clearing wood around a line leaves a "standing black line" | woodengravers.org process page (dated 2025-01-26) | CONFIRMED |
important caveat the report states itself: the numeric art-bible limits (black occupancy 20-35% / 40-55%, contour 2-3x interior, crosshatch under 10% of area, spot 0-5% pre-reveal) are PROPOSED house limits, not measured from Santioni or any artist. they must be calibrated against real Santioni frames (we have 9 clips + 6 making-of clips in original/) before use.
not re-checked: civitai LoRA licence lines, the sref 4149639536 page, Copyright Office report quotes.
