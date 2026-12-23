const cues = [
  [0, 'im.|off(|"something");', [0, 0.35, 0.65]],
  [
    1.13,
    'staying.|up(|"for_|like_|30_|nights");',
    [0, 0.41, 0.64, 0.85, 1.06, 1.48],
  ],
  [3.24, 'halfway.|crazy(|"im_|blaming_|life");', [0, 0.43, 0.89, 1.12, 1.65]],
  [
    5.36,
    'thats.|onMe(|"i_|cant_|take_|advice");',
    [0, 0.27, 0.76, 0.92, 1.15, 1.42],
  ],
  [
    7.43,
    'made.|myself(|"i_|did_|something_|right");',
    [0, 0.28, 0.83, 1, 1.18, 1.62],
  ],
  [9.23, 'you.|and(|"your_|perfect_|highlight");', [0, 0.22, 0.42, 0.72, 1.17]],
  [
    11.01,
    'say.|iWont(|"stay_|tonight"|).but(|iMight);',
    [0, 0.23, 0.65, 1.02, 1.45, 1.78],
  ],
  [
    13.28,
    'i.|aint|Never(|"felt_|this_|way", |"in_my…");',
    [0, 0.14, 0.35, 0.7, 0.93, 1.15, 1.45],
  ],
  [
    15.36,
    'i.|aint|Never(|"felt_|this_|way", |"in_my_|life");',
    [0, 0.14, 0.35, 0.7, 0.93, 1.14, 1.39, 1.77],
  ],
  [17.65, "// cause |i…", [0, 0.3]],
  [18.1, "if (i.|dont|Blink()) {", [0, 0.6, 1.19]],
  [20.0, "  i.|dont|Blink();", [0, 0.54, 1.1]],
  [
    21.58,
    '  i.|just(|"get_|it_|on", |"babe");',
    [0, 0.17, 0.4, 0.62, 0.84, 1.29],
  ],
  [23.56, '  impulsive(|"im_|sorry");', [0, 0.66, 0.92]],
  [
    25.52,
    '  i.|cant|Blame(|"my|self", |"for_|me");',
    [0, 0.34, 0.6, 0.88, 1.18, 1.68, 1.91],
  ],
  [28.13, '  aint.|no(|"sorry");', [0, 0.33, 0.65]],
  [29.69, '  once.|iSee(|"i_|want_|it");', [0, 0.39, 0.82, 1.08, 1.42]],
  [31.88, '  take|Off(|"hit_|that_|runway");', [0, 0.31, 0.61, 0.84, 1.13]],
  [33.83, "}", [0]],
];
const { sin, cos, exp, PI } = Math;
const ease = (x) => {
  x = Math.min(1, Math.max(0, x));
  return x * x * (3 - 2 * x);
};
const rows = cues.map(([time, str, beats], i) => {
  const parts = str.split("|"),
    end = cues[i + 1]?.[0] ?? 34;
  return {
    time,
    end,
    text: parts.join(""),
    count(t) {
      let n = 0;
      parts.forEach((s, k) => {
        const u =
          (t - time - beats[k] + (k ? 0.055 : 0)) /
          Math.min(
            0.32,
            (beats[k + 1] ?? end - time) -
              beats[k] -
              (k === parts.length - 1 ? 0.015 : 0.055),
          );
        n += s.length * (0.54 * ease(u) + 0.46 * Math.max(0, Math.min(1, u)));
      });
      return n;
    },
  };
});
const current = (t) =>
  Math.max(
    0,
    rows.findLastIndex((r) => r.time <= t),
  );
