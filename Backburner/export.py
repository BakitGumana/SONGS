"""Offline 1080p60 render. Requires ffmpeg with libx264."""
from Backburner import *
import subprocess
screen=pg.Surface((W,H))
cmd=['ffmpeg','-v','error','-n','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr0','-r','60','-i','-','-an','-c:v','libx264','-threads','6','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','Still-Burning-V3.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for frame in range(2160):
        render(screen,frame/60)
        proc.stdin.write(screen.get_view('1'))
    proc.stdin.close()
    if proc.wait():raise SystemExit('Check FFmpeg and move any previous output first.')
