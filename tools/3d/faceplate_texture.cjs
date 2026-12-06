// Build the Angosta One faceplate texture: black rim, black camo panel and
// the red low-poly dragon, lifted from the reference render.
//
// usage: node tools/3d/faceplate_texture.cjs <reference.webp|png> <out.png>
//
// The texture covers the square region of the render given in
// angosta_shape.json, so a model built from the same file can map it with
// a planar projection. The ANGOSTA band and lettering are modelled as
// geometry, not painted here.
const fs = require('fs');
const path = require('path');
const sharp = require('sharp');
const { contours } = require('d3-contour');
const simplify = require('simplify-js');

const [ref, out] = process.argv.slice(2);
const shape = JSON.parse(fs.readFileSync(path.join(__dirname, 'angosta_shape.json'), 'utf8'));
const { x: X0, y: Y0, size: SRC, pixels: N } = shape.texture;
const S = N / SRC; // texture pixels per reference pixel

// ---------- outline and panel polygon (texture pixels)
function catmull(P, n) {
  const o = [];
  for (let i = 0; i < P.length; i++)
    for (let k = 0; k < n; k++) {
      const f = k / n;
      const [p0, p1, p2, p3] = [-1, 0, 1, 2].map((d) => P[(i + d + P.length) % P.length]);
      o.push([0, 1].map((a) => 0.5 * (2 * p1[a] + (-p0[a] + p2[a]) * f + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * f * f + (-p0[a] + 3 * p1[a] - 3 * p2[a] + p3[a]) * f ** 3)));
    }
  return o;
}
const toTex = ([x, y]) => [(x - X0) * S, (y - Y0) * S];
const outline = catmull(shape.outline, 24);
// inset along the polygon's inward normals (outline is drawn clockwise on screen)
function inset(poly, d) {
  return poly.map((p, i) => {
    const a = poly[(i - 1 + poly.length) % poly.length];
    const b = poly[(i + 1) % poly.length];
    let tx = b[0] - a[0], ty = b[1] - a[1];
    const l = Math.hypot(tx, ty) || 1;
    tx /= l; ty /= l;
    return [p[0] - ty * d, p[1] + tx * d];
  });
}
const panel = inset(outline, shape.panel_inset_px).map(toTex);
const pts = (poly) => poly.map((p) => p.map((v) => v.toFixed(1)).join(',')).join(' ');

// ---------- camo: two-tone blobs from stretched value noise
function camo(w, h, seed) {
  const R = (i, j) => {
    let n = (i * 374761393 + j * 668265263 + seed * 982451653) | 0;
    n = (n ^ (n >>> 13)) * 1274126177;
    return ((n ^ (n >>> 16)) >>> 0) / 4294967295;
  };
  const sm = (t) => t * t * (3 - 2 * t);
  const noise = (x, y) => {
    const i = Math.floor(x), j = Math.floor(y), fx = sm(x - i), fy = sm(y - j);
    const a = R(i, j), b = R(i + 1, j), c = R(i, j + 1), d = R(i + 1, j + 1);
    return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy;
  };
  const buf = Buffer.alloc(w * h);
  for (let y = 0; y < h; y++)
    for (let x = 0; x < w; x++) {
      const u = x / w, v = y / h;
      // wide, wavy blobs like the reference: stretched along x, warped in y
      const warp = 0.5 * noise(u * 4, v * 4 + 9);
      const n = 0.62 * noise(u * 8 + warp, v * 17 + warp * 3) + 0.28 * noise(u * 17, v * 30) + 0.1 * noise(u * 40, v * 70);
      buf[y * w + x] = n > 0.66 ? 2 : n > 0.53 ? 1 : 0;
    }
  return buf;
}

