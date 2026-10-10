import * as THREE from 'three'
import '../look/panel.css'
import * as hatchScene from './hatch.js'
import { createPanel, panelParams, panelRanges } from '../look/panel.js'
import { createStory } from '../story/story.js'
import { createAgeGate } from '../access/agegate.js'
import { createInkTrail } from '../look/inktrail.js'
import { createAudio } from '../audio/audio.js'
import { createStorySound } from '../audio/storysound.js'
import { createMapSheet } from '../look/mapsheet.js'
import { createHold } from '../interaction/hold.js'
import { createTitleSheet } from '../look/titlesheet.js'
import { flags } from '../flags.js'
import script from './story-script.json'   // captions = voice-over lines (tools/sound/build_vo.py reads the same file)

// slice 2 proof: three beats on one scroll, our own copy and character.
//   fog   (2.5 screens) regime a: paper + tan, calm establishing walk, camera eases in with progress
//   night (1.25)        the night plate: ink sky swallows the fog as the beat plays
//   red   (2)           regime c: close-up on a red ground (#AB1D18 slot)
export const params = Object.assign(hatchScene.params, panelParams, { model: 'mapmaker-walk', badge: true, badgeLabel: 'scroll' })   // CC0 walk (Quaternius library), baked by art/character
export const ranges = { ...hatchScene.ranges, ...panelRanges }

const beats = [
  // title plate (slice 2 titles): ink sky, a fog bank rising from the bottom, the title in the display face
  // (Gloock, OFL; closest free match to the reference by measurement, see logs/LOG.md 2026-10-11)
  { id: 'title', screens: 1.25, caption: [], title: script.title,
    look: (p, k) => ({ ...p, horizon: 0.98 - 0.06 * k, fogPeak: 0, fogAmp: 0.3, billow: 1, sky: '#262626', figure: false,
      ground: { type: 'brush', amount: 1, seed: 3 } }),               // charcoal sky with dry-brush drags (reference title)
    cam: (k) => [0, 1.0, 3.9, 0.9],
    sound: { 'drone-low': 0.3, wind: 0.5, 'fog-air': 0.2 } },
  { id: 'fog', screens: 2.5, caption: script.beats.fog,
    look: (p, k) => ({ ...p, horizon: 0.78, fogPeak: 0.5, sky: p.ink }),
    // sound (audio/storysound.js): loop gains, scaled by the beat's share of the screen; steps = footsteps
    // bed mix per beat as played: -24 +- 3 LUFS, about 6 dB under the voice (sound bible 3; measured by test-sound)
    sound: { 'drone-low': 0.36, 'fog-air': 0.45, wind: 0.4, steps: 1 },
    cam: (k) => [0, 1.0, 3.9 - 0.5 * k, 0.9],
    // inset close-ups (comic insets): appear at progress `at`, own camera [x, y, z, lookY, lookX], tan ground
    insets: [
      { cls: 'inset a', at: 0.15, cam: [0.16, 1.56, 0.85, 1.55, 0.02] },
      { cls: 'inset b', at: 0.45, cam: [0.55, 1.02, 0.75, 0.93, 0.28] },
    ] },
  { id: 'night', screens: 1.25, caption: script.beats.night,
    // the night plate: gouge cuts close in from below until the panel is solid ink (reference 10400-10850);
    // the figure fades out as they rise, the beat ends as an environment plate
    look: (p, k) => ({ ...p, env: false, sky: p.paper,
      ground: { type: 'gouge', amount: 1, tone: -0.55 + 2.1 * k, seed: 5 } }),
    sound: { 'drone-low': 0.45, night: (k) => 0.2 + 0.3 * k, wind: (k) => 0.3 * (1 - k), steps: (k) => 1 - k },
    cam: (k) => [0, 1.0, 3.4, 0.9] },
  { id: 'red', screens: 2, caption: script.beats.red,
    look: (p) => ({ ...p, env: false, sky: '#ab1d18', mid: '#b09c76', trail: true, ground: { type: 'grain', amount: 1, seed: 7 } }),
    sound: { motif: 1, 'drone-low': 0.5, draw: 1 }, arrive: 'tear',
    cam: (k) => [0.15, 1.45, 1.6 - 0.2 * k, 1.38] },
  // the hold beat (slice 2 #5): a 4-screen beat (MOTION.md: hold interactions get the most room). holding draws
  // the map's roads (3 s fill, 1 s drain, from the reference); the second caption appears when the map is done
  { id: 'map', screens: 4, caption: script.beats.map, after: script.after?.map ?? [], hold: true,
    look: (p) => ({ ...p, env: false, sky: p.paper, figure: false }),
    cam: (k) => [0, 1.0, 3.9, 0.9],
    sound: { 'drone-low': 0.3, motif: 0.35 } }
]

