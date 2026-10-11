#!/usr/bin/env bash
# verify the project state against STATE-LEDGER.md: run this FIRST after any context compaction, before
# believing a summary. checks git, key commits, key files, and re-runs every test suite with expected counts.
# usage: bash tools/verify_state.sh [--quick]   (--quick skips the browser suites)
cd "$(dirname "$0")/.." || exit 1
pass=0; fail=0
ok()  { echo "PASS  $*"; pass=$((pass+1)); }
bad() { echo "FAIL  $*"; fail=$((fail+1)); }
chk() { if eval "$2" >/dev/null 2>&1; then ok "$1"; else bad "$1"; fi; }

echo "== git"
git fetch -q origin 2>/dev/null
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/master)" ] && ok "HEAD is pushed ($(git rev-parse --short HEAD))" || bad "HEAD differs from origin/master"
[ -z "$(git status --porcelain)" ] && ok "working tree clean" || echo "WARN  uncommitted changes: $(git status --porcelain | wc -l) files"
[ "$(gh repo view harshgounder/santioni-look-kit --json visibility -q .visibility 2>/dev/null)" = "PRIVATE" ] && ok "repo is private" || bad "repo visibility not PRIVATE"
# commits that carry the claims in STATE-LEDGER.md (hash: what it proves)
while read -r h what; do
  [ -z "$h" ] && continue
  git cat-file -e "$h^{commit}" 2>/dev/null && ok "commit $h $what" || bad "commit $h missing ($what)"
done <<'EOF'
5dd1ca3 sound module part 1
77df74a hold interaction
1279d50 CC0 walk
9a9e887 voice-over
ff68294 slice-2 review fixes + titles
ca77df4 engraved ground marks
d8884ac staging + footsteps + red mix fix
f935f72 measure.py v2
de0c4b1 slice-1 fixes 7 6 16 9 14 10 15
ac8e409 slice-1 fixes 17 11 5 + reviewer fixes
6222889 slice-1 fix 8 retarget
6deaf8b art gate v2 on every beat
0ceb2c8 crumble
b8ad3bf character fix 3 robe + hood
7e5f3d4 carousel + glass
6b80c89 quality tiers + review fixes
EOF
echo "== nothing of the reference ships"
[ -z "$(git ls-files | grep -E '^original/|D5-frames|m1/frames|\.local.*\.glb|quaternius-ual-standard\.glb|fonts-src')" ] && ok "no reference/local-only files tracked" || bad "reference or local-only files are tracked"
git log --format='%an %b' | grep -qiE 'claude|anthropic|co-authored' && bad "Claude attribution found in commits" || ok "no Claude attribution in commits"

echo "== key files"
for f in HANDOFF-2026-10-10.md STATE-LEDGER.md art/ART-BIBLE.md art/SOUND-BIBLE.md art/QUALITY-AUDIT.md art/character/SOURCES.md \
  lab/src/audio/audio.js lab/src/audio/storysound.js lab/src/interaction/hold.js lab/src/look/mapsheet.js lab/src/look/titlesheet.js \
  lab/src/look/panel.js lab/src/scenes/story.js lab/src/scenes/story-script.json lab/public/chars/mapmaker-walk.min.glb \
  lab/public/audio/manifest.json lab/public/audio/vo-timestamps.json lab/public/fonts/Gloock-Regular.latin.woff2 \
  lab/tools/measure.py lab/tools/gate_selftest.py lab/tools/beats.mjs lab/tools/test-sound.mjs lab/tools/test-hold.mjs \
  lab/tools/test-agegate.mjs lab/tools/test-resize.mjs tools/sound/build_sound.py tools/sound/build_vo.py tools/audio_measure.py \
  lab/tools/inset-probe.mjs lab/tools/probe-story.mjs lab/tools/test_trail_rate.py lab/tools/shot.mjs \
  lab/tools/swim-probe.mjs lab/tools/test-longrun.mjs lab/tools/retarget-probe.mjs THIRD-PARTY-NOTICES.md \
  lab/tools/gate_beats.py art/GATE-RESULTS.md lab/src/look/crumble.js lab/src/scenes/crumble.js \
  lab/src/look/glass.js lab/src/look/carousel.js lab/src/scenes/inks.js lab/tools/test-carousel.mjs \
  lab/src/look/tiers.js lab/tools/test-tiers.mjs; do
  [ -f "$f" ] && ok "file $f" || bad "missing $f"
