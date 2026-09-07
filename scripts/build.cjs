const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const path = require('node:path')
const kit = require('fontkit')
const sharp = require('sharp')

// Fontkit needs the variable TrueType source for optical sizing (Google Fonts).
const serif = kit
  .openSync('scripts/Newsreader.ttf')
  .getVariation({ opsz: 72, wght: 600 })
const mono = kit.openSync('static/fonts/ibm-plex-mono-latin-400-normal.woff2')
const colors = {
  language: '#305bc5',
  design: '#488978',
  trust: '#aaa950',
  attention: '#be4834',
  time: '#939cd9',
}
const ink = '#241d18',
  muted = '#706b64'
function line(font, text, size, x, y, tracking = 0, fill = ink) {
  const run = font.layout(text),
    scale = size / font.unitsPerEm
  let cursor = 0,
    svg = ''
  for (const [i, g] of run.glyphs.entries()) {
    const pos = run.positions[i]
    svg +=
      '<path transform="translate(' +
      (x + cursor + scale * pos.xOffset) +
      ' ' +
      (y - scale * pos.yOffset) +
      ') scale(' +
      scale +
      ' ' +
      -scale +
      ')" d="' +
      g.path.toSVG() +
      '"/>'
    cursor += scale * pos.xAdvance + tracking * size
  }
  return { svg: '<g fill="' + fill + '">' + svg + '</g>', width: cursor }
}

function wrap(title) {
  const words = title.split(/\s+/)
  const width = (text) => {
    const run = serif.layout(text)
    return run.advanceWidth / serif.unitsPerEm - 0.022 * run.glyphs.length
  }
  let lines = [title],
    widest = width(title)
  if (widest > 10.25) {
    for (let i = 1; i < words.length; i++) {
      const pair = [words.slice(0, i).join(' '), words.slice(i).join(' ')]
      const max = Math.max(...pair.map(width))
      if (max < widest) {
        lines = pair
        widest = max
      }
    }
  }
  return { lines, size: Math.min(100, Math.floor(1025 / widest)) }
}

async function render(file) {
  const { title, date, topics, minutes } = JSON.parse(
    fs.readFileSync(file, 'utf8'),
  )
  const { lines, size } = wrap(title)
  let svg =
    '<svg width="1200" height="630" xmlns="http://www.w3.org/2000/svg"><rect width="1200" height="630" fill="#faf8f1"/>'
  svg += line(serif, 'arnau díaz', 177, 85, 200, -0.035).svg
  lines.forEach(
    (t, i) =>
      (svg += line(
        serif,
        t,
        size,
        86,
        458 - (lines.length - 1 - i) * size * 1.04,
        -0.022,
      ).svg),
  )
  let x = 88
  function metadata(text) {
    const part = line(mono, text, 30, x, 544, 0, muted)
    svg += part.svg
    x += part.width
  }
  const separator = topics?.length >= 3 ? ' · ' : '  ·  '
  metadata(date)
  for (const topic of topics || []) {
    metadata(separator)
    svg +=
      '<rect x="' +
      x +
      '" y="526" width="14" height="14" rx="2" fill="' +
      (colors[topic] || muted) +
      '"/>'
    x += 28
    metadata(topic)
  }
  metadata(separator + minutes + ' min')
  if (x > 1150 || size < 40) throw Error('Card overflow: ' + title)
  await sharp(Buffer.from(svg + '</svg>'), { density: 216 })
    .resize(1200, 630)
    .png()
    .toFile(file.replace(/\.json$/, '.png'))
  fs.unlinkSync(file)
}

async function build() {
  const args = process.argv.slice(2)
  const destination = args.includes('--destination')
    ? args[args.indexOf('--destination') + 1]
    : 'public'
  execFileSync('hugo', ['--gc', '--minify', '--panicOnWarning', ...args], {
    stdio: 'inherit',
    env: { ...process.env, HUGO_RENDER_CARDS: '1' },
  })
  const folder = path.join(destination, 'og')
  for (const name of fs.readdirSync(folder)) {
    if (/\.[a-f0-9]{16}\.json$/.test(name))
      await render(path.join(folder, name))
  }
}
build().catch((error) => {
  console.error(error)
  process.exitCode = 1
})