function draw(c, t) {
  c.setTransform(1.5, 0, 0, 1.5, 0, 0);
  const box = (x, y, w, h, col) => {
    c.fillStyle = col;
    c.fillRect(x, y, w, h);
  };
  const label = (s, x, y, size, col) => {
    c.font = size + "px DM";
    c.fillStyle = col;
    c.fillText(s, x, y);
  };
  const line = (x, y, X, Y, col, w = 1) => {
    c.strokeStyle = col;
    c.lineWidth = w;
    c.beginPath();
    c.moveTo(x, y);
    c.lineTo(X, Y);
    c.stroke();
  };
  const haze = (x, y, r, col) => {
    let g = c.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, col);
    g.addColorStop(1, "transparent");
    box(x - r, y - r, r * 2, r * 2, g);
  };
  const i = current(t),
    row = rows[i],
    age = t - row.time,
    n = row.count(t);
  const beat = (bass[Math.floor(t * 60)] || 0) / 100,
    hook = ease((t - 17.5) / 0.9),
    fly = ease((t - 31.18) / 1.35);
  const pink = "#ff476f",
    gold = "#ffcb94",
    cyan = "#7de4ec";
  box(0, 0, 1280, 720, "#080a13");
  haze(235 + 140 * sin(t * 0.4), 40, 890, "#22336499");
  haze(1030, 615 + 75 * sin(t), 790, "#831b466b");
  haze(680, 380, 490, "rgba(233,44,88," + 0.07 * beat + ")");

  if (!draw.city) {
    draw.city = [0, 1, 2].map((layer) => {
      const sheet =
        typeof document === "undefined"
          ? makeSurface(2560, 620)
          : document.createElement("canvas");
      sheet.width = 2560;
      sheet.height = 620;
      const g = sheet.getContext("2d");
      g.scale(2, 2);
      let seed = 281 + layer;
      function random() {
        seed = (seed * 16807) % 2147483647;
        return seed / 2147483647;
      }
      for (let x = 0; x < 1280; ) {
        const w = Math.floor(14 + random() * 35 + 12 * layer),
          h = 25 + random() ** 2 * (185 - 38 * layer),
          y = 310 - h;
        const paint = (a, b, d, e, col) => {
          g.fillStyle = col;
          g.fillRect(a, b, d, e);
        };
        let wall = ["#252445", "#161932", "#0b0e21"][layer],
          neon = random() < 0.5 ? "#66daff" : "#ff658a";
        paint(x, y, w, h, wall);
        paint(x, y, w, 1, neon + "70");
        paint(x, y, w * 0.21, h, "#02031b54");
        if (random() < 0.38) {
          paint(x + w * 0.25, y - 9, w * 0.5, 9, wall);
          paint(x + w * 0.5, y - 31, 1, 28, wall);
          paint(x + w * 0.5, y - 31, 1.7, 2, "#ff5068");
        }
        if (random() < 0.38)
          paint(x + w - 4, y + 2, 1.3, h * 0.76, neon + "b0");
        for (let a = x + 4; a < x + w - 4; a += 5)
          for (let b = y + 6; b < 308; b += 6)
            if (random() < 0.38)
              paint(
                a,
                b,
                2.5,
                1.5,
                random() < 0.35
                  ? "#ffbe8f99"
                  : neon + (random() < 0.6 ? "55" : "a0"),
              );
        x += w + random() * 6;
      }
      return sheet;
    });
  }
  const rise = ease(t / 11),
    horizon = 590 - 73 * hook - 125 * fly;
  const sx = 971 - 90 * rise - 241 * fly + 20 * sin(0.42 * t) * (1 - fly),
    sy = horizon - 91 - 52 * rise + 89 * fly;
  const radius = 89 + 28 * hook + 4 * beat;
  haze(sx, sy, 358, "#ff405660");
  haze(211, horizon - 55, 370, "#4142be65");
  c.save();
  c.beginPath();
  c.arc(sx, sy, radius, 0, 2 * PI);
  c.clip();
  let sun = c.createLinearGradient(0, sy - radius, 0, sy + radius);
  sun.addColorStop(0, "#ffe5af");
  sun.addColorStop(0.43, "#ff7d82");
  sun.addColorStop(1, "#db1777");
  c.globalAlpha = 0.64 + 0.28 * hook;
  for (let a = -140; a < 140; a += 9) {
    let y = a + ((t * 9) % 9);
    box(sx - 150, sy + y, 300, Math.min(9, 6 - y * 0.043), sun);
  }
  c.restore();

  c.save();
  c.translate(sx, sy);
  c.rotate(-0.35 + 0.19 * sin(0.42 * t));
  for (let j = 0; j < 4; j++) {
    const r = radius + 19 + j * 17 + 8 * sin(t * 1.1 + j),
      theta = t * (0.36 + j * 0.13) + j * 1.73;
    c.strokeStyle = j % 2 ? "#ffbf995c" : "#85eaff50";
    c.lineWidth = 1;
    c.beginPath();
    c.ellipse(0, 0, r, r * (1 - j * 0.18), 0, theta, theta + 4.85);
    c.stroke();
    box(r * cos(theta) - 2, r * (1 - j * 0.18) * sin(theta) - 2, 4, 4, gold);
  }
  c.restore();
  for (let j = 0; j < 48; j++) {
    const x = ((j * 371 + 30 * t) % 1400) - 60,
      y = 90 + ((j * 211) % 329);
    c.globalAlpha = 0.24 + 0.2 * sin(j + 2 * t);
    box(x, y, 2, 2, "#c4eeff");
    if (j % 8 === 0) {
      line(x - 5, y + 1, x + 7, y + 1, cyan);
      line(x + 1, y - 5, x + 1, y + 7, cyan);
    }
  }
  c.globalAlpha = 1;
  for (let j = 0; j < 3; j++) {
    const offset =
      (t * (7 + 12 * j) + sin(t * 0.67) * (5 + j * 4) + fly * 62) % 1280;
    const y = horizon + 12 * j;
    c.save();
    c.globalAlpha = 0.96 - 0.24 * fly;
    for (let x = -offset; x < 1280; x += 1280)
      c.drawImage(draw.city[j], x, y - 310, 1280, 310);
    c.restore();
  }

  box(0, horizon + 24, 1280, 340, "#0a0c21");
  for (let j = 0; j < 290; j++) {
    const f = (j * 0.618033 + t * 0.082) % 1,
      y = horizon + 24 + 240 * f,
      x = j % 3 ? (j * 277) % 1280 : sx + sin(j * 19.1) * (36 + 93 * f);
    c.globalAlpha = (1 - f) * (0.23 + 0.16 * sin(t * 4 + j)) * (1 - fly);
    box(
      x + 7 * sin(t * 3 + j),
      y,
      4 + 25 * f,
      1.6,
      j % 3 === 0 ? gold : j % 2 ? pink : cyan,
    );
  }
  c.globalAlpha = 1;
  for (let j = 0; j < 3; j++) {
    const px = ((t * 85 + j * 490) % 1580) - 160,
      py = 192 + j * 101 - px * 0.105;
    let tail = c.createLinearGradient(px - 142, 0, px, 0);
    tail.addColorStop(0, "transparent");
    tail.addColorStop(1, j === 1 ? cyan : gold);
    line(px - 142, py + 15, px, py, tail, 1.1);
    haze(px, py, 10, "#ffeec799");
  }

  const veil = c.createLinearGradient(0, 0, 1280, 0);
  veil.addColorStop(0, "#08091a66");
  veil.addColorStop(0.32, "#08091aee");
  veil.addColorStop(0.86, "#09091965");
  veil.addColorStop(1, "#09091912");
  box(0, 0, 1280, 720, veil);
  for (let hit of [18.1, 20, 23.56, 25.52, 29.69, 31.88]) {
    const p = (t - hit) / 1.55;
    if (p > 0 && p < 1) {
      c.save();
      c.globalAlpha = 0.48 * (1 - p);
      c.strokeStyle = hit < 22 ? cyan : pink;
      c.lineWidth = 2;
      c.beginPath();
      c.arc(sx, sy, radius + 520 * p, 0, PI * 2);
      c.stroke();
      c.restore();
    }
  }

  const speed = 0.13 * t + fly * 1.7;
  c.save();
  for (let j = 0; j < 128; j++) {
    let z = (j * 0.618 + speed) % 1,
      a = j * 24.72,
      x = 640 + cos(a) * 860 * z,
      y = 370 + sin(a) * 510 * z;
    c.globalAlpha = sin(PI * z) * (0.16 + 0.35 * fly);
    line(
      x,
      y,
      x + cos(a) * z * (3 + 90 * fly),
      y + sin(a) * z * (2 + 50 * fly),
      j % 4 ? pink : cyan,
      1.5 * z,
    );
  }
  c.globalAlpha = 0.84 * fly;
  for (let j = -5; j <= 5; j++)
    line(640, 387, 640 + j * 186, 740, j % 3 ? "#fe547452" : gold, 1.4);
  for (let j = 0; j < 20; j++) {
    let f = ((j / 20 + t * 0.86) % 1) ** 3;
    line(
      640 - 760 * f,
      387 + 350 * f,
      640 + 760 * f,
      387 + 350 * f,
      "#f45f9d80",
      2 * f,
    );
    box(640 - 7 * f, 387 + 350 * f, 14 * f, 23 * f, "#ffebbd");
  }
  c.restore();
  c.save();
  c.globalAlpha = fly;
  for (let side of [-1, 1])
    for (let j = 0; j < 17; j++) {
      let v = ((j / 17 + t * 0.65) % 1) ** 2.6,
        x = 640 + side * v * 530,
        y = 387 + v * 320;
      haze(x, y, 4 + 23 * v, "#ff486caa");
      box(x - 4 * v, y, 8 * v + 1, 5 * v + 1, "#ffe6b5");
      if (j % 2 === 0)
        box(640 + side * 260 * v - 14 * v, y, 28 * v, 12 * v, "#fff2cf");
    }
  c.restore();

  let cursor = 0,
    scroll = 0;
  for (let k = -20; k <= 20; k++) {
    let a = t + k * 0.018;
    cursor += (rows[current(a)].count(a) * (1 + cos((k * PI) / 21))) / 42;
  }
  for (let k = 1; k < rows.length; k++)
    scroll += ease((t - rows[k].time + 0.17) / 0.52);
  const punch =
    exp(-(((t - 23.78) / 0.34) ** 2)) + exp(-(((t - 18.16) / 0.28) ** 2));
  let zoom =
    1.13 +
    0.155 * sin(t * 1.01 - 1) +
    0.11 * hook +
    0.22 * punch +
    0.034 * beat -
    0.23 * fly;
  let angle = 0.041 * sin(t * 0.72 - 0.9) + 0.017 * cos(t * 1.27) - 0.077 * fly;
  const origin = 343 - 5.1 * cursor + 36 * sin(0.79 * t),
    base = 355 + 32 * sin(0.88 * t);
  let span = 0;
  for (const r of rows)
    span = Math.max(
      span,
      r.text.length *
        ease((t - r.time + 0.72) / 1.12) *
        (1 - ease((t - r.end) / 0.65)),
    );
  zoom = Math.min(zoom, (1216 - origin) / (19.2 * span + 24));
  c.save();
  c.translate(origin, base);
  c.rotate(angle);
  c.scale(zoom, zoom);
  let top = -78 - 64 * Math.min(scroll, 2.7);
  box(-850, top, 2600, 44, "#090c18d9");
  line(-850, top + 44, 1650, top + 44, "#7787ab33");
  for (let [j, s] of [
    "index.html",
    "style.css",
    "impulsive.js",
    "impulsive.mp3",
  ].entries()) {
    let x = -90 + j * 177,
      col = ["#ff9171", "#7dbbff", "#ffdd78", pink][j];
    if (j === 2) {
      box(x, top, 177, 43, "#202134");
      box(x, top, 177, 2, pink);
    }
    label(["<>", "#", "JS", "♫"][j], x + 12, top + 27, 13, col);
    label(s, x + 39, top + 27, 14, j === 2 ? "#fff3e6" : "#9ea5bf");
    if (j === 3) box(x + 158, top + 20, 5 + 4 * beat, 5 + 4 * beat, pink);
  }
  let y = (i - scroll) * 64;
  let center = y - (i ? 64 : 0) * (1 - ease(age / 0.23));
  box(-84, center - 39, 1050, 54, "#090b1caa");
  let band = c.createLinearGradient(-84, 0, 960, 0);
  band.addColorStop(0, "#ff477e13");
  band.addColorStop(0.7, "#d9538212");
  band.addColorStop(1, "transparent");
  box(-84, center - 39, 1050, 54, band);
  box(-84, center - 39, 2, 54, pink);
  for (let k = Math.max(0, i - 6); k <= i; k++) {
    let yy = (k - scroll) * 64,
      live = k === i;
    if (yy < top + 69) continue;
    c.save();
    c.globalAlpha = live
      ? 1
      : Math.max(0.05, 0.77 + yy / 365) *
        (1 - 0.42 * ease(age / 0.58)) *
        ease((yy - top - 69) / 44);
    label(
      String(k + 1).padStart(2, "0"),
      -66,
      yy,
      17,
      live ? "#fac1d3" : "#abb1c9",
    );
    if (k === 9) {
      c.save();
      c.globalAlpha =
        0.94 * ease((t - 17.88) / 0.36) * ease((yy - top - 69) / 70);
      label("// Fckn.g4b", 266, yy, 20, "#99bcad");
      c.restore();
    }
    let p = 0;
    for (let token of rows[k].text.match(/\/\/.*|"[^"]*"|[a-zA-Z]+|./g)) {
      let color =
        token[0] === '"'
          ? gold
          : token.startsWith("//")
            ? "#a1dbc1"
            : /[A-Za-z]/.test(token)
              ? rows[k].text[p - 1] === "."
                ? cyan
                : pink
              : "#bba5fc";
      const len = live ? n - p : token.length;
      if (live) {
        c.shadowBlur = 12;
        c.shadowColor = color + "66";
      }
      if (len > 0)
        label(token.slice(0, Math.floor(len)), p * 19.2, yy, 32, color);
      if (len >= 0 && len < token.length) {
        c.globalAlpha = ease(len % 1);
        label(
          token[Math.floor(len)],
          Math.floor(n) * 19.2,
          yy + 6 * (1 - (len % 1)),
          32,
          "#ffffff",
        );
        c.globalAlpha = 1;
      }
      p += token.length;
    }
    c.restore();
  }
  let x = 19.2 * n + 4;
  haze(x, y - 12, 69, pink + "33");
  c.shadowColor = pink;
  c.shadowBlur = 18;
  box(x, y - 29, 12 + 3 * beat, 36, pink);
  c.shadowBlur = 0;
  for (let j = 1; j < 21; j++) {
    let dt = (j * 0.173 + t) % 0.36;
    if (dt > age) continue;
    let xx = row.count(t - dt) * 19.2;
    if (xx === n) continue;
    c.globalAlpha = (1 - dt / 0.36) * 0.78;
    box(
      xx + dt * 60 * cos(j * 5),
      y - 10 + sin(12 * j) * dt * 140,
      2,
      2,
      j % 3 ? pink : gold,
    );
  }
  c.restore();

  for (let hit of [19.25, 21.08, 23.67]) {
    let u = (t - hit) / 1.32;
    if (u > 0 && u < 1) {
      c.save();
      c.globalAlpha = 0.15 * sin(PI * u);
      c.font = "132px DM";
      c.strokeStyle = pink;
      c.strokeText(
        hit > 22 ? "IMPULSIVE" : "BLINK",
        630 - 130 * u,
        557 + 45 * u,
      );
      c.restore();
    }
  }
  let shade = c.createLinearGradient(0, 0, 0, 720);
  for (let [at, v] of [
    [0, 0.95],
    [0.19, 0.24],
    [0.43, 0],
    [0.62, 0],
    [0.81, 0.13],
    [1, 0.94],
  ])
    shade.addColorStop(at, "rgba(5,6,14," + v + ")");
  box(0, 0, 1280, 720, shade);
  label("I M P U L S I V E", 52, 49, 15, "#f6e9ed");
  label("THEKIDSZN", 52, 71, 12, "#9296ab");
  for (let j = 0; j < 160; j++) {
    let v = 2 + (15 * (bass[Math.floor(t * 60) + j - 80] || 0)) / 100;
    box(146 + j * 6.15, 663 - v, 2, 2 * v, j / 160 < t / 34 ? pink : "#54546e");
  }
  label(
    t < 10
      ? "00:" + Math.floor(t + 50)
      : "01:" + String(Math.floor(t - 10)).padStart(2, "0"),
    52,
    669,
    16,
    "#f3dce4",
  );
  label("01:24", 1172, 669, 16, "#aca5bc");
  box(
    0,
    0,
    1280,
    720,
    "rgba(3,4,10," +
      Math.max(1 - ease(t / 0.23), ease((t - 33.64) / 0.36)) +
      ")",
  );
}
