import * as THREE from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import { createHatch, hatchParams, hatchRanges } from '../look/hatch.js'

// GLSL material on WebGLRenderer, TSL material on WebGPURenderer (same params, same update API)

// S1b: the hatch look on a walking test character (three.js example models, local only, never shipped)
// model: our own character lives in chars/, three.js test models in models/ (local only).
// animSource: where the walk clip comes from when the model has none (matched by Mixamo bone names)
export const params = { ...hatchParams, model: 'Xbot', animSource: 'Xbot', clip: 'walk', animate: true, pose: 0.4, rest: false }
export const ranges = { ...hatchRanges, model: { options: { Xbot: 'Xbot', Soldier: 'Soldier', mapmaker: 'mapmaker', 'mapmaker (CC0 walk)': 'mapmaker-walk', 'mapmaker (Xbot walk, local)': 'mapmaker-walk.local' } }, pose: { min: 0, max: 2 } }
// our character ships meshopt-compressed (.min.glb, gltf-transform); the three.js test models are plain
const modelUrl = (name) => `${import.meta.env.BASE_URL}${name.startsWith('mapmaker') ? `chars/${name}.min` : `models/${name}`}.glb`

// a clip borrowed from another Mixamo-named rig: keep rotations; keep the hips position but rescale it by the
// ratio of the two rigs' rest hip heights (the source may be in cm under a 0.01 scale, ours is in metres)
function retargetByName(clip, model) {
  const hips = model.getObjectByProperty('isBone', true)
  const track = clip.tracks.find((t) => /Hips\.position$/.test(t.name))
  const ratio = hips && track ? hips.position.y / track.values[1] : 1
  const tracks = clip.tracks.filter((t) => t.name.endsWith('.quaternion') || t === track).map((t) => {
    if (t !== track) return t
    const scaled = t.clone(); for (let i = 0; i < scaled.values.length; i++) scaled.values[i] *= ratio
    return scaled
  })
  return new THREE.AnimationClip(clip.name, clip.duration, tracks)
}

// line space for the hatch (review #17): each vertex's MEAN skinned position over the walk cycle, as a `hatchPos`
// attribute. fixed per vertex, so the lines stay on the surface while it moves (no swim); skinned, so it is in the
// same world units as what is drawn (the raw `position` is not: the hat's skin keeps a 4.2x scale in its bind
// matrices); and the mean of the cycle, so lines sit on the limbs as in a typical walking pose, not the A-pose rest.
// returns the bake time in ms (about 20k vertices x n poses on the CPU, once at load)
function bakeHatchPos(model, mixer, clip, n = 16) {
  const t0 = performance.now(), meshes = [], v = new THREE.Vector3()
  model.traverse((o) => { if (o.isSkinnedMesh) meshes.push(o) })
  const acc = meshes.map((o) => new Float32Array(o.geometry.attributes.position.count * 3))
  for (let k = 0; k < n; k++) {
    mixer.setTime((k / n) * clip.duration); model.updateMatrixWorld(true)
    meshes.forEach((o, j) => {
      const a = acc[j]
      for (let i = 0; i < a.length / 3; i++) { o.getVertexPosition(i, v); a[3 * i] += v.x / n; a[3 * i + 1] += v.y / n; a[3 * i + 2] += v.z / n }
    })
  }
  meshes.forEach((o, j) => o.geometry.setAttribute('hatchPos', new THREE.BufferAttribute(acc[j], 3)))
  return performance.now() - t0
}

