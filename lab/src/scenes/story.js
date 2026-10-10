import * as THREE from 'three'
import '../look/panel.css'
import * as hatchScene from './hatch.js'
import { createPanel, panelParams, panelRanges } from '../look/panel.js'
import { createStory } from '../story/story.js'

// slice 2 proof: three beats on one scroll, our own copy and character.
//   fog   (2.5 screens) regime a: paper + tan, calm establishing walk, camera eases in with progress
//   night (1.25)        the night plate: ink sky swallows the fog as the beat plays
//   red   (2)           regime c: close-up on a red ground (#AB1D18 slot)
export const params = Object.assign(hatchScene.params, panelParams, { model: 'mapmaker-walk.local', badge: true, badgeLabel: 'scroll' })
export const ranges = { ...hatchScene.ranges, ...panelRanges }

const beats = [
  { id: 'fog', screens: 2.5, caption: ['A lone mapmaker walks out into the fog.', 'Every line she draws is a road someone will take.'],
    look: (p, k) => ({ ...p, horizon: 0.78, fogPeak: 0.5, sky: p.ink }),
    cam: (k) => [0, 1.0, 3.9 - 0.5 * k, 0.9] },
  { id: 'night', screens: 1.25, caption: ['Then the fog closes.'],
    look: (p, k) => ({ ...p, horizon: 0.78 + 0.5 * k, fogPeak: 0.5 * (1 - k), fogAmp: 0.32 * (1 - k), sky: p.ink }),
    cam: (k) => [0, 1.0, 3.4, 0.9] },
  { id: 'red', screens: 2, caption: ['She keeps walking, because the map is not finished.'],
    look: (p) => ({ ...p, env: false, sky: '#ab1d18', mid: '#b09c76' }),
    cam: (k) => [0.15, 1.45, 1.6 - 0.2 * k, 1.38] },
]

export async function create(ctx) {
  const world = await hatchScene.create(ctx)
  const panel = createPanel(ctx.renderer)
  const story = createStory(beats)

  const root = Object.assign(document.createElement('div'), { className: 'comic' })
  root.innerHTML = beats.map((b) => `
    <section class="beat" data-beat="${b.id}" aria-label="${b.id}">
      <div class="panel" aria-hidden="true"></div>
      ${b.caption.map((c, i) => `<p class="caption ${i ? 'br' : 'tl'}">${c}</p>`).join('')}
    </section>`).join('') + `
    <nav class="pill"><span>story</span><span>maps</span></nav>
    <div class="badge" aria-hidden="true"><span></span></div>`
  document.body.append(root)
  const $ = (s) => root.querySelector(s)
  for (const b of beats) b.el = root.querySelector(`[data-beat="${b.id}"]`)
  const badge = { x: innerWidth * 0.68, y: innerHeight * 0.62, r: 34, visible: true }
  addEventListener('pointermove', (e) => { badge.x = e.clientX; badge.y = e.clientY })
  await document.fonts.ready

  const cam = ctx.camera, v = new THREE.Vector3(), w = new THREE.Vector3()
  const toCss = (vec) => [(vec.x * 0.5 + 0.5) * innerWidth, (-vec.y * 0.5 + 0.5) * innerHeight]
  window.__story = story

  return {
    scene: world.scene,
    update: world.update,
    render(camera, t) {
      const s = story.update()
      panel.clear(params)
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
        const [fx, fy] = toCss(v.set(0, 0.02, 0).project(cam)), [sx] = toCss(w.set(0.45, 0.02, 0).project(cam))
        const shadow = p.env === false ? null : { x: fx + (sx - fx) * 0.35, y: fy, w: Math.abs(sx - fx) }
        world.update(t)                                           // re-apply hatch uniforms for this beat's look
        panel.renderPanel(b.id, world.scene, cam, p, t, { panel: b.el.querySelector('.panel'), boxes: [...b.el.querySelectorAll('.caption')], shadow }, s.y)
      }
      badge.visible = params.badge
      $('.badge').style.transform = `translate(${badge.x}px, ${badge.y}px)`
      $('.badge span').textContent = params.badge ? params.badgeLabel : ''
      panel.renderOverlay(params, t, { boxes: [$('.pill')], badge }, s.y)
      panel.renderGrain(params, t, s.y)
    },
  }
}
