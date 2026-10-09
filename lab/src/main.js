import * as THREE from 'three'
import { flags } from './flags.js'

const scenes = {
  smoke: () => import('./scenes/smoke.js'),
  hatch: () => import('./scenes/hatch.js'),
}

async function createRenderer() {
  if (flags.backend !== 'webgpu') return new THREE.WebGLRenderer({ antialias: true })
  const { WebGPURenderer } = await import('three/webgpu')
  const renderer = new WebGPURenderer({ antialias: true })
  await renderer.init()
  return renderer
}

function describe(renderer) {
  if (renderer.isWebGPURenderer) return { backend: renderer.backend.isWebGPUBackend ? 'webgpu' : 'webgl2 (webgpu fallback)' }
  const gl = renderer.getContext()
  const ext = gl.getExtension('WEBGL_debug_renderer_info')
  return { backend: 'webgl2', gpu: ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER) }
}

const renderer = await createRenderer()
renderer.setPixelRatio(flags.dpr)
renderer.setSize(innerWidth, innerHeight)
document.body.append(renderer.domElement)

const camera = new THREE.PerspectiveCamera(35, innerWidth / innerHeight, 0.1, 100)
camera.position.set(0, 0, 8)

const mod = await (scenes[flags.scene] ?? scenes.smoke)()
if (flags.preset) {
  const res = await fetch(`${import.meta.env.BASE_URL}presets/${flags.scene}.${flags.preset}.json`)
  if (res.ok) Object.assign(mod.params, await res.json())
  else console.warn(`preset ${flags.preset} not found`)
}
const world = await mod.create({ renderer, camera })
if (flags.panel) (await import('./panel.js')).createPanel(mod.params, flags.scene, mod.ranges)

addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight
  camera.updateProjectionMatrix()
  renderer.setSize(innerWidth, innerHeight)
})

function frame(t) {
  world.update(t)
  renderer.render(world.scene, camera)
}

// read by tools/shot.mjs. capture() renders and reads the canvas in the same task,
// before the frame is presented, so it works for WebGL and WebGPU without preserveDrawingBuffer
const lab = (window.__lab = {
  ...describe(renderer),
  frames: 0,
  ready: false,
  capture: (t = flags.t ?? 0) => (frame(t), renderer.domElement.toDataURL('image/png')),
})

renderer.setAnimationLoop((ms) => {
  frame(flags.t ?? ms / 1000)
  if (++lab.frames === 3) lab.ready = true
})
