# Animated Song

This repo is made for **animated songs** - turning a track into a living, code-based
lyric visual. Every song lives in its own folder. Most are small, self-contained
web projects (HTML + CSS + JS, no dependencies, no build step); the newest three,
*Backburner*, *Kill the Standard* and *Eclipse*, are Python pieces (pygame + numpy,
with moderngl for GPU shaders).

You are welcome to **review the codebase for a better understanding** of how each
animation works - timing, camera motion, typography and effects are all written out
in plain, readable JavaScript or Python.

> **Note:** This is a long-running project I built over a long time. I moved it
> into this repository after my old GitHub account was suspended, so the commit
> history here starts fresh instead of showing the project's original history.
>
> This repository is a personal, non-commercial undertaking. It is maintained
> entirely in my free time and exists purely as a creative pastime — what began
> as a way to relieve boredom has remained exactly that. It is not affiliated
> with, sponsored by, or endorsed by any third party.

## Current songs

| Song | Folder |
|------|--------|
| Cinnamon Girl - Fckn.G4b | [`cinnamon girl/`](./cinnamon%20girl) |
| Mean It - Lauv & LANY | [`Mean-It-Rose/`](./Mean-It-Rose) |
| Backburner - NIKI | [`Backburner/`](./Backburner) |
| Kill the Standard - ADÉLA | [`ain't in LA/`](./ain%27t%20in%20LA) |
| Eclipse / The Fallen Seraph - Shotta's | [`SHOT/`](./SHOT) |
| Raindance - Dave & Tems | [`RAINDANCE/`](./RAINDANCE) |

## `cinnamon girl/`

![Cinnamon Girl - Fckn.G4b preview](./cinnamon%20girl.png)

- **`index.html`** - entry point. Holds the 16:9 stage, the aurora background layer,
  the `<canvas>` the lyrics are drawn on, and the play button.
- **`cinnamon.css`** - layout and mood: the fullscreen dark stage, the drifting aurora
  gradient, and the glowing play button. The `.playing` class toggles animation states.
- **`cinnamon.js`** - the whole animation engine:
  - `rows` - the lyrics written as fake code, split into fragments with a timestamp
    (in seconds) for when each fragment appears.
  - `state(t)` - figures out which line is active and how many characters have been
    "typed" at time `t`.
  - `camera(t)` - smooth zoom/pan so the view follows the currently typed line.
  - `init(c) → frame(sec)` - the renderer: luminous dust particles, syntax
    highlighting, glow on completed strings, cursor block, and fade in/out.
  - Bottom section - playback loop with a 60 fps frame limiter, plus controls.

### Controls

| Input | Action |
|-------|--------|
| Click canvas / button | Play / pause / resume |
| `Space` | Toggle play/pause |
| `R` | Restart from the beginning |
| `F` | Toggle fullscreen |

## `Mean-It-Rose/`

![Mean It - Lauv & LANY preview](./Make%20It.png)

A rose-toned sibling of the Cinnamon Girl editor: the lyrics of *Mean It*
(Lauv & LANY) type themselves out as code over a drifting warm gradient.

- **`index.html`** - entry point with the letterboxed 16:9 canvas.
- **`mean-it.css`** - the dark backdrop and centered, scaled canvas.
- **`mean-it.js`** -
  - `rows` - lyric fragments written as fake code, each with the timestamp
    (in seconds, 44s–85s of the track) when it appears.
  - `state(t)` / `camera(t)` - which line is active, how many characters have
    been typed, and the zoom/pan that follows the typing position.
  - `init(c) → frame(sec)` - the renderer: a drifting rose gradient backdrop,
    luminous dust, syntax highlighting, glow on completed strings, and the
    blinking block cursor.
- **Controls** - click or `Space` to pause/resume, `R` to restart,
  `F` for fullscreen.

## `Backburner/`

![Backburner - NIKI preview](./backburner.png)

The first Python piece in the repo: a 36-second, silent **pygame + numpy**
render of *Still Burning | Backburner* (NIKI) - a flower of monospace glyphs
that blooms, burns along its rim, and blasts apart in a shockwave of embers,
composed under a GPU bloom pass. Line the start up with **01:05** of the track
and it ends at **01:41**. Edit the `lines` cues in `Backburner.py` to re-time
the lyrics.

