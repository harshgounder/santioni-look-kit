// regression test (review 2026-10-11 #2): resizing while the map beat is on screen must not break its texture
import puppeteer from 'puppeteer-core'
import { createServer } from 'vite'
const server = await createServer({ root: new URL('..', import.meta.url).pathname, logLevel: 'error', server: { port: 0 } }); await server.listen()
const b = await puppeteer.launch({ executablePath: '/usr/bin/brave', headless: true, args: ['--use-angle=gl-egl', '--ignore-gpu-blocklist'],
  env: { ...process.env, __NV_PRIME_RENDER_OFFLOAD: '1', __GLX_VENDOR_LIBRARY_NAME: 'nvidia', __EGL_VENDOR_LIBRARY_FILENAMES: '/usr/share/glvnd/egl_vendor.d/10_nvidia.json' }, defaultViewport: { width: 1280, height: 800 } })
const p = await b.newPage(); const msgs = []
p.on('console', (m) => { const t = m.text(); if (/GL_|WebGL|INVALID|texSubImage/i.test(t)) msgs.push(t.slice(0, 160)) })
await p.goto(`${server.resolvedUrls.local[0]}?scene=story`); await p.waitForFunction(() => window.__lab?.ready && window.__story, { timeout: 30000 })
await p.evaluate(() => { const m = window.__story.update().beats.find((x) => x.hold); scrollTo(0, m.top + innerHeight * 0.4) }); await new Promise((r) => setTimeout(r, 1500))
await p.setViewport({ width: 1500, height: 950 }); await new Promise((r) => setTimeout(r, 1500))
await p.evaluate(() => { const m = window.__story.update().beats.find((x) => x.hold); scrollTo(0, m.top + innerHeight * 0.4) }); await new Promise((r) => setTimeout(r, 1500))
console.log(`${msgs.length === 0 ? 'PASS' : 'FAIL'} no WebGL errors after a resize on the map beat (${msgs.length}) ${msgs.slice(0, 2).join(' | ')}`)
await b.close(); await server.close()
process.exit(msgs.length === 0 ? 0 : 1)