done
chk "manifest has exactly 33 sounds (7 loops, 18 one-shots, 8 voice clips)" "[ \$(python3 -c 'import json;print(len(json.load(open(\"lab/public/audio/manifest.json\"))[\"sounds\"]))') -eq 33 ]"

echo "== tests"
python3 -I lab/tools/gate_selftest.py >/tmp/vs-gate.txt 2>&1 && ok "gate self-test (5/5 cases judged right)" || bad "gate self-test: $(tail -1 /tmp/vs-gate.txt)"
python3 -I lab/tools/test_trail_rate.py >/tmp/vs-trail.txt 2>&1 && ok "ink trail same at 30/60/120/144 Hz (review #10)" || bad "trail rate: $(tail -1 /tmp/vs-trail.txt)"
(cd lab && npm run build >/tmp/vs-build.txt 2>&1) && ok "vite build" || bad "vite build"
if [ "$1" != "--quick" ]; then
  run() { local t=$1 want=$2; local out; out=$(cd lab && timeout 900 node tools/$t.mjs 2>&1 | grep -E 'passed|^PASS|^FAIL' | tail -1)
    echo "$out" | grep -qE "^$want" && ok "$t: $out" || bad "$t: got '$out', want '$want'"; }
  run test-agegate "12/12 passed"
  run test-hold "11/11 passed"
  run test-sound "29/29 passed"
  run test-resize "PASS no WebGL errors after resizes on the map and fog beats"
  run probe-story "12/12 passed"
  run test-carousel "11/11 passed"
  run test-tiers "12/12 passed"
  for d in 1 2; do out=$(cd lab && timeout 900 node tools/inset-probe.mjs --dpr $d 2>&1 | tail -1)
    echo "$out" | grep -q '^PASS' && ok "inset-probe dpr $d: $out" || bad "inset-probe dpr $d: $out"; done
  out=$(cd lab && timeout 900 node tools/inset-probe.mjs --resize 900x700 2>&1 | tail -1)
  echo "$out" | grep -q '^PASS' && ok "inset-probe after a resize: $out" || bad "inset-probe after a resize: $out"
  run swim-probe "PASS hatch lines fixed on the surface in world units"
  run test-longrun "PASS marks unchanged after 1 h and 100 h"
  out=$(cd lab && timeout 900 node tools/retarget-probe.mjs 2>&1 | tail -1)   # needs local test files; SKIP on a fresh clone
  echo "$out" | grep -qE '^(PASS|SKIP)' && ok "retarget-probe: $out" || bad "retarget-probe: $out"
  out=$(cd lab && timeout 900 node tools/beats.mjs --dead 2.5 --at 0.1,0.5,0.9 --out shots/gate-beats 2>&1 | grep -cE '^live')
  [ "$out" = "7" ] && ok "beats.mjs: 7/7 beats live (title fog night red crumble inks map)" || bad "beats.mjs: $out/7 live"
  # art gate v2 on those frames + two figure-only renders (art/GATE-RESULTS.md)
  (cd lab && node tools/shot.mjs --scene hatch --gpu nvidia --t 0.3 --out gate-figure-0.3 && node tools/shot.mjs --scene hatch --gpu nvidia --t 0.9 --out gate-figure-0.9) >/dev/null 2>&1
  out=$(python3 -I lab/tools/gate_beats.py lab/shots/gate-beats lab/shots/gate-figure-0.3.png lab/shots/gate-figure-0.9.png 2>&1 | tail -1)
  echo "$out" | grep -q '^PASS' && ok "art gate v2 on every beat + figure: $out" || bad "art gate: $out"
fi
echo "== $pass passed, $fail failed"
exit $((fail > 0))
