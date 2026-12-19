KILL THE STANDARD   /   ADÉLA   /   Fckn.g4b
58 seconds • 00:55–01:53 • optional audio playback

Extract the entire ZIP. In VS Code, open this folder and choose Terminal > New Terminal.
Python 3.12 on Windows and an OpenGL 3.3 graphics driver are recommended.

Install once
py -m pip install -r requirements.txt

When recording, leave VS Code visible for a few seconds, then run
py KillTheStandard.py

Keep recording until the animation appears. The editor intro can be added later.
For a windowed preview, run py KillTheStandard.py --window

R   Replay       Space   Pause or resume       F   Fullscreen       Esc   Exit

Playback follows the elapsed time and targets 60 fps. It holds on black at the end.
For playback synchronized to the uploaded 55–113s clip run
py KillTheStandard.py --music

The standard launch and offline export remain silent. The audio-enabled mode
uses the music playback position as its clock. Use wired speakers or headphones
when checking timing to minimize Bluetooth delay.
beat.txt stores the extracted bass, midrange and high frequency levels.
cues.py has timing on the original song clock. Edit layouts in KillTheStandard.py
to change the displayed words, positions, type styles and movement.

Optional 1080p60 MP4 export
py export.py

This creates Kill-The-Standard-60fps.mp4 in the same folder. Each of the 3480
frames renders individually. A slow render will not slow the finished video.
Keep all shaders, fonts, portrait reference and timing files together.
The face and skull use a rigid ASCII portrait with sculpted depth sampled from the original concept
sheet. The butterflies, crown, stars and fragments are generated in code.
Fonts are bundled with their licenses in fonts.
signature.py sets the recurring watermark positions and fade times.