export async function create({ renderer, camera }) {
  const scene = new THREE.Scene()
  const hatch = renderer.isWebGPURenderer ? (await import('../look/hatch-tsl.js')).createHatch() : createHatch()
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
  // the test models and the local walk bake are git-ignored: on a fresh clone fall back to our committed
  // character, standing in its bind pose when no walk clip is found
  const tryLoad = (name) => loader.loadAsync(modelUrl(name)).catch(() => (console.warn(`model ${name} missing (local only), skipped`), null))
  let gltf = await tryLoad(params.model)
  if (!gltf) { params.model = 'mapmaker'; gltf = await loader.loadAsync(modelUrl('mapmaker')) }
  const animations = gltf.animations.length ? gltf.animations : (await tryLoad(params.animSource))?.animations ?? []
  if (!animations.length) params.rest = true
  const model = gltf.scene
  // rest pose = the bones' transforms as loaded (glTF rest), taken before anything poses them (bakeHatchPos does).
  // skeleton.pose() is not used: it treats the root bone's world matrix as local and drops the armature node's own
  // transform, which blew our character up
  const restPose = []
  model.traverse((o) => o.isBone && restPose.push([o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]))
  const hulls = []
  const mixer = new THREE.AnimationMixer(model)
  let clip = THREE.AnimationClip.findByName(animations, params.clip) ?? animations[0]
  if (clip && !gltf.animations.length) clip = retargetByName(clip, model)
  if (clip) mixer.clipAction(clip).play()
  const baked = clip ? bakeHatchPos(model, mixer, clip) : 0
  model.traverse((o) => {
    if (!o.isMesh) return
    // skin (body) in paper, everything else (coat, sleeves, hat) in the middle colour; baked AO when present
    o.material = hatch.fillFor({ midKey: /body/i.test(o.name) ? 'skin' : 'mid', ao: '_ao' in o.geometry.attributes, hatchPos: 'hatchPos' in o.geometry.attributes })
    o.frustumCulled = false
    // outline = a second skinned copy drawn back-face only, pushed out in screen space
    const hull = o.isSkinnedMesh ? new THREE.SkinnedMesh(o.geometry, hatch.outline) : new THREE.Mesh(o.geometry, hatch.outline)
    if (o.isSkinnedMesh) hull.bind(o.skeleton, o.bindMatrix)
    hull.frustumCulled = false
    hatch.bindOutline(hull)                     // width from the target this draw goes to (review #6)
    hulls.push([o, hull])
  })
  for (const [o, hull] of hulls) {
    hull.position.copy(o.position); hull.quaternion.copy(o.quaternion); hull.scale.copy(o.scale)
    o.parent.add(hull)
  }
  scene.add(model)

  // foot plants of the clip, found once: each foot's height over two cycles with hysteresis (lift 6 cm to re-arm,
  // plant below 2 cm over its lowest point). footsteps fire when a beat's walk time crosses these phases, so they
  // follow a scroll-scrubbed walk exactly and never read bones posed by another beat (review 2026-10-11)
  const plants = []
  if (clip) {
    const feet = []; model.traverse((o) => { if (o.isBone && /(Left|Right)Foot$/.test(o.name)) feet.push(o) })
    const N = 240, v = new THREE.Vector3()
    const h = feet.map(() => [])
    for (let i = 0; i < N; i++) { mixer.setTime((i / N) * clip.duration); model.updateMatrixWorld(true); feet.forEach((f, j) => h[j].push(f.getWorldPosition(v).y)) }
    feet.forEach((f, j) => {
      const lo = Math.min(...h[j]); let armed = false
      for (let i = 0; i < 2 * N; i++) {
        const y = h[j][i % N]
        if (y > lo + 0.06) armed = true
        else if (armed && y < lo + 0.02) { armed = false; if (i >= N || !plants.some((p) => p.left === /Left/.test(f.name) && Math.abs(p.t - (i % N) / N * clip.duration) < 0.05)) plants.push({ t: ((i % N) / N) * clip.duration, left: /Left/.test(f.name) }) }
      }
    })
    const uniq = []; for (const p of plants.sort((a, b) => a.t - b.t)) if (!uniq.some((q) => q.left === p.left && Math.abs(q.t - p.t) < 0.05)) uniq.push(p)
    plants.length = 0; plants.push(...uniq)
  }

  camera.position.set(0, 1.0, 3.8)
  camera.lookAt(0, 0.9, 0)

  return {
    scene,
    model,
    clips: animations.map((c) => c.name),
    hatchBakeMs: baked,
    get walking() { return !params.rest && !!clip },             // time-driven or scroll-scrubbed (story beats)
    clipDuration: clip?.duration ?? 0,
    plants,
    // scroll-driven walks set the clip time themselves (story beats with `walk`)
    setWalkTime(t) { if (clip) mixer.setTime(t) },
    update(t) {
      scene.background = new THREE.Color(params.paper)
      if (params.rest) for (const [b, p, q, k] of restPose) { b.position.copy(p); b.quaternion.copy(q); b.scale.copy(k) } // rest pose, no animation
      else mixer.setTime(params.animate ? t : params.pose)
      hatch.update(params, t)
    },
  }
}
