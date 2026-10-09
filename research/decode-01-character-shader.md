# decode 01: how the woodcut look is made (2026-10-09)

source: `original/site/assets/shaders/compiled.vs` (396,011 bytes, readable GLSL with comments, about 190 chunks split by `{@}name{@}`). `BaseShader.glsl` is lines 3342-3440. reference only: we learn the method and write our own code, we don't copy theirs.

## the recipe (VERIFIED from the code)

```
 low-poly 3D mesh ──┬─ uv  -> tTrim (inked ornament pattern, thresholded at 0.55)
                    ├─ uv2.x -> baked ambient occlusion (vAo)
                    └─ position, rotated about axis (1,0,2.5) by 0.5 rad -> planar "line uv"
                                                            │
 tLines (1024² wobbly vertical lines, lines.jpg) <──────────┘  tiled by uLinesTile
        scrolled by steppedTime = floor(time*8): the lines "boil" 8 times a second, like hand-drawn animation

 one directional light, light = dot(N, L)
   terminatormid    = aastep(0.10, light + lines*0.3   - ao)  -> black vs spot color
   terminatorhigh   = aastep(0.90, light + lines*0.075 - ao)  -> spot color vs white
   terminatorbounce = 1 - aastep(-0.91, light + ao*0.2 - lines*0.2) -> rim of spot color in the deepest shadow
   maskedLines: lines fade out where lit, and noise breaks them into dots (stipple) in highlights

 color = black -> brown (176,156,118 = #B09C76) -> white, times lines, times trim. backfaces are pure black.
 aastep = smoothstep over the screen-space derivative width, so every edge is crisp at any zoom.
```

## what this means for us

- the look is about 60 lines of shader plus 3 to 4 textures. it can be learned and rebuilt.
- the hatching is **not** painted on the character. it comes from lighting + one line texture, so it works on any mesh.
- the hand-drawn parts are small: the face/detail atlas (`tex_atlas.png`, a face inked in black on white) and trim patterns.
- the "alive" feeling comes from the 8 fps stepped time (lines and border boil), not from smooth motion.
- the BorderShader uses the same tricks: a parabola vignette minus 8 fps stepped noise, then aastep at 0.4 gives the rough ink edge.

## other systems seen in the chunk list (names only, not read yet)

fluid sim (advection, divergence, pressure, vorticity, splat: the classic GPU stable-fluids set) for the hand ink trail; msdf.glsl + Text3D for type; skinning.glsl for animated characters; PillarFractureShader; Lottie in GL; a GPU particle system (Antimatter / Proton); InteractiveWaterHeightmap.
