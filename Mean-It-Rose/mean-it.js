function createCanvas(w, h) {
  const el = document.createElement("canvas");
  el.width = w;
  el.height = h;
  return el;
}
const bg = createCanvas(1550, 900),
  b = bg.getContext("2d");
b.fillStyle = "#130910";
b.fillRect(0, 0, 1550, 900);
for (const [x, y, color] of [
  [290, 160, "#692034"],
  [1200, 680, "#46203d"],
]) {
  let a = b.createRadialGradient(x, y, 0, x, y, 760);
  a.addColorStop(0, color);
  a.addColorStop(1, "#13091000");
  b.fillStyle = a;
  b.fillRect(0, 0, 1550, 900);
}

const rows = [
  [
    [44.0, 'let heart = "'],
    [44.6, 'doubt";'],
  ],
  [
    [45.85, 'dont("kiss_me'],
    [47.0, '_right_now");'],
  ],
  [
    [48.0, 'dont("tell_me'],
    [49.0, "_that_you"],
    [49.65, '_need_me");'],
  ],
  [
    [50.23, 'dont("show_up'],
    [51.48, '_at_my_house");'],
  ],
  [
    [52.76, 'all.caughtUp("in'],
    [53.55, '_your_feelings");'],
  ],
  [
    [54.75, 'dont("run_me'],
    [55.9, "_round_and"],
    [56.65, '_round");'],
  ],
  [[57.18, 'dont("build_me_up");']],
  [
    [58.64, 'just.to("let_me'],
    [59.88, '_down");'],
  ],
  [
    [61.08, 'just.to("let_me'],
    [62.52, '_down",'],
  ],
  [
    [63.04, '    "down",'],
    [63.65, ' "down");'],
  ],
  [[64.52, "// hey"]],
  [
    [64.98, 'dont("mess'],
    [66.0, '_with_my_head");'],
  ],
  [
    [67.16, 'dont("tell_me'],
    [68.0, '_youre_falling");'],
  ],
  [
    [69.28, 'withFeet("still'],
    [70.49, '_on_the_ledge");'],
  ],
  [
    [71.84, 'im("all_out'],
    [72.92, '_of_breath");'],
  ],
  [
    [73.65, 'baby.dont("run_me'],
    [75.0, "_round_and"],
    [75.85, '_round");'],
  ],
  [
    [76.52, 'dont("kiss_me'],
    [77.6, '_no");'],
  ],
  [
    [78.0, 'dont("kiss_me'],
    [78.89, '_right_now");'],
  ],
  [
    [79.83, 'on.your("lips")'],
    [80.77, '.just("leave_it");'],
  ],
  [
    [82.23, "if (!you.mean"],
    [83.53, "It()) return;"],
  ],
  [[84.24, "// oh, yeah"]],
];
const clamp = (x) => Math.max(0, Math.min(1, x)),
  ease = (x) => {
    x = clamp(x);
    return x * x * (3 - 2 * x);
  };
const font = '42px "DejaVu Sans Mono",Consolas,monospace',
  cw = 25.3,
  h = 88;
const code = rows.map((a, i) => {
  let str = "",
    times = [],
    end = rows[i + 1]?.[0][0] ?? 85;
  for (let j = 0; j < a.length; j++) {
    let [t, v] = a[j],
      b = a[j + 1]?.[0][0] ?? end;
    let n = i === 0 && j === 0 ? 12 : 0;
    for (let k = 0; k < v.length; k++)
      times.push(t + (b - t) * 0.81 * Math.max(0, (k - n) / (v.length - n)));
    str += v;
  }
  let parts = [],
    x = 0;
  for (let m of str.matchAll(/"[^"]*"|[a-z]+|./g)) {
    let s = m[0],
      color = s.startsWith('"')
        ? "#ffa5b6"
        : /^(if|let|const|but|i|like|who)$/.test(s)
          ? "#ff798e"
          : /^(will|win|ever|echo|better)$/.test(s)
            ? "#ffd193"
            : /[a-z]/.test(s)
              ? "#ffe3ce"
              : "#d09ca6";
    parts.push({ s, x, color });
    x += s.length;
  }
  return { parts, times, start: a[0][0], end, str };
});

function state(t) {
  const i = Math.max(
      0,
      code.findLastIndex((r) => r.start <= t),
    ),
    r = code[i];
  const n = r.times.filter((x) => x <= t).length;
  let f = n;
  if (n && n < r.times.length)
    f += clamp((t - r.times[n - 1]) / (r.times[n] - r.times[n - 1]));
  return { i, r, n, f };
}

