import { Pane } from 'tweakpane'

// one binding per param; presets are plain JSON of the params object
export function createPanel(params, title) {
  const pane = new Pane({ title })
  for (const key of Object.keys(params)) pane.addBinding(params, key)
  pane.addButton({ title: 'copy preset json' }).on('click', () => {
    const json = JSON.stringify(params, null, 2)
    navigator.clipboard?.writeText(json)
    console.log(json)
  })
  return pane
}
