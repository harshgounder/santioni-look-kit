# A1 results: can we generate the look with Codex image_gen? (2026-10-10)

model: Codex built-in image_gen on the ChatGPT login = gpt-image-2 (no 2.5, no size or quality control on this path; see logs/LOG.md 2026-10-10 A1). original character: an old cartographer in a long coat and wide-brim hat. prompts in `art/gen/*.txt`, pattern from `ART-BIBLE.md` section 5. post step: `tools/inkify.py` (snap to ink/paper + the beat's allowed colours, at 2x then box-downsampled). measured with `lab/tools/measure.py`.

| image | regime | target | raw | after inkify | verdict |
|---|---|---|---|---|---|
| p1-calm-ink | a. ink only | colour 0-8, black 25-33 | tan 0.3, black 42.2, grey 10.7, cross 30.1 | tan 0.3, black 44.2, grey 5.3, cross 28.5 | colour PASS, grey PASS after inkify, black too high (dark sky + cliff), crossing over Santioni's 22 (dense rock/grass texture) |
| p2-accent (round 1) | b. accent | blue 3-6, black 44-52 | blue 0.6, black 75.2, grey 13.7 | blue 0.6, black 80.2, grey 4.7 | FAIL: lantern too small, frame too dark |
| p3-ground (round 1) | c. ground | red 50-90 | red 14.4, grey 7.7 | red 14.4, grey 5.3 | FAIL: map filled the frame, red only behind it |
| p2-accent-v2 | b. accent | blue 3-6, black 44-52 | blue 3.8, black 61.3, grey 6.7 | blue 3.9, black 61.9, grey 4.3, cross 15.2 | blue PASS, grey PASS after inkify, crossing PASS, black above the dramatic band (between dramatic and night plate). identity drift: drew an old bearded man |
| p3-ground-v2 | c. ground | red 50-90 | red 72.3, grey 2.5 | red 72.4, grey 1.8, cross 16.7 | PASS on every check. came out portrait 1024x1536 |

## what we learned

1. the D5 prompt pattern gets the style on the first try (one hatch direction, solid black masses, teeth, no crosshatch by eye). gpt-image-2 draws hatch lines finer than 2 px, which reads as 8-14% grey; inkify fixes it (grey 1.8-5.3).
2. colour AREA has to be stated as composition, not palette: "the lantern is big in the frame (about one tenth)", "red field fills more than two thirds". with that, blue landed at 3.9% and red at 72%.
3. black share runs high (42-80%): gpt-image-2 likes night skies and big shadows. next prompt fix: name the paper share ("about two thirds of the picture is lit paper").
4. character identity drifts without a reference image ("the same cartographer" became a man in p2-v2). the kit needs a character sheet passed with `codex exec -i sheet.png`.
5. size is not a tool parameter here; orientation follows the prompt (wide scene -> 1536x1024, waist-up -> 1024x1536). say "wide landscape 3:2" or "tall portrait 2:3" in the prompt.
6. parallel runs must copy from their own thread folder (`~/.codex/generated_images/<thread>/`); one run copied the other's image. fixed in `tools/codex_img.sh`; the wrong copy is kept as `p2-accent-v2.WRONG-copy-of-p3.png`.
7. cost: about 123k-146k Codex input tokens per image (mostly cached), on the Plus limits.