- **`Backburner.py`** - the whole animation:
  - `lines` - the lyric cues, timed relative to the 65-second cut point.
  - `render(s, t)` - petals, stem, embers, ash, debris and captions, all
    drawn as monospace glyphs onto one surface.
  - `stage(s, t)` - beat-driven fog and ember light, sampled from
    **`pulse.txt`**.
  - `Display` - a moderngl shader that adds the bloom and composites each
    frame; falls back to a plain pygame display without OpenGL 3.3.
- **`export.py`** - offline 1080p60 render straight to `Still-Burning-V3.mp4`
  (needs ffmpeg with libx264 on PATH).
- **Controls** - starts fullscreen: `Space` pauses, `R` restarts,
  `Esc` closes.

Run it (Python 3.12+ recommended):

```sh
py -m pip install -r "Backburner/requirements.txt"
py "Backburner/Backburner.py"
```

## `ain't in LA/`

![Kill the Standard - ADÉLA preview](./Ain't%20in%20La.png)

The second Python piece: a 58-second **pygame + numpy + moderngl** render of
*Kill the Standard* (ADÉLA), built around a rigid ASCII sculpture with sculpted
depth - the face and skull sampled from `portraits.png`, with butterflies, a
crown, stars and fragments generated in code and lit through two GLSL shaders
(`stage.glsl`, `points.glsl`). Line the start up with **00:55** of the track and
it ends at **01:53**.

- **`KillTheStandard.py`** - the animation: the ASCII sculpture, the shader
  stages, the lyric layouts, and the `--window` / `--music` switches.
- **`cues.py`** - the vocal cues on the original song clock, each tagged with
  its display layout (`decode`, `sign`, `race`, `break`, `chrome`, `curve`,
  `hit`, `slide`, `shards`, `escape`).
- **`signature.py`** - where and when the recurring `Fckn.g4b` watermark appears.
- **`beat.txt`** - extracted bass, midrange and high levels that drive the beat
  sync.
- **`export.py`** - offline 1080p60 render to `Kill-The-Standard-60fps.mp4`
  (3480 frames, encoded through imageio-ffmpeg).
- **`fonts/`** - the four bundled typefaces, each under the SIL Open Font
  License with its license text included in the folder.
- **Controls** - `R` replays · `Space` pauses/resumes · `F` toggles fullscreen ·
  `Esc` exits. Holds on black at the end.
- **Music sync** - `--music` plays `sync.ogg` and uses its position as the clock.
  The clip is not distributed in this repo; drop your own 00:55–01:53 excerpt in
  the folder to use it.

Run it (Python 3.12+ recommended):

```sh
py -m pip install -r "ain't in LA/requirements.txt"
py "ain't in LA/KillTheStandard.py"
# windowed preview: py "ain't in LA/KillTheStandard.py" --window
```

## `SHOT/`

![Eclipse - The Fallen Seraph preview](./SHOT.png)

The biggest Python piece so far: a 72-second, 13-scene **pygame + numpy + moderngl**
render of *Eclipse / The Fallen Seraph* (Shotta's, Season 25). A winged figure
of three depth-layered glyph sculptures (standing, kneeling, falling) sampled
from `assets/angel.png` moves through Awakening, Ascension, Temptation,
Corruption, Betrayal, The Fall, Descent, Impact, Abandonment, Divine
Intervention, Resurrection, Final Ascension and End. Runs on the original song
clock from **00:14** to **01:26**.

- **`FallenAngel.py`** - the animation: compositing, lyric layouts, controls,
  watermark, and the `--music` / `--window` switches.
- **`model.py`** - builds the glyph reliefs, hoods, wings and robes from
  `assets/angel.png`.
- **`cues.py`** - vocal cue lines on the song clock, grouped by composition
  (`royal`, `spiral`, `strike`, `glass`, `call`, `gold`, `echo`, `numbers`,
  `title`, `split`, `rattle`, `ashes`).
- **`shaders/`** - `cathedral.frag` (cathedral, crimson light, broken eclipse
  and landing ripple), `wings.vert` (character motion, folding, descent and
  floor reflection) and `dust.vert` (dust, breaking glass, feathers, fragments
  and chains).
- **`assets/beat.txt`** - bass, midrange and treble levels at 20 samples per
  second that drive the beat sync.
- **`fonts/`** - DM Mono, Oswald and Playfair Display, each under the SIL Open
  Font License with its license text in the folder.
- **`export.py`** - offline 1080p60 MP4 export (4320 frames) to
  `Eclipse-V9-1080p[-Music].mp4`; add `--preview` for a 960x540 copy.
- **Controls** - `R` restarts · `Space` pauses · `F` toggles fullscreen ·
  `M` mutes in music mode · `Esc` exits. Holds on black at the end.
- **Music sync** - `--music` plays `sync.ogg` and follows its playback clock.
  The clip is not distributed in this repo; drop your own 00:14–01:26 excerpt in
  the folder to use it.

Run it (Python 3.12+ recommended):

```sh
py -m pip install -r "SHOT/requirements.txt"
py "SHOT/FallenAngel.py"
# with your own clip: py "SHOT/FallenAngel.py" --music
# windowed preview: py "SHOT/FallenAngel.py" --window
```

## `RAINDANCE/`

![Raindance - Dave & Tems preview](./Raindance.png)

A return to the browser: a 44-second editor lyric piece for *Raindance*
(Dave & Tems), timed relative to the **02:15** cut (the on-screen clock runs
02:15 to 02:59). The lyrics are written as TypeScript (`rain.ts`) and typed out
through the vocal accents inside a rainy IDE - file tabs, explorer, minimap,
suggestion popup and terminal log included - while slanted rain and
lens-refracting drops slide down the glass. The palette shifts from ice blue
through amber to lavender across the three movements (`takeYouBack`, `theWay`,
`iLoveYou`).

- **`index.html`** - entry point. The page shell, a 1080x1920 portrait `<canvas>`
  and the bundled DM Mono `@font-face`, plus the playback loop and input
  handling.
- **`raindance.js`** - the animation engine:
  - `score` - each lyric line with its timestamp, text and per-word vocal
    accent times; the four-line `me.andYou` refrain is generated in a loop.
  - `count(row, age)` - how many characters of the current line have been typed
    at time `t`, eased between word stops.
  - `paint(c, t, W, H)` - the renderer: the IDE frame (tabs, explorer, minimap,
    code editor, suggestion popup, terminal), syntax colors, cursor, slanted
    rain, lens-refracting drops, margin accents, the bottom waveform and the
    timecode.
  - `wide` - repaints the same scene to a landscape canvas when rotated.
- **`pulse.js`** - the sampled `bass` curve (880 values, 20 per second) that
  drives the beat pulse.
- **`DMMono_400Regular.ttf`** - bundled DM Mono, with `dm-mono-OFL.txt` (SIL
  Open Font License).
- **Controls** - click or `Space` pauses/resumes · `R` restarts · `L` rotates
  between portrait and landscape · `F` toggles fullscreen · `←` / `→` scrub
  one second.

Run it: no install needed - just open `RAINDANCE/index.html` in a browser, or
serve it locally:

```sh
npx serve RAINDANCE
```

## Running a song

The web songs need no install - just open a song's `index.html` in a browser,
or serve it locally:

```sh
npx serve "cinnamon girl"
```

The Python pieces install their own requirements first, as shown in their
sections above.

## Contributing a new song

1. Create a new folder named after the song.
2. Copy the structure from an existing song and adapt the `rows` timing data
   to the new track's lyrics.
3. Tune the palette, camera motion and effects in the CSS/JS to match the mood.

## License

- **Code** in this repository is released under the [MIT License](./LICENSE).
- **Bundled fonts** in `ain't in LA/fonts/`, `SHOT/fonts/` and `RAINDANCE/` are
  under the SIL Open Font License 1.1 - each font ships with its own license
  file in its folder.
- **Songs and lyrics** belong to their respective artists. No song audio is
  distributed in this repository.
