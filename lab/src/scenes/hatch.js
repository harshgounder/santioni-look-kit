import * as THREE from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { createHatch, hatchParams, hatchRanges } from '../look/hatch.js'

// GLSL material on WebGLRenderer, TSL material on WebGPURenderer (same params, same update API)

// S1b: the hatch look on a walking test character (three.js example models, local only, never shipped)
export const params = { ...hatchParams, model: 'Xbot', clip: 'walk', animate: true, pose: 0.4 }
export const ranges = { ...hatchRanges, model: { options: { Xbot: 'Xbot', Soldier: 'Soldier' } }, pose: { min: 0, max: 2 } }

export async function create({ renderer, camera }) {
  const scene = new THREE.Scene()
  const hatch = renderer.isWebGPURenderer ? (await import('../look/hatch-tsl.js')).createHatch() : createHatch()
  const gltf = await new GLTFLoader().loadAsync(`${import.meta.env.BASE_URL}models/${params.model}.glb`)
  const model = gltf.scene
  const hulls = []
  model.traverse((o) => {
    if (!o.isMesh) return
    o.material = hatch.fill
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
  const clip = THREE.AnimationClip.findByName(gltf.animations, params.clip) ?? gltf.animations[0]
  mixer.clipAction(clip).play()

  camera.position.set(0, 1.0, 3.8)
  camera.lookAt(0, 0.9, 0)

  const size = new THREE.Vector2()
  return {
    scene,
    clips: gltf.animations.map((c) => c.name),
    update(t) {
      scene.background = new THREE.Color(params.paper)
      mixer.setTime(params.animate ? t : params.pose)
      hatch.update(params, t, renderer.getDrawingBufferSize(size), { camera, target: skinTarget })
    },
  }
}
