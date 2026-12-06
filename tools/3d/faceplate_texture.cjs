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

(async () => {
  const C = N;
  const field = camo(C, C, 7);
  const tones = [[9, 9, 9], [24, 24, 24], [32, 32, 32]];
  const rgb = Buffer.alloc(C * C * 3);
  field.forEach((t, i) => rgb.set(tones[t], i * 3));
  const camoImg = await sharp(rgb, { raw: { width: C, height: C, channels: 3 } }).blur(1.6).png().toBuffer();

  // dragon: red pixels of the reference, with alpha from how red they are
  const crop = await sharp(ref).removeAlpha().extract({ left: X0, top: Y0, width: SRC, height: SRC }).resize(N, N, { kernel: 'lanczos3' }).sharpen({ sigma: 1.1 }).raw().toBuffer();
  const rgba = Buffer.alloc(N * N * 4);
  for (let i = 0; i < N * N; i++) {
    const r = crop[3 * i], g = crop[3 * i + 1], b = crop[3 * i + 2];
    const red = r - Math.max(g, b);
    const a = Math.max(0, Math.min(255, (red - 16) * 7));
    rgba[4 * i] = r; rgba[4 * i + 1] = g; rgba[4 * i + 2] = b; rgba[4 * i + 3] = r > 34 ? a : 0;
  }
  const dragon = await sharp(rgba, { raw: { width: N, height: N, channels: 4 } }).png().toBuffer();

  const mask = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${N}" height="${N}"><polygon points="${pts(panel)}" fill="#fff"/></svg>`);
  const panelArt = await sharp(camoImg).composite([{ input: dragon }]).png().toBuffer();
  const clipped = await sharp(panelArt).ensureAlpha().composite([{ input: mask, blend: 'dest-in' }]).png().toBuffer();
  await sharp({ create: { width: N, height: N, channels: 3, background: { r: 6, g: 6, b: 6 } } })
    .composite([{ input: clipped }])
    .png({ compressionLevel: 9 })
    .toFile(out);
  console.log('wrote', out);
})();
