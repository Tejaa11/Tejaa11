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
const sceneArg = process.argv.indexOf('--scene');
const scene = sceneArg === -1 ? 'night' : process.argv[sceneArg + 1];
if (!['day', 'sunset', 'night'].includes(scene)) throw new Error('--scene expects day, sunset or night');
const night = scene === 'night';
const stem = night ? 'room-pixel' : 'room-' + scene;
const background = data(night ? 'typing/pixel-background.png' : 'typing/' + scene + '.png');
const poses = data('typing/poses.png');
const FRAMES = 48;
// Composite every layer on the same pixel grid, then double without smoothing.
const WIDTH = 434;
const HEIGHT = 175;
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

// Interpolate along the viaduct. Each coach stays upright as it rounds the bend.
const track = [
  [795, 338], [755, 346], [715, 355], [675, 367], [635, 377],
  [595, 387], [556, 399], [520, 415], [498, 434], [491, 451],
  [502, 472], [529, 490], [564, 504], [606, 515], [650, 530],
];
function rail(t) {
  const i = Math.max(0, Math.min(track.length - 2, Math.floor(t)));
  return track[i].map((v, j) => Math.round(v + (track[i + 1][j] - v) * (t - i)));
}

function seaTrain(phase) {
  let cars = '';
  for (let car = 3; car >= 0; car--) {
    const t = phase * 19 - car;
    const [x, y] = rail(t);
    const [u, v] = rail(t - .97);
    const h = Math.round(21 + t);
    const w = Math.round(h * .45);
    cars += `<g stroke="#111b39" stroke-width="3">
      <path d="M${x} ${y}L${u} ${v}v-${h}L${x} ${y-h}Z" fill="#b13832"/>
      <path d="M${u} ${v-h}L${x} ${y-h}" stroke="#a2bcd8" stroke-width="5"/>
      <path d="M${u} ${v-h*.57}L${x} ${y-h*.57}" stroke="#ffdc83" stroke-dasharray="8 6" stroke-width="10"/>
      <rect x="${x-w}" y="${y-h}" width="${2*w}" height="${h}" rx="5" fill="#8b252a"/>
      <rect x="${x-w+3}" y="${y-h+3}" width="${2*w-6}" height="${h*.42}" fill="#31587b"/>
    </g>`;
    if (car === 0) cars += `<circle cx="${x}" cy="${y-7}" r="6" fill="#fff4b8"/>`;
  }
  return cars;
}

function gulls(phase) {
  return [0, 1, 2].map(i => {
    const x = 35 + 860 * phase - 42 * i;
    const y = 190 - 36 * phase + [0, 22, -14][i];
    const wing = Math.round(10 * Math.cos(2 * Math.PI * (phase * 5 + i / 3)));
    return `<path d="M${x} ${y}l-10 -5 -10 ${-wing} M${x} ${y}l10 -5 10 ${-wing}"
      stroke="#202443" stroke-width="5" fill="none"/>`;
  }).join('');
}

function frameSvg(frame) {
  const phase = frame / FRAMES;
  const drops = rain.map(drop => {
    const y = (drop.y + phase * 700 * drop.speed) % 700 - 180;
    return `<path d="M${drop.x.toFixed(2)} ${y.toFixed(2)}l-6 ${drop.length}"/>`;
  }).join('');
  let steam = '';
  for (const [x, y] of [[285, 555], [1740, 440]]) {
    for (let i = 0; i < 3; i++) {
      const p = (phase * 2 + i / 3) % 1;
      steam += `<path d="M${x + i * 5} ${y}q-12-15 0-29t0-29" ` +
        `transform="translate(${(p * 10).toFixed(2)},${(-p * 48).toFixed(2)})" ` +
        `opacity="${(Math.sin(p * Math.PI) * .55).toFixed(3)}"/>`;
    }
  }
  const beacon = night ? Math.max(0, Math.sin(phase * 4 * Math.PI)) ** 6 : 0;
  // A single glint travels across the curls of the fruit during a typing pause.
  const glint = [5, 10, 16, 10, 5][frame - 19] || 0;
  const glow = (.06 + .07 * (1 + Math.sin(phase * 4 * Math.PI))).toFixed(3);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${WIDTH}" height="${HEIGHT}" viewBox="0 0 1984 800">
    <defs><clipPath id="glass"><path d="M80 55L134 63V420H61Z M161 85L431 100V509H267V459L166 419Z M459 95L751 119V341L691 371L671 429L626 509H459Z M460 9L754 47V93L460 68Z"/></clipPath></defs>
    <image width="1984" height="800" preserveAspectRatio="none" href="${background}"/>
    <path d="M1423 311L1635 292L1632 371H1550V427L1417 430Z" fill="#bbf49a" opacity="${glow}"/>
    <path transform="translate(${1563 + (frame - 21) * 4} 418) scale(${glint})"
      d="M0-1H.17V-.17H1V.17H.17V1H-.17V.17H-1V-.17H-.17V-1Z" fill="#fffed5"/>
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
      <g fill="#fff3ad" opacity="${beacon}">
        <circle cx="715" cy="159" r="22" opacity=".23"/>
        <path d="M683 159l28-4 4-14 4 14 28 4-28 4-4 14-4-14Z"/>
      </g>
      ${seaTrain(phase)}
      ${night ? `<g fill="none" stroke="#b9eaff" stroke-width="4" opacity=".58">${drops}</g>` : gulls(phase)}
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
  const gif = path.join(assets, stem + '.gif');
  execFileSync('ffmpeg', [
    '-hide_banner', '-loglevel', 'error', '-y', '-framerate', '10',
    '-i', path.join(folder, 'frame-%03d.png'), '-filter_complex',
    '[0:v]format=rgb24,scale=iw*2:ih*2:flags=neighbor,split[a][b];' +
    '[a]palettegen=max_colors=128:reserve_transparent=1[p];[b][p]paletteuse=dither=none:diff_mode=rectangle',
    '-frames:v', String(FRAMES), '-loop', '0', gif,
  ]);
  execFileSync('ffmpeg', [
    '-hide_banner', '-loglevel', 'error', '-y', '-i', gif, '-frames:v', '1',
    path.join(assets, stem + '-still.png'),
  ]);
  console.log(`Built ${FRAMES} frames, ${WIDTH*2}×${HEIGHT*2}, ${FRAMES / 10} seconds, infinite loop`);
  console.log(`GIF: ${fs.statSync(gif).size} bytes`);
} finally {
  if (arg === -1) fs.rmSync(folder, {recursive: true, force: true});
}