// Track the typing position and sweep back on each line break.
function camera(t) {
  let { i, r, f } = state(t),
    dt = t - r.start,
    remaining = r.end - t;
  let z =
    0.98 +
    0.07 * Math.sin(t * 2.1) +
    0.18 * ease((dt - 0.22) / 0.64) +
    0.17 * ease((0.56 - remaining) / 0.45);
  let x = 305 + 0.24 * f * cw;
  let y = i * h;
  if (i && dt < 0.33) {
    let p = 1 - ease(dt / 0.33);
    x += p * (305 + 0.24 * code[i - 1].str.length * cw - x);
    y -= p * h;
    z -= 0.23 * Math.sin((Math.PI * dt) / 0.33);
  }
  return {
    x,
    y,
    z: Math.min(z, 550 / (x + 95), 550 / Math.max(1, f * cw + 30 - x)),
  };
}
function init(c) {
  const g = c.getContext("2d");
  function frame(sec) {
    const t = 44 + sec,
      { i, n, r } = state(t),
      { x, y, z } = camera(t),
      dt = t - r.start,
      rem = r.end - t;
    g.save();
    g.scale(c.width / 1280, c.height / 720);
    g.drawImage(
      bg,
      -135 + 86 * Math.sin(sec * 0.24),
      -90 + 55 * Math.cos(sec * 0.28),
    );
    // Slow luminous dust behind the editor.
    for (let k = 1; k <= 85; k++) {
      const px = (k * 193.7 + 16 * Math.sin(sec * 0.37 + k)) % 1280;
      const py = (k * 331.3 + 720 - sec * (3 + (k % 8))) % 720;
      g.fillStyle =
        "rgba(255,198,172," + (0.19 + 0.14 * Math.sin(sec + k)) + ")";
      g.fillRect(px, py, 1 + (k % 3), 1 + (k % 3));
    }
    g.save();
    g.translate(640, 398 + 10 * Math.sin(t * 1.37));
    g.rotate(0.048 * Math.sin(t * 1.24) + 0.034 * Math.cos(t * 0.52));
    g.transform(z, 0, 0.04 * Math.cos(t), z, 0, 0);
    g.translate(-x, -y);
    g.font = font;
    g.textBaseline = "middle";
    for (let j = Math.max(0, i - 10); j <= i; j++) {
      let row = code[j],
        active = i === j,
        limit = active ? n : row.str.length,
        Y = j * h;
      g.save();
      g.translate(0, Y);
      if (active) {
        let grad = g.createLinearGradient(-92, 0, 930, 0);
        grad.addColorStop(0, "#ff8a9814");
        grad.addColorStop(1, "#ff8a9800");
        g.fillStyle = grad;
        g.fillRect(-92, -41, 1030, 82);
        g.fillStyle = "#ff798e";
        g.fillRect(-92, -41, 2, 82);
      }
      g.globalAlpha = active ? 1 : Math.max(0.04, 0.54 - 0.076 * (i - j));
      g.fillStyle = active ? "#efe0f5" : "#9993ab";
      g.font = "23px monospace";
      g.fillText(String(j + 1).padStart(2, "0"), -69, 0);
      g.font = font;
      for (let p of row.parts) {
        if (p.x >= limit) break;
        const s = p.s.slice(0, limit - p.x),
          X = p.x * cw;
        const hit =
          active && p.s.startsWith('"') && limit >= p.x + p.s.length - 1;
        g.fillStyle = hit ? "#fff0da" : p.color;
        if (hit) {
          g.shadowColor = "#ff668cae";
          g.shadowBlur = 21;
        }
        g.save();
        g.translate(X, 0);
        g.scale((s.length * cw) / g.measureText(s).width, 1);
        g.fillText(s, 0, 0);
        g.restore();
        if (hit) {
          let u = ease((t - row.times[p.x + p.s.length - 2]) / 0.18);
          let grad = g.createLinearGradient(X, 0, X + s.length * cw, 0);
          grad.addColorStop(0, "#f34679");
          grad.addColorStop(0.5, "#ff8e81");
          grad.addColorStop(1, "#ffda96");
          g.fillStyle = grad;
          g.shadowColor = "#ff739a";
          g.shadowBlur = 13;
          g.fillRect(X, 30, s.length * cw * u, 4);
        }
        g.shadowBlur = 0;
      }
      if (active) {
        g.fillStyle = "#ffd1c5";
        g.shadowColor = "#ff476d";
        g.shadowBlur = 20;
        g.globalAlpha = rem < 0.18 ? 0.48 : 1;
        g.fillRect(n * cw + 3, -23, 20, 46);
      }
      g.restore();
    }
    g.restore();
    if (sec < 2.35) {
      g.globalAlpha = 0.88 * (1 - ease((sec - 1.8) / 0.55));
      g.font = "26px monospace";
      g.textAlign = "center";
      g.fillStyle = "#fff";
      g.fillText("Fckn.G4b", 640, 65);
    }
    g.globalAlpha = ease((sec - 40.58) / 0.42);
    g.fillStyle = "#130910";
    g.fillRect(0, 0, 1280, 720);
    g.restore();
  }
  return frame;
}

const paint = init(document.querySelector("canvas"));
let origin = performance.now(),
  elapsed = 0,
  paused = false,
  handle;
function tick(now) {
  elapsed = Math.max(0, Math.min(41, (now - origin) / 1000));
  paint(elapsed);
  if (elapsed < 41) handle = requestAnimationFrame(tick);
}
function play(reset = false) {
  cancelAnimationFrame(handle);
  if (reset || elapsed >= 41) elapsed = 0;
  paused = false;
  origin = performance.now() - elapsed * 1000;
  handle = requestAnimationFrame(tick);
}
function toggle() {
  if (paused || elapsed >= 41) return play();
  paused = true;
  cancelAnimationFrame(handle);
}
document.addEventListener("click", toggle);
document.addEventListener("keydown", (event) => {
  if (event.repeat) return;
  if (event.code === "Space") {
    event.preventDefault();
    toggle();
  }
  if (event.code === "KeyR") play(true);
  if (event.code === "KeyF") {
    if (document.fullscreenElement) document.exitFullscreen();
    else document.documentElement.requestFullscreen();
  }
});
play();
