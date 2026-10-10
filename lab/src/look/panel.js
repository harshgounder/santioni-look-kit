import * as THREE from 'three'

// comic panel compositor (GLSL, our own). the 3D scene renders into a target; one full-screen pass then draws:
//   panel:  the scene shows inside a rectangle; outside is paper
//   ink:    rough strokes around the panel, caption boxes and the cursor badge; the stroke weight wobbles along
//           its length and the line drifts in and out, re-drawn boilFps times a second (art bible rules 6 + 8)
//   paper:  blue-noise grain multiplied over everything, scrolled with the page (art bible rule 1)
// boxes come from DOM elements (getBoundingClientRect), so HTML owns layout + text and GL owns the ink.

const MAX_BOXES = 6

const fragment = /* glsl */ `
uniform sampler2D tScene, tBlue;
uniform vec2 uRes;
uniform float uDpr, uTime, uBoilFps, uScrollY, uGrain;
uniform vec3 uInk, uPaper;
uniform vec4 uPanel;                 // x, y, w, h in device px, y from the top
uniform vec2 uPanelStroke;           // weight px, drift px
uniform vec4 uBoxes[${MAX_BOXES}];
uniform int uBoxCount;
uniform vec2 uBoxStroke;
uniform vec4 uBadge;                 // x, y (device px from top), radius, visible 0/1
uniform float uEnv, uHorizon, uFogAmp, uFogScale, uFogPeak; // environment: on, horizon (0 top .. 1 bottom of panel), fog edge
uniform vec3 uShadow;                // cast shadow centre x, y (device px from top), half width px
varying vec2 vUv;

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
float fbm(vec2 p) { return 0.5 * noise(p) + 0.25 * noise(p * 2.03 + 7.0) + 0.125 * noise(p * 4.01 + 13.0); }
float aastep(float t, float v) { float w = length(vec2(dFdx(v), dFdy(v))) * 0.70710678; return smoothstep(t - w, t + w, v); }
float sdBox(vec2 p, vec2 b) { vec2 d = abs(p) - b; return length(max(d, 0.0)) + min(max(d.x, d.y), 0.0); }

// ink coverage of a rough stroke along a shape edge. d = signed distance (px), along = position on the edge (px)
float stroke(float d, float along, vec2 s, float state, float seed) {
  float drift = (noise(vec2(along * 0.02 + seed, state * 7.1)) - 0.5) * s.y * uDpr;
  float weight = s.x * uDpr * (0.55 + 0.9 * noise(vec2(along * 0.006 + seed * 3.0, state * 3.3)));
  return 1.0 - aastep(weight * 0.5, abs(d - drift));
}
vec4 rect(vec4 r) { return vec4(r.x + r.z * 0.5, uRes.y - (r.y + r.w * 0.5), r.z * 0.5, r.w * 0.5); } // centre (GL), half size

void main() {
  vec2 p = gl_FragCoord.xy;
  float state = floor(uTime * uBoilFps);
  vec3 col = uPaper;

  vec4 pr = rect(uPanel);
  float dp = sdBox(p - pr.xy, pr.zw);
  if (dp < 0.0) {
    vec4 fig = texture2D(tScene, vUv);
    vec3 env = uPaper;
    if (uEnv > 0.5) {
      // our own "figure in the mist" plate: ink sky, a lumpy white fog bank rising from the horizon,
      // dashed ground strokes, a hatched cast shadow. everything boils with the panel border.
      float top = pr.y + pr.w, h = 2.0 * pr.w;               // panel top (GL y) and height
      float yRel = (top - p.y) / h;                          // 0 at panel top .. 1 at bottom
      float x = (p.x - (pr.x - pr.z)) / uDpr;                // CSS px from the panel's left edge
      // the fog rises in a mass behind the figure so the figure always reads against white (silhouette rule)
      float fx = (uShadow.x - (pr.x - pr.z)) / uDpr, fw = 2.6 * uShadow.z / uDpr;
      float peak = uFogPeak * exp(-pow((x - fx) / max(fw, 1.0), 2.0));
      float edge = uHorizon - uFogAmp * (0.35 + fbm(vec2(x / uFogScale, state * 0.37))) - peak;
      float sky = 1.0 - aastep(edge, yRel);                  // 1 above the fog edge
      env = mix(uPaper, uInk, sky);
      float gy = (yRel - uHorizon) * h / uDpr;               // CSS px below the horizon
      if (gy > 0.0) {
        float rows = floor(gy / 26.0);
        float lineD = abs(mod(gy, 26.0) - 13.0);             // a stroke every 26 px
        float dash = step(0.45, noise(vec2(x * 0.03 + rows * 5.1, rows + state * 0.21)));
        float w = 1.0 + 0.8 * noise(vec2(x * 0.05, rows + state));
        env = mix(env, uInk, (1.0 - aastep(w, lineD)) * dash * step(1.0, rows));
      }
      vec2 sp = vec2(uShadow.x, uRes.y - uShadow.y);
      vec2 q = (p - sp) / vec2(uShadow.z, uShadow.z * 0.16);
      float inEll = 1.0 - aastep(1.0, length(q) + (noise(vec2(atan(q.y, q.x) * 3.0, state)) - 0.5) * 0.15);
      float stripe = abs(mod(p.y / uDpr, 4.0) - 2.0);        // 2 px lines every 4 px (D5 floor shadow)
      float taper = 1.0 - abs(q.x);
      env = mix(env, uInk, inEll * (1.0 - aastep(0.4 + 1.2 * taper, stripe)));
    }
    col = mix(env, fig.rgb, fig.a);
  }
  float ink = stroke(dp, p.x + p.y, uPanelStroke, state, 0.0);

  for (int i = 0; i < ${MAX_BOXES}; i++) {
    if (i >= uBoxCount) break;
    vec4 br = rect(uBoxes[i]);
    float db = sdBox(p - br.xy, br.zw);
    if (db < 0.0) { col = uPaper; ink = 0.0; }
    ink = max(ink, stroke(db, p.x + p.y, uBoxStroke, state, float(i + 1) * 11.0));
  }
  if (uBadge.w > 0.5) {
    vec2 c = vec2(uBadge.x, uRes.y - uBadge.y);
    float dc = length(p - c) - uBadge.z;
    if (dc < 0.0) { col = uPaper; ink = 0.0; }
    ink = max(ink, stroke(dc, atan(p.y - c.y, p.x - c.x) * uBadge.z, uBoxStroke, state, 77.0));
  }
  col = mix(col, uInk, ink);
  gl_FragColor = vec4(col, 1.0);
  #include <colorspace_fragment>

  // paper grain, applied in screen (sRGB) values so the art-bible numbers hold: white * (1 - grain * 0.5) on
  // average, 0.09 -> #F3F3F3. one noise texel per device pixel, moving with the page.
  float g = texture2D(tBlue, (p + vec2(0.0, uScrollY * uDpr)) / 128.0).r;
  gl_FragColor.rgb *= 1.0 - uGrain * g;
}
`

