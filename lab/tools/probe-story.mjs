// check the story module's scroll smoothing against the Santioni measurement (0.5 of the remaining distance per
// 60 fps frame) and that prefers-reduced-motion turns it off
import puppeteer from 'puppeteer-core'
import { createServer } from 'vite'
const server = await createServer({ root: new URL('..', import.meta.url).pathname, logLevel: 'error', server: { port: 0 } })
await server.listen()
const browser = await puppeteer.launch({ executablePath: '/usr/bin/brave', headless: true, args: ['--use-angle=gl-egl', '--ignore-gpu-blocklist'],
  env: { ...process.env, __NV_PRIME_RENDER_OFFLOAD: '1', __GLX_VENDOR_LIBRARY_NAME: 'nvidia', __EGL_VENDOR_LIBRARY_FILENAMES: '/usr/share/glvnd/egl_vendor.d/10_nvidia.json' },
  defaultViewport: { width: 1280, height: 800 } })
for (const reduce of [false, true]) {
  const page = await browser.newPage()
  if (reduce) await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }])
  await page.goto(`${server.resolvedUrls.local[0]}?scene=story`)
  await page.waitForFunction(() => window.__lab?.ready && window.__story, { timeout: 30000 })
  const s = await page.evaluate(async () => {
    const y0 = __story.y; scrollTo(0, y0 + 200); const out = []
    for (let i = 0; i < 8; i++) { await new Promise((r) => requestAnimationFrame(r)); out.push(+(__story.y - y0).toFixed(1)) }
    return out
  })
  console.log(reduce ? 'reduced motion' : 'normal', JSON.stringify(s))
  await page.close()
}
await browser.close(); await server.close(); process.exit(0)
