const rows = [
  [
    [37, 'let colors = "violet'],
    [37.6, "_blue"],
    [38.04, "_green"],
    [38.49, '_red";'],
  ],
  [
    [38.99, 'if ("to_keep_me'],
    [39.96, '_out") { '],
    [40.68, "i.win(); }"],
  ],
  [
    [41.54, 'there.is("things", { '],
    [42.67, 'i: "wanna'],
    [43.38, '_say_to_you" });'],
  ],
  [
    [45, "but(\"i'll_just"],
    [46.18, '_let_you_live");'],
  ],
  [
    [48.15, 'like.if("you'],
    [49, '_hold_me") {'],
  ],
  [
    [50.03, '  without("hurting'],
    [51.07, '_me");'],
  ],
  [
    [51.97, '  you.will("be'],
    [53.04, '_the_first");'],
  ],
  [[53.79, '  who.ever("did"); }']],
  [
    [55.32, 'there.is("things", { '],
    [56.49, 'i: "wanna'],
    [57.1, '_talk_about" });'],
  ],
  [
    [58.8, 'but.better("not'],
    [60.24, '_to_give");'],
  ],
  [
    [61.99, 'but.if("you'],
    [62.85, '_hold_me") {'],
  ],
  [
    [63.84, '  without("hurting'],
    [64.99, '_me");'],
  ],
  [
    [65.82, '  you.will("be'],
    [66.85, '_the_first");'],
  ],
  [[67.66, '  who.ever("did"); }']],
  [
    [69.51, 'echo("ah'],
    [70.42, "_ah"],
    [71.07, "_ah"],
    [71.84, '_ah");'],
  ],
  [
    [72.99, 'echo("ah'],
    [73.79, "_ah"],
    [74.34, '_ah...");'],
  ],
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
    end = rows[i + 1]?.[0][0] ?? 75;
  for (let j = 0; j < a.length; j++) {
    let [t, v] = a[j],
      b = a[j + 1]?.[0][0] ?? end;
    let n = i === 0 && j === 0 ? 14 : 0;
    for (let k = 0; k < v.length; k++)
      times.push(t + (b - t) * 0.81 * Math.max(0, (k - n) / (v.length - n)));
    str += v;
  }
  let parts = [],
    x = 0;
  for (let m of str.matchAll(/"[^"]*"|[a-z]+|./g)) {
    let s = m[0],
      color = s.startsWith('"')
        ? "#76f5d1"
        : /^(if|let|const|but|i|like|who)$/.test(s)
          ? "#b5a0ff"
          : /^(will|win|ever|echo|better)$/.test(s)
            ? "#84d6ff"
            : /[a-z]/.test(s)
              ? "#bce9ff"
              : "#89a1ca";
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
    const t = 37 + sec,
      { i, n, r } = state(t),
      { x, y, z } = camera(t),
      dt = t - r.start,
      rem = r.end - t;
    g.save();
    g.scale(c.width / 1280, c.height / 720);
    g.clearRect(0, 0, 1280, 720);
    // Slow luminous dust behind the editor.
    for (let k = 1; k <= 85; k++) {
      const px = (k * 193.7 + 16 * Math.sin(sec * 0.37 + k)) % 1280;
      const py = (k * 331.3 + 720 - sec * (3 + (k % 8))) % 720;
      g.fillStyle =
        "rgba(156,241,255," + (0.19 + 0.14 * Math.sin(sec + k)) + ")";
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
        grad.addColorStop(0, "#51fddb14");
        grad.addColorStop(1, "#51fddb00");
        g.fillStyle = grad;
        g.fillRect(-92, -41, 1030, 82);
        g.fillStyle = "#4effdb";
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
        g.fillStyle = hit ? "#e1ffed" : p.color;
        if (hit) {
          g.shadowColor = "#56ffd8ae";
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
          grad.addColorStop(0, "#9282ff");
          grad.addColorStop(0.5, "#39ddff");
          grad.addColorStop(1, "#8affcc");
          g.fillStyle = grad;
          g.shadowColor = "#38ffc8";
          g.shadowBlur = 13;
          g.fillRect(X, 30, s.length * cw * u, 4);
        }
        g.shadowBlur = 0;
      }
      if (active) {
        g.fillStyle = "#aaffde";
        g.shadowColor = "#16ffcc";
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
    g.globalAlpha = ease((sec - 37.58) / 0.42);
    g.fillStyle = "#040c1c";
    g.fillRect(0, 0, 1280, 720);
    g.restore();
  }
  return frame;
}

const canvas = document.querySelector("canvas");
const button = document.querySelector("button");
const draw = init(canvas);
const duration = 38;
const fps = 60;
let elapsed = 0;
let origin = 0;
let running = false;
let lastFrame = -1;
let requestId;

function update(now) {
  if (!running) return;
  elapsed = Math.min(duration, Math.max(0, (now - origin) / 1000));
  const frame = Math.floor(elapsed * fps + 0.01);
  if (frame !== lastFrame) {
    draw(elapsed);
    lastFrame = frame;
  }
  if (elapsed >= duration) pause();
  else requestId = requestAnimationFrame(update);
}

function pause() {
  running = false;
  cancelAnimationFrame(requestId);
  document.body.classList.remove("playing");
  button.textContent = elapsed >= duration ? "↻ Replay" : "▶ Resume";
  button.hidden = false;
}

function play(restart = false) {
  cancelAnimationFrame(requestId);
  if (restart || elapsed >= duration) {
    elapsed = 0;
    document
      .querySelector(".aurora")
      .getAnimations()
      .forEach((a) => (a.currentTime = 0));
  }
  lastFrame = -1;
  origin = performance.now() - elapsed * 1000;
  running = true;
  button.hidden = true;
  document.body.classList.add("playing");
  requestId = requestAnimationFrame(update);
}

function toggle() {
  running ? pause() : play();
}
button.onclick = canvas.onclick = toggle;
document.addEventListener("keydown", (event) => {
  if (event.repeat) return;
  if (event.code === "Space") {
    event.preventDefault();
    toggle();
  }
  if (event.code === "KeyR") play(true);
  if (event.code === "KeyF" && document.fullscreenEnabled) {
    if (document.fullscreenElement) document.exitFullscreen();
    else document.documentElement.requestFullscreen();
  }
});
draw(0);