// ---------- dragon vectorisation
// 1. upscale the dragon area of the render, smooth it, keep the red pixels
// 2. grow facets: neighbouring pixels join a facet while their colour stays
//    close to it, so each flat-shaded triangle becomes one region
// 3. fold specks into their closest neighbour, then trace and simplify each
//    facet's outline and fill it with the facet's own mean colour
async function vectoriseDragon(refPath) {
  const D = shape.dragon; // region of the render that holds the dragon
  const U = 4;
  const W = D.size * U;
  const img = await sharp(refPath).removeAlpha().extract({ left: D.x, top: D.y, width: D.size, height: D.size }).resize(W, W, { kernel: 'lanczos3' }).median(7).raw().toBuffer();
  const px = W * W;
  const isRed = new Uint8Array(px);
  for (let i = 0; i < px; i++) {
    const r = img[3 * i], g = img[3 * i + 1], b = img[3 * i + 2];
    isRed[i] = r > 38 && r - Math.max(g, b) > 28 ? 1 : 0;
  }
  const dist = (i, c) => Math.hypot(img[3 * i] - c[0], img[3 * i + 1] - c[1], img[3 * i + 2] - c[2]);
  const comp = new Int32Array(px).fill(-1);
  const regions = [];
  const stack = [];
  const nbrs = (j) => {
    const x = j % W, out = [];
    if (x > 0) out.push(j - 1);
    if (x < W - 1) out.push(j + 1);
    if (j >= W) out.push(j - W);
    if (j < px - W) out.push(j + W);
    return out;
  };
  for (let i = 0; i < px; i++) {
    if (!isRed[i] || comp[i] >= 0) continue;
    const id = regions.length;
    const sum = [img[3 * i], img[3 * i + 1], img[3 * i + 2]];
    let n = 1;
    comp[i] = id;
    stack.push(i);
    while (stack.length) {
      const j = stack.pop();
      const mean = [sum[0] / n, sum[1] / n, sum[2] / n];
      for (const q of nbrs(j)) {
        if (!isRed[q] || comp[q] >= 0) continue;
        if (dist(q, mean) > 22) continue;
        if (Math.hypot(img[3 * q] - img[3 * j], img[3 * q + 1] - img[3 * j + 1], img[3 * q + 2] - img[3 * j + 2]) > 6) continue;
        comp[q] = id;
        sum[0] += img[3 * q]; sum[1] += img[3 * q + 1]; sum[2] += img[3 * q + 2];
        n++;
        stack.push(q);
      }
    }
    regions.push({ id, n, sum, alive: true });
  }
  // fold small regions into the most similar neighbour
  const MIN = 1400; // pixels at 4x (about 90 pixels of the render)
  const pixelsOf = new Map();
  for (let i = 0; i < px; i++) if (comp[i] >= 0) { const r = comp[i]; if (!pixelsOf.has(r)) pixelsOf.set(r, []); pixelsOf.get(r).push(i); }
  const order = regions.filter((r) => r.n < MIN).sort((a, b) => a.n - b.n);
  for (const r of order) {
    if (!r.alive) continue;
    const mine = pixelsOf.get(r.id) || [];
    const touch = new Map();
    for (const j of mine) for (const q of nbrs(j)) { const c = comp[q]; if (c >= 0 && c !== r.id) touch.set(c, (touch.get(c) || 0) + 1); }
    const mean = r.sum.map((v) => v / r.n);
    let best = -1, bd = Infinity;
    for (const [c, edge] of touch) {
      const o = regions[c];
      const om = o.sum.map((v) => v / o.n);
      const d = Math.hypot(mean[0] - om[0], mean[1] - om[1], mean[2] - om[2]) - Math.min(edge, 400) * 0.02;
      if (d < bd) { bd = d; best = c; }
    }
    if (best < 0) { r.alive = false; for (const j of mine) comp[j] = -1; continue; }
    const o = regions[best];
    for (const j of mine) comp[j] = best;
    o.n += r.n; o.sum = o.sum.map((v, k) => v + r.sum[k]);
    pixelsOf.get(best).push(...mine);
    r.alive = false;
  }
  const facets = [];
  for (const r of regions) {
    if (!r.alive || r.n < MIN) continue;
    let minx = W, miny = W, maxx = 0, maxy = 0;
    for (const j of pixelsOf.get(r.id)) { const x = j % W, y = (j / W) | 0; if (x < minx) minx = x; if (x > maxx) maxx = x; if (y < miny) miny = y; if (y > maxy) maxy = y; }
    facets.push({ id: r.id, n: r.n, minx, miny, maxx, maxy, colour: r.sum.map((v) => v / r.n) });
  }
  console.log('dragon facets', facets.length);
  // trace, simplify and map to texture pixels
  const toTexPx = (x, y) => [((D.x + x / U) - X0) * S, ((D.y + y / U) - Y0) * S];
  const paths = [];
  for (const f of facets.sort((a, b) => b.n - a.n)) {
    const w = f.maxx - f.minx + 3, h = f.maxy - f.miny + 3;
    const grid = new Float64Array(w * h);
    for (let y = f.miny; y <= f.maxy; y++)
      for (let x = f.minx; x <= f.maxx; x++) if (comp[y * W + x] === f.id) grid[(y - f.miny + 1) * w + (x - f.minx + 1)] = 1;
    const [mp] = contours().size([w, h]).thresholds([0.5])(grid);
    let d = '';
    for (const poly of mp.coordinates)
      for (const ring of poly) {
        const pts = simplify(ring.map(([x, y]) => ({ x: x + f.minx - 1, y: y + f.miny - 1 })), 3.2, true);
        if (pts.length < 3) continue;
        d += 'M' + pts.map((p) => toTexPx(p.x, p.y).map((v) => v.toFixed(1)).join(' ')).join('L') + 'Z';
      }
    // a touch more saturation and contrast keeps the facets readable on the faceplate
    const [r, g, b] = f.colour;
    const col = [Math.min(255, r * 1.08), g * 0.85, b * 0.9].map((v) => Math.round(v));
    const fill = `rgb(${col.join(',')})`;
    paths.push(`<path d="${d}" fill="${fill}" stroke="${fill}" stroke-width="3" stroke-linejoin="round" fill-rule="evenodd"/>`);
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${N}" height="${N}">${paths.join('')}</svg>`;
}

(async () => {
  const C = N;
  const field = camo(C, C, 7);
  const tones = [[9, 9, 9], [24, 24, 24], [32, 32, 32]];
  const rgb = Buffer.alloc(C * C * 3);
  field.forEach((t, i) => rgb.set(tones[t], i * 3));
  const camoImg = await sharp(rgb, { raw: { width: C, height: C, channels: 3 } }).blur(1.6).png().toBuffer();

  // dragon: rebuilt as flat-coloured polygons so the low-poly facets stay
  // sharp at any size (see vectoriseDragon below)
  const dragonSvg = await vectoriseDragon(ref);
  const dragon = await sharp(Buffer.from(dragonSvg)).png().toBuffer();

  const mask = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${N}" height="${N}"><polygon points="${pts(panel)}" fill="#fff"/></svg>`);
  const panelArt = await sharp(camoImg).composite([{ input: dragon }]).png().toBuffer();
  const clipped = await sharp(panelArt).ensureAlpha().composite([{ input: mask, blend: 'dest-in' }]).png().toBuffer();
  await sharp({ create: { width: N, height: N, channels: 3, background: { r: 6, g: 6, b: 6 } } })
    .composite([{ input: clipped }])
    .png({ compressionLevel: 9 })
    .toFile(out);
  console.log('wrote', out);
})();
