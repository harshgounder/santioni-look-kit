#!/bin/sh
# generate one image with Codex's built-in image_gen (ChatGPT login, gpt-image-2) and save it next to the prompt
# usage: tools/codex_img.sh PROMPT.txt [REF.png ...]   (writes PROMPT.png, PROMPT.run.jsonl, PROMPT.err.txt)
# REF images are attached with -i as identity/style references (A1 lesson: without one the character drifts)
# notes (tested 2026-10-10): the built-in tool takes no size or quality; orientation follows the prompt wording.
# the image is copied from THIS run's own thread folder, so parallel runs can't grab each other's output.
p="$1"; shift; out="${p%.txt}"; dir=$(dirname "$p")
refs=""; for r in "$@"; do refs="$refs -i $(realpath "$r")"; done
codex exec $refs --json --skip-git-repo-check --sandbox read-only -c model_reasoning_effort=low -C "$dir" \
"Use the built-in image_gen tool exactly once (never the CLI fallback). Use this prompt verbatim, do not rewrite or add to it:

$(cat "$p")

Do nothing else after the image is generated." \
  < /dev/null > "$out.run.jsonl" 2> "$out.err.txt"
code=$?
thread=$(head -1 "$out.run.jsonl" | grep -oE '[0-9a-f-]{36}')
src=$(ls -t "${CODEX_HOME:-$HOME/.codex}/generated_images/$thread/"*.png 2>/dev/null | head -1)
[ -n "$src" ] && cp "$src" "$out.png"
echo "$out exit=$code thread=$thread $(python3 -I -c "from PIL import Image; print(Image.open('$out.png').size)" 2>/dev/null || echo NO-IMAGE)"