export async function create(ctx) {
  const world = await hatchScene.create(ctx)
  const panel = createPanel(ctx.renderer)
  const story = createStory(beats)

  const root = Object.assign(document.createElement('div'), { className: 'comic' })
  // the visible title is the page's h1 (its letters are painted by GL, see look/titlesheet.js)
  const [small, ...big] = script.title.split(' ')
  root.innerHTML = beats.map((b) => `
    <section class="beat" data-beat="${b.id}" aria-label="${b.id}">
      ${b.title ? `<h1 class="title"><span class="t-small">${small}</span> <span class="t-big">${big.join(' ')}</span></h1>` : ''}
      <div class="panel" aria-hidden="true"></div>
      ${(b.insets ?? []).map((n) => `<div class="${n.cls}" aria-hidden="true"></div>`).join('')}
      ${b.caption.map((c, i) => `<p class="caption ${i ? 'br' : 'tl'}${(b.after ?? []).includes(i + 1) ? ' after' : ''}">${c}</p>`).join('')}
    </section>`).join('') + `
    <nav class="pill"><span>story</span><span>maps</span></nav>
    <div class="badge" aria-hidden="true"><span></span></div>`
  document.body.append(root)
  const $ = (s) => root.querySelector(s)
  for (const b of beats) b.el = root.querySelector(`[data-beat="${b.id}"]`)
  // age gate (?gate=yesno|dob): the story is inert and the page can't scroll until it is passed
  const gate = flags.gate ? createAgeGate({ mode: flags.gate, legalAge: 18 }) : null
  if (gate) {
    for (const b of beats) b.el.inert = true
    document.documentElement.style.overflowY = 'hidden'
    gate.passed.then(() => {
      for (const b of beats) b.el.inert = false; document.documentElement.style.overflowY = 'auto'
      // the focused Yes/Enter button just disappeared: give focus to the story's heading, not <body>
      const h1 = root.querySelector('h1'); if (h1) { h1.tabIndex = -1; h1.focus({ preventScroll: true }) }
    })
  }
  const trail = createInkTrail(ctx.renderer)
  const mapBeat = beats.find((b) => b.hold)
  const mapSheet = createMapSheet({ seed: 7 })
  const titleSheet = createTitleSheet()
  const hold = createHold({ area: () => mapBeat.el.querySelector('.panel'), label: 'Hold to draw the map', done: 'The map is finished',
    onComplete: () => {
      mapBeat.el.querySelectorAll('.caption.after').forEach((c) => c.classList.add('shown'))
      audio.play('stamp'); audio.queueVo(`${mapBeat.id}-2`)
    } })
  // sound: the toggle goes first in tab order; nothing plays before a gesture (the gate's yes, or any click)
  const audio = createAudio()
  const sound = createStorySound(audio, { world, gate })
  window.__audio = audio; window.__world = world
  let lastNow = performance.now()
  const nightPlate = new THREE.Scene()                          // nothing to draw: the gate plate is all ink
  // reduced motion: the ink stops boiling (story.js already drops the scroll smoothing)
  const still = matchMedia('(prefers-reduced-motion: reduce)')
  const badge = { x: innerWidth * 0.68, y: innerHeight * 0.62, r: 34, visible: true }
  addEventListener('pointermove', (e) => { badge.x = e.clientX; badge.y = e.clientY })
  await document.fonts.ready

  const cam = ctx.camera, v = new THREE.Vector3(), w = new THREE.Vector3()
  const toCss = (vec) => [(vec.x * 0.5 + 0.5) * innerWidth, (-vec.y * 0.5 + 0.5) * innerHeight]
  window.__story = story
  // keep hatch lines about the same size on screen at any zoom (close-ups were getting fat lines):
  // scale line density by the reference distance over this camera's distance to what it looks at
  const baseTile = params.lineTile
  const constantSpacing = (c, lookY) => {
    params.lineTile = baseTile * (3.9 / Math.max(0.3, Math.hypot(c.position.x, c.position.y - lookY, c.position.z)))
    world.update(lastT)
  }
  let lastT = 0

  return {
    scene: world.scene,
    update: world.update,
    render(camera, t) {
      lastT = t
      params.boilFps = still.matches ? 0 : 8
      const s = story.update()
      const now = performance.now(), dt = Math.min(0.1, (now - lastNow) / 1000); lastNow = now
      sound.update(s, dt)
      const holdP = hold.update(dt, !gate?.open && mapBeat.active && mapBeat.offset === 0)
      if (mapBeat.visible) audio.loop('pen-scratch', hold.holding ? 0.8 : 0, { tc: 0.05 })   // red beat's drawing owns it otherwise
      const trailTex = trail.update(!gate?.open)
      panel.clear(params)
      if (gate?.open) {
        panel.renderPanel('gate', nightPlate, cam, { ...params, env: false, sky: params.ink, panelStroke: 0 }, t, { panel: gate.el }, 0)
        panel.renderOverlay(params, t, { boxes: gate.boxes(), badge: { ...badge, visible: false } }, 0)
        panel.renderGrain(params, t, 0)
        return
      }
      for (const b of s.beats) {
        b.el.style.transform = `translateY(${b.offset}px)`        // the whole beat (panel + captions) slides
        b.el.style.visibility = b.visible ? 'visible' : 'hidden'
      }
      // a beat's HTML ends where the next beat's panel begins (the next panel slides over it)
      s.beats.forEach((b, i) => {
        const next = s.beats[i + 1]
        const cut = next?.visible ? next.el.querySelector('.panel').getBoundingClientRect().top - 12 : innerHeight
        b.el.style.clipPath = cut < innerHeight ? `inset(0 0 ${Math.max(0, innerHeight - cut)}px 0)` : ''
      })
      for (const b of s.beats) {
        if (!b.visible) continue
        const [x, y, z, ty] = b.cam(b.progress)
        cam.position.set(x, y, z); cam.lookAt(x * 0.3, ty, 0)
        cam.updateMatrixWorld()
        const p = b.look(params, b.progress)
        if (p.trail) p.trail = trailTex
        if (b.hold) p.map = mapSheet.update(b.el.querySelector('.panel').getBoundingClientRect(), holdP, still.matches ? 0 : b.progress)
        if (b.title) {
          const h1 = b.el.querySelector('.title')
          h1.style.transform = still.matches ? '' : `translateY(${(-b.progress * 40).toFixed(1)}px)`   // slow drift up with the scroll
          p.title = titleSheet.update([...h1.children])
        }
        constantSpacing(cam, 0.9)
        const [fx, fy] = toCss(v.set(0, 0.02, 0).project(cam)), [sx] = toCss(w.set(0.45, 0.02, 0).project(cam))
        const shadow = p.env === false || p.figure === false ? null : { x: fx + (sx - fx) * 0.35, y: fy, w: Math.abs(sx - fx) }   // no figure, no cast shadow
        panel.renderPanel(b.id, world.scene, cam, p, t, { panel: b.el.querySelector('.panel'), boxes: [...b.el.querySelectorAll('.caption:not(.after), .caption.shown')], shadow }, s.y)
        ;(b.insets ?? []).forEach((n, i) => {
          const el = b.el.querySelectorAll('.inset')[i]
          const k = Math.min(1, Math.max(0, (b.progress - n.at) / 0.12))     // rises over 12% of the beat
          el.style.visibility = k > 0 ? 'visible' : 'hidden'
          el.style.transform = `translateY(${(1 - k * k * (3 - 2 * k)) * 90}px)`
          if (k <= 0) return
          const [ix, iy, iz, ily, ilx] = n.cam
          cam.position.set(ix, iy, iz); cam.lookAt(ilx, ily, 0); cam.updateMatrixWorld()
          constantSpacing(cam, ily)
          panel.renderPanel(`${b.id}-inset${i}`, world.scene, cam, { ...p, env: false, sky: p.mid }, t, { panel: el, fit: true }, s.y)
        })
        params.lineTile = baseTile
      }
      badge.visible = params.badge
      $('.badge').style.transform = `translate(${badge.x}px, ${badge.y}px)`
      const onHold = mapBeat.active && mapBeat.offset === 0 && !hold.complete
      badge.fill = onHold ? holdP : 0
      $('.badge span').textContent = params.badge ? (onHold ? 'hold' : params.badgeLabel) : ''
      $('.badge span').style.color = badge.fill > 0.5 ? params.paper : params.ink        // ink rising behind the label
      panel.renderOverlay(params, t, { boxes: [$('.pill'), audio.button, ...(hold.button.hidden ? [] : [hold.button])], badge }, s.y)   // the sound toggle gets the same rough ink box
      panel.renderGrain(params, t, s.y)
    },
  }
}
