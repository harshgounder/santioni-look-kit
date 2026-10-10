#!/bin/sh
# generate one image with Codex's built-in image_gen (ChatGPT login, gpt-image-2) and save it next to the prompt
# usage: tools/codex_img.sh PROMPT.txt [REF.png ...]   (writes PROMPT.png, PROMPT.run.jsonl, PROMPT.err.txt)
# REF images are attached with -i as identity/style references (A1 lesson: without one the character drifts)
# notes (tested 2026-10-10): the built-in tool takes no size or quality; orientation follows the prompt wording.
# the image is copied from THIS run's own thread folder, so parallel runs can't grab each other's output.
# v2 (review #9): exits non-zero when codex fails or no image came out; an older PROMPT.png is archived to
# PROMPT.vN.png first, so a stale image can never be reported as this run's; reference paths may contain spaces.
p="$1"; [ -f "$p" ] || { echo "usage: codex_img.sh PROMPT.txt [REF.png ...] (no prompt file '$p')" >&2; exit 2; }
shift; out="${p%.txt}"; dir=$(dirname "$p")
# rebuild the arguments as "-i /abs/ref" pairs (POSIX sh has no arrays; this keeps spaces inside one word)
n=$#
for r in "$@"; do
  a=$(realpath -e "$r" 2>/dev/null) || { echo "reference not found: $r" >&2; exit 2; }
  set -- "$@" -i "$a"
done
shift "$n"
if [ -f "$out.png" ]; then i=1; while [ -e "$out.v$i.png" ]; do i=$((i + 1)); done; mv "$out.png" "$out.v$i.png"; fi
codex exec "$@" --json --skip-git-repo-check --sandbox read-only -c model_reasoning_effort=low -C "$dir" \
"Use the built-in image_gen tool exactly once (never the CLI fallback). Use this prompt verbatim, do not rewrite or add to it:

$(cat "$p")

Do nothing else after the image is generated." \
  < /dev/null > "$out.run.jsonl" 2> "$out.err.txt"
code=$?
thread=$(head -1 "$out.run.jsonl" | grep -oE '[0-9a-f-]{36}' | head -1)
src=""
[ -n "$thread" ] && src=$(ls -t "${CODEX_HOME:-$HOME/.codex}/generated_images/$thread/"*.png 2>/dev/null | head -1)
[ -n "$src" ] && cp "$src" "$out.png"
size=$(python3 -I -c "import sys; from PIL import Image; print(Image.open(sys.argv[1]).size)" "$out.png" 2>/dev/null)
echo "$out exit=$code thread=${thread:-none} ${size:-NO-IMAGE}"
[ "$code" -ne 0 ] && exit "$code"
[ -z "$size" ] && exit 1
exit 0