export const panelParams = {
  panelStroke: 4.5, panelDrift: 2.5, boxStroke: 3.5, boxDrift: 1.5, grain: 0.09, ink: '#151515', paper: '#ffffff',
  env: true, horizon: 0.78, fogAmp: 0.32, fogScale: 140, fogPeak: 0.5,
}
export const panelRanges = {
  panelStroke: { min: 0, max: 12 }, horizon: { min: 0.3, max: 1 }, fogAmp: { min: 0, max: 0.8 }, fogScale: { min: 20, max: 600 }, fogPeak: { min: 0, max: 1 }, panelDrift: { min: 0, max: 8 }, boxStroke: { min: 0, max: 10 }, boxDrift: { min: 0, max: 6 }, grain: { min: 0, max: 0.3 },
}

export function createPanel(renderer) {
  const size = renderer.getDrawingBufferSize(new THREE.Vector2())
  const target = new THREE.WebGLRenderTarget(size.x, size.y, { samples: 4, type: THREE.HalfFloatType }) // alpha = figure mask
  const blue = new THREE.TextureLoader().load(`${import.meta.env.BASE_URL}tex/bluenoise128.png`)
  blue.wrapS = blue.wrapT = THREE.RepeatWrapping
  blue.minFilter = blue.magFilter = THREE.NearestFilter
  blue.colorSpace = THREE.NoColorSpace
  const material = new THREE.ShaderMaterial({
    vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
    fragmentShader: fragment,
    uniforms: {
      tScene: { value: target.texture }, tBlue: { value: blue }, uRes: { value: size }, uDpr: { value: 1 },
      uTime: { value: 0 }, uBoilFps: { value: 8 }, uScrollY: { value: 0 }, uGrain: { value: 0.09 },
      uInk: { value: new THREE.Color() }, uPaper: { value: new THREE.Color() },
      uPanel: { value: new THREE.Vector4() }, uPanelStroke: { value: new THREE.Vector2() },
      uBoxes: { value: Array.from({ length: MAX_BOXES }, () => new THREE.Vector4()) }, uBoxCount: { value: 0 },
      uBoxStroke: { value: new THREE.Vector2() }, uBadge: { value: new THREE.Vector4() },
      uEnv: { value: 0 }, uHorizon: { value: 0.62 }, uFogAmp: { value: 0.35 }, uFogScale: { value: 140 }, uFogPeak: { value: 0.45 }, uShadow: { value: new THREE.Vector3() },
    },
    depthTest: false, depthWrite: false,
  })
  // one triangle that covers the screen
  const geometry = new THREE.BufferGeometry()
  geometry.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3))
  geometry.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, 2, 0, 0, 2], 2))
  const quad = new THREE.Mesh(geometry, material)
  quad.frustumCulled = false
  const post = new THREE.Scene(); post.add(quad)
  const postCam = new THREE.Camera()

  const toPx = (el, dpr, v) => { const r = el.getBoundingClientRect(); return v.set(r.left * dpr, r.top * dpr, r.width * dpr, r.height * dpr) }

  // layout = { panel: Element, boxes: Element[], badge: { x, y, r, visible }, shadow: { x, y, w } in CSS px }
  function render(scene, camera, p, t, layout, scrollY = 0) {
    renderer.getDrawingBufferSize(size)
    if (target.width !== size.x || target.height !== size.y) target.setSize(size.x, size.y)
    const dpr = renderer.getPixelRatio(), u = material.uniforms
    u.uDpr.value = dpr; u.uTime.value = t; u.uBoilFps.value = p.boilFps ?? 8; u.uScrollY.value = scrollY; u.uGrain.value = p.grain
    u.uInk.value.set(p.ink); u.uPaper.value.set(p.paper)
    toPx(layout.panel, dpr, u.uPanel.value)
    u.uPanelStroke.value.set(p.panelStroke, p.panelDrift); u.uBoxStroke.value.set(p.boxStroke, p.boxDrift)
    layout.boxes.slice(0, MAX_BOXES).forEach((el, i) => toPx(el, dpr, u.uBoxes.value[i]))
    u.uBoxCount.value = Math.min(layout.boxes.length, MAX_BOXES)
    const b = layout.badge
    u.uBadge.value.set(b.x * dpr, b.y * dpr, b.r * dpr, b.visible ? 1 : 0)
    u.uEnv.value = p.env ? 1 : 0; u.uHorizon.value = p.horizon; u.uFogAmp.value = p.fogAmp; u.uFogScale.value = p.fogScale; u.uFogPeak.value = p.fogPeak
    const sh = layout.shadow ?? { x: 0, y: 0, w: 0 }
    u.uShadow.value.set(sh.x * dpr, sh.y * dpr, sh.w * dpr)
    // the figure renders over a transparent clear so its alpha masks the environment
    const bg = scene.background; if (p.env) scene.background = null
    renderer.setClearColor(0x000000, 0)

    renderer.setRenderTarget(target); renderer.render(scene, camera)
    scene.background = bg
    renderer.setRenderTarget(null); renderer.render(post, postCam)
  }
  return { render }
}
