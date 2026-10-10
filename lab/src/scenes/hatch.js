import * as THREE from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import { createHatch, hatchParams, hatchRanges } from '../look/hatch.js'

// GLSL material on WebGLRenderer, TSL material on WebGPURenderer (same params, same update API)

// S1b: the hatch look on a walking test character (three.js example models, local only, never shipped)
// model: our own character lives in chars/, three.js test models in models/ (local only).
// animSource: where the walk clip comes from when the model has none (matched by Mixamo bone names)
export const params = { ...hatchParams, model: 'Xbot', animSource: 'Xbot', clip: 'walk', animate: true, pose: 0.4, rest: false }
export const ranges = { ...hatchRanges, model: { options: { Xbot: 'Xbot', Soldier: 'Soldier', mapmaker: 'mapmaker', 'mapmaker (baked walk, local)': 'mapmaker-walk.local' } }, pose: { min: 0, max: 2 } }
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

export async function create({ renderer, camera }) {
  const scene = new THREE.Scene()
  const hatch = renderer.isWebGPURenderer ? (await import('../look/hatch-tsl.js')).createHatch() : createHatch()
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
  const gltf = await loader.loadAsync(modelUrl(params.model))
  const animations = gltf.animations.length ? gltf.animations : (await loader.loadAsync(modelUrl(params.animSource))).animations
  const model = gltf.scene
  const hulls = []
  model.traverse((o) => {
    if (!o.isMesh) return
    // skin (body) in paper, everything else (coat, sleeves, hat) in the middle colour; baked AO when present
    o.material = hatch.fillFor({ midKey: /body/i.test(o.name) ? 'skin' : 'mid', ao: '_ao' in o.geometry.attributes })
    o.frustumCulled = false
    // outline = a second skinned copy drawn back-face only, pushed out in screen space
    const hull = o.isSkinnedMesh ? new THREE.SkinnedMesh(o.geometry, hatch.outline) : new THREE.Mesh(o.geometry, hatch.outline)
    if (o.isSkinnedMesh) hull.bind(o.skeleton, o.bindMatrix)
    hull.frustumCulled = false
    hulls.push([o, hull])
  })
  for (const [o, hull] of hulls) {
    hull.position.copy(o.position); hull.quaternion.copy(o.quaternion); hull.scale.copy(o.scale)
    o.parent.add(hull)
  }
  scene.add(model)
  const skinTarget = hulls[0]?.[0] ?? model // a skinned mesh: its world scale converts outline px to local units

  const mixer = new THREE.AnimationMixer(model)
  let clip = THREE.AnimationClip.findByName(animations, params.clip) ?? animations[0]
  if (!gltf.animations.length) clip = retargetByName(clip, model)
  mixer.clipAction(clip).play()

  camera.position.set(0, 1.0, 3.8)
  camera.lookAt(0, 0.9, 0)

  const size = new THREE.Vector2()
  return {
    scene,
    clips: animations.map((c) => c.name),
    update(t) {
      scene.background = new THREE.Color(params.paper)
      if (params.rest) model.traverse((o) => o.isSkinnedMesh && o.skeleton.pose()) // bind pose, no animation
      else mixer.setTime(params.animate ? t : params.pose)
      hatch.update(params, t, renderer.getDrawingBufferSize(size), { camera, target: skinTarget })
    },
  }
}
