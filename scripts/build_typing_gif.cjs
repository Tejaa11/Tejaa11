/** Assemble generated poses on a fixed room, then encode a seamless GIF.
 * Optional authoring tools: @resvg/resvg-js 2.6.2 and FFmpeg.
 * These tools are not needed by the profile's daily publishing workflow.
 */
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const {execFileSync} = require('node:child_process');
const {Resvg} = require('@resvg/resvg-js');

const root = path.resolve(__dirname, '..');
const assets = path.join(root, 'assets/workshop');
const data = name => 'data:image/png;base64,' + fs.readFileSync(path.join(assets, name)).toString('base64');
const background = data('typing/background.png');
const poses = data('typing/poses.png');
const FRAMES = 48;
const WIDTH = 868;
const HEIGHT = 350;
const anchors = [[0, 0], [3, 2], [0, 0], [3, -1], [0, 1], [3, 0]];
// Hands move in short bursts. Hold the gaze between two glances down.
const hands = [
  0, 1, 4, 3, 2, 1, 0, 4, 3, 5, 5, 5,
  1, 4, 0, 2, 3, 4, 1, 5, 0, 0, 0, 0,
  3, 4, 1, 2, 0, 5, 4, 3, 2, 1, 5, 5,
  0, 4, 3, 1, 2, 3, 4, 0, 5, 5, 0, 0,
];
const gaze = [0, 0, 1, 2, 2, 1, 0, 4, 5, 3, 3, 5, 0, 1, 2, 1, 0, 0, 4, 5, 3, 3, 5, 0];

function cel(pose, mask) {
  const [ax, ay] = anchors[pose];
  const x = -(pose % 2) * 512 - ax;
  const y = -Math.floor(pose / 2) * 512 - ay;
  return `<g clip-path="url(#${mask})"><image width="1024" height="1536" href="${poses}" x="${x}" y="${y}"/></g>`;
}

let seed = 11;
function random() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed / 4294967296;
}
const rain = Array.from({length: 160}, () => ({
  x: 65 + random() * 720, y: random() * 700,
  speed: 1 + Math.floor(random() * 3), length: 20 + Math.floor(random() * 24),
}));

function frameSvg(frame) {
  const phase = frame / FRAMES;
  const drops = rain.map(drop => {
    const y = (drop.y + phase * 700 * drop.speed) % 700 - 180;
    return `<path d="M${drop.x.toFixed(2)} ${y.toFixed(2)}l-6 ${drop.length}"/>`;
  }).join('');
  let steam = '';
  for (const [x, y] of [[260, 550], [1740, 438]]) {
    for (let i = 0; i < 3; i++) {
      const p = (phase * 2 + i / 3) % 1;
      steam += `<path d="M${x + i * 5} ${y}q-12-15 0-29t0-29" ` +
        `transform="translate(${(p * 10).toFixed(2)},${(-p * 48).toFixed(2)})" ` +
        `opacity="${(Math.sin(p * Math.PI) * .55).toFixed(3)}"/>`;
    }
  }
  const trainX = 900 - phase * 600;
  const trainY = 340 + 250 * phase ** 1.7;
  const angle = Math.atan2(425 * phase ** .7, -600) * 180 / Math.PI;
  const windows = Array.from({length: 7}, (_, i) =>
    `<rect x="${-74 + i * 9}" y="-4" width="5" height="6" fill="#ffcb81"/>`).join('');
  const glow = (.06 + .07 * (1 + Math.sin(phase * 4 * Math.PI))).toFixed(3);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${WIDTH}" height="${HEIGHT}" viewBox="0 0 1984 800">
    <defs><clipPath id="glass"><path d="M80 55L140 63V514L58 524Z M161 85L431 100V509L166 520Z M459 95L757 119V503L459 513Z M460 9L754 47V93L460 68Z"/></clipPath></defs>
    <image width="1984" height="800" preserveAspectRatio="none" href="${background}"/>
    <path d="M1420 310L1638 289L1636 398H1546V430L1415 431Z" fill="#bbf49a" opacity="${glow}"/>
    <g transform="translate(1055 197) scale(${563/512} ${625/512})">
      <defs>
        <clipPath id="seated"><path d="M0 230H282V315H512V512H0Z M412 216H512V315H412Z"/></clipPath>
        <clipPath id="upper"><path d="M0 0H512V190H282V230H0Z"/></clipPath>
        <clipPath id="arms"><path d="M282 190H512V216H412V315H282Z"/></clipPath>
      </defs>
      ${cel(0, 'seated')}
      ${cel(gaze[Math.floor(frame / 2)], 'upper')}
      ${cel(hands[frame], 'arms')}
    </g>
    <g clip-path="url(#glass)">
      <g fill="none" stroke="#c2dff2" stroke-width="3" opacity=".46">${drops}</g>
      <g transform="translate(${trainX.toFixed(2)},${trainY.toFixed(2)}) rotate(${angle.toFixed(2)})">
        <path d="M-82-8H-8L0-3V7H-82Z" fill="#293d50" stroke="#91a4af" stroke-width="2"/>
        ${windows}<rect x="-4" y="-3" width="4" height="6" fill="#fff1b3"/>
      </g>
    </g>
    <g fill="none" stroke="#f8e7ce" stroke-width="5" stroke-linecap="round">${steam}</g>
  </svg>`;
}

const arg = process.argv.indexOf('--frames-dir');
if (arg !== -1 && !process.argv[arg + 1]) throw new Error('--frames-dir needs a path');
const folder = arg === -1 ? fs.mkdtempSync(path.join(os.tmpdir(), 'workshop-gif-')) : path.resolve(process.argv[arg + 1]);
fs.mkdirSync(folder, {recursive: true});
try {
  for (let frame = 0; frame < FRAMES; frame++) {
    const png = new Resvg(frameSvg(frame)).render().asPng();
    fs.writeFileSync(path.join(folder, `frame-${String(frame).padStart(3, '0')}.png`), png);
  }
  fs.copyFileSync(path.join(folder, 'frame-000.png'), path.join(assets, 'room-typing-still.png'));
  execFileSync('ffmpeg', [
    '-hide_banner', '-loglevel', 'error', '-y', '-framerate', '10',
    '-i', path.join(folder, 'frame-%03d.png'), '-filter_complex',
    '[0:v]format=rgb24,split[a][b];[a]palettegen=reserve_transparent=1[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle',
    '-frames:v', String(FRAMES), '-loop', '0', path.join(assets, 'room-typing.gif'),
  ]);
  console.log(`Built ${FRAMES} frames, ${WIDTH}×${HEIGHT}, ${FRAMES / 10} seconds, infinite loop`);
  console.log(`GIF: ${fs.statSync(path.join(assets, 'room-typing.gif')).size} bytes`);
} finally {
  if (arg === -1) fs.rmSync(folder, {recursive: true, force: true});
}
