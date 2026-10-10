# character sources (provenance)

| what | source | licence | how we use it |
|---|---|---|---|
| body | MPFB 2 (Blender extension, build 20260722) generated human | CC0 (MPFB generated humans) | `build_mapmaker.py` builds it; committed as `lab/public/chars/mapmaker(.min).glb` |
| walk clip `Walk_Loop` | Quaternius, Universal Animation Library, Standard 1.0 (files dated 2025-03), downloaded 2026-10-10 from https://store.godotengine.org/asset/quaternius/universal-animation-library/download/44/ | CC0 1.0 (License.txt inside the zip, kept as `sources/quaternius-ual-LICENSE.txt`; pack page https://quaternius.com/packs/universalanimationlibrary.html says CC0) | retargeted onto our rig (`retarget.py`, Rigify `DEF-*` -> our Mixamo names), only the baked result ships: `lab/public/chars/mapmaker-walk(.min).glb` |
| (local test only) Xbot walk | three.js r186 examples (Mixamo-derived) | Mixamo terms: never redistributed | `mapmaker-walk.local*.glb`, git-ignored |

source file sha256: `1b7bf67866360665426bb99e4c71bd619f19b408453c24e30f0c3071601eee5c` (`sources/quaternius-ual-standard.glb`, git-ignored, re-download from the link above).

licence watch: quaternius.com published its own "Quaternius Asset License (QAL) v1.0" on 2026-08-28 (free, commercial, no credit, but no redistribution of the assets as a template or asset pack). it is not retroactive and the Universal Animation Library pages still state CC0 (checked 2026-10-10). we ship only the retargeted bake on our own character, never the library file.

newer build exists: the itch.io release is v3.0 (2026-06-16: root motion versions, 8-direction clips start on the left foot, new rig names). its free download needs the itch "no thanks" popup, which the headless script could not drive; the Godot store Standard 1.0 was used. switch when a v3 download is in hand (WALK_MAP may need new names).

rebuild:
```
cd art/character
WALK_MAP=rigify WALK_ACTION=Walk_Loop blender -b --factory-startup --python build_mapmaker.py -- ../../lab/public/chars/mapmaker-walk.glb sources/quaternius-ual-standard.glb
cd ../../lab; npx gltf-transform optimize public/chars/mapmaker-walk.glb public/chars/mapmaker-walk.min.glb --compress meshopt --texture-compress false --simplify false
```
