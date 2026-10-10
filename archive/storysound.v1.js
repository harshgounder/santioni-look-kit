// wires the sound graph (audio/audio.js) to the scroll story: what each beat sounds like and which events
// make a sound. the mix per beat is data on the beat (`sound: { loopName: gain | (progress) => gain }`).
//   - bed gains follow how much of the screen each beat holds (its panel slides in and out)
//   - a beat arriving: a whoosh (or the beat's own `arrive` sound, e.g. the paper tear at the red cut),
//     then one pen tick per caption, staggered
//   - footsteps: from the walk itself (a foot bone reaching its lowest point), panned a little per foot
//   - drawing: the pen-scratch loop follows pointer speed, panned with the cursor x
//   - voice-over: an arriving beat queues its captions' clips (vo-<beat>-<n>); audio.js plays them when the
//     reader rests; leaving the beat drops them. karaoke: each caption word is a span whose --k goes 0..1
//     from 0.4 s before the word to 0.4 s after it (word times: audio/vo-timestamps.json)
import * as THREE from 'three'

const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t) }

export function createStorySound(audio, { world, gate, base = `${import.meta.env.BASE_URL}audio/` }) {
  // caption words -> spans (screen readers still read the sentence as one text)
  let stamps = {}
  fetch(`${base}vo-timestamps.json`).then((r) => (r.ok ? r.json() : {})).then((j) => { stamps = j }).catch(() => {})
  const spans = {}
  document.querySelectorAll('.beat').forEach((beat) => beat.querySelectorAll('.caption').forEach((p, i) => {
    const id = `${beat.dataset.beat}-${i + 1}`
    p.innerHTML = p.textContent.split(' ').map((w) => `<span class="w">${w}</span>`).join(' ')
    spans[id] = [...p.querySelectorAll('.w')]
  }))
  let lit = null
  const arrived = new Set()
  const feet = []
  world.model?.traverse((o) => { if (o.isBone && /(Left|Right)Foot$/.test(o.name)) feet.push({ bone: o, left: /Left/.test(o.name), ground: Infinity, armed: false }) })
  const p = new THREE.Vector3()
  const ptr = { x: innerWidth / 2, y: 0, speed: 0, lx: null, ly: null }
  addEventListener('pointermove', (e) => { ptr.x = e.clientX; ptr.y = e.clientY })

  // first gesture anywhere starts sound unless the viewer turned it off before (the gate handles its own)
  // only a press or an activation key counts (Tab to reach the sound button must not start sound)
  const start = (e) => {
    if (e.type === 'keydown' && e.key !== 'Enter' && e.key !== ' ') return
    if (gate?.open || audio.muted || e.target.closest?.('.sound-toggle')) return
    audio.unlock(); removeEventListener('pointerdown', start, true); removeEventListener('keydown', start, true)
  }
  addEventListener('pointerdown', start, true); addEventListener('keydown', start, true)
  // the gate's yes / enter is the gesture: unlock inside that click (a denied visitor hears nothing:
  // every gain stays 0 while the gate is open)
  gate?.el.addEventListener('click', (e) => { if (e.target.closest('[data-answer="yes"]') && !audio.muted) audio.unlock() }, true)
  gate?.el.addEventListener('submit', () => { if (!audio.muted) audio.unlock() }, true)

  function update(s, dt) {
    const vh = innerHeight
    const mix = {}
    if (!gate?.open) for (const b of s.beats) {
      const share = Math.max(0, 1 - Math.abs(b.offset) / vh)          // 1 when pinned, 0 off screen
      for (const [name, g] of Object.entries(b.sound ?? {})) mix[name] = Math.min(1, (mix[name] ?? 0) + share * (typeof g === 'function' ? g(b.progress) : g))
      // events: a beat counts as arrived once, when it is active AND sound is ready (a beat already on screen
      // when sound starts arrives at that moment, so the first beat still gets its whoosh, ticks and voice)
      if (b.active && !arrived.has(b.id) && audio.ready && audio.state === 'running') {
        arrived.add(b.id)
        audio.play(b.arrive ?? 'whoosh', { gain: 0.9 })
        b.el.querySelectorAll('.caption').forEach((c, i) => {             // captions marked .after wait for their cue
          if (c.matches('.after:not(.shown)')) return
          audio.play('tick', { when: 0.35 + i * 0.3, pan: i ? 0.35 : -0.35 }); audio.queueVo(`${b.id}-${i + 1}`)
        })
      }
      if (!b.visible && arrived.has(b.id)) { arrived.delete(b.id); b.el.querySelectorAll('.caption').forEach((_, i) => audio.dropVo(`${b.id}-${i + 1}`)) }
    }
    // voice-over + karaoke
    const vo = audio.update(s.y, dt)
    if (lit && lit !== vo?.id) { spans[lit]?.forEach((w) => w.style.removeProperty('--k')); lit = null }
    if (vo && stamps[vo.id] && spans[vo.id]) {
      lit = vo.id
      const words = stamps[vo.id].words.filter((w) => w.type === 'word')
      spans[vo.id].forEach((el, i) => {
        const w = words[i]; if (!w) return
        el.style.setProperty('--k', (smooth(w.start - 0.4, w.start, vo.t) * (1 - smooth(w.end, w.end + 0.4, vo.t))).toFixed(3))
      })
    }
    for (const name of ['drone-low', 'fog-air', 'night', 'motif', 'wind']) audio.loop(name, mix[name] ?? 0)

    // footsteps with hysteresis: a foot must lift 6 cm above its ground level before its next plant counts
    // (a plain "lowest point" test fired 26 times in 3 s: the height jitters around each plant)
    const walkShare = gate?.open ? 0 : (mix.steps ?? 0)
    if (world.walking && walkShare > 0.05) for (const f of feet) {
      const y = f.bone.getWorldPosition(p).y
      f.ground = Math.min(y, f.ground + dt * 0.02)                       // slowly forgets, follows the floor
      if (y > f.ground + 0.06) f.armed = true
      else if (f.armed && y < f.ground + 0.02) { f.armed = false; audio.play('step', { gain: 0.8 * walkShare, pan: f.left ? -0.15 : 0.15 }) }
    }

    // drawing: speed in px/s from pointer motion, eased
    if (ptr.lx !== null && dt > 0) ptr.speed += (Math.hypot(ptr.x - ptr.lx, ptr.y - ptr.ly) / dt - ptr.speed) * Math.min(1, dt * 12)
    ptr.lx = ptr.x; ptr.ly = ptr.y
    const draw = gate?.open ? 0 : (mix.draw ?? 0)
    audio.loop('pen-scratch', draw * Math.min(1, ptr.speed / 1400), { pan: (ptr.x / innerWidth) * 2 - 1, tc: 0.04 })
  }
  return { update }
}
