STILL BURNING   /   BACKBURNER   /   V3
Standalone fullscreen animation. Keep pulse.txt beside Backburner.py.
Open the extracted folder in VS Code and run in Terminal (Python 3.12 recommended)

py -m pip install -r requirements.txt
py Backburner.py

R restarts. Space pauses or resumes. Esc exits. The last frame stays black.
The animation runs for 36 seconds. Sync the first video frame to 01:05
of your song. No audio is included. pulse.txt contains bass intensity data.
Pygame and NumPy generate the rose, type and particles. ModernGL adds a
subtle glow in fullscreen. The Pygame fallback and the offline MP4 omit that
extra display effect. Live frame rate depends on your system.
Optional offline export requires FFmpeg on PATH with libx264.
Run py export.py from this folder. Move any existing Still-Burning-V3.mp4
before exporting. No need to export if you already downloaded the MP4.
