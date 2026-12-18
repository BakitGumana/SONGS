# Animated Song

This repo is made for **animated songs** - turning a track into a living, code-based
lyric visual. Every song lives in its own folder, and each one is a small, self-contained
web project (HTML + CSS + JS, no dependencies, no build step).

You are welcome to **review the codebase for a better understanding** of how each
animation works - timing, camera motion, typography and effects are all written out
in plain, readable JavaScript.

## Current songs

| Song | Folder |
|------|--------|
| Cinnamon Girl - Fckn.G4b | [`cinnamon girl/`](./cinnamon%20girl) |

## How it works (`cinnamon girl/`)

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

## Controls

| Input | Action |
|-------|--------|
| Click canvas / button | Play / pause / resume |
| `Space` | Toggle play/pause |
| `R` | Restart from the beginning |
| `F` | Toggle fullscreen |

## Running a song

No install needed - just open the folder's `index.html` in a browser,
or serve it locally:

```sh
npx serve "cinnamon girl"
```

## Contributing a new song

1. Create a new folder named after the song.
2. Copy the structure from an existing song and adapt the `rows` timing data
   to the new track's lyrics.
3. Tune the palette, camera motion and effects in the CSS/JS to match the mood.
