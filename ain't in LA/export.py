"""Offline, deterministic 60 fps render. Requires FFmpeg or imageio-ffmpeg."""
from KillTheStandard import *
import subprocess,shutil
def export():
    ffmpeg=shutil.which('ffmpeg')
    if not ffmpeg:
        import imageio_ffmpeg
        ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    options={'backend':'egl'} if sys.platform.startswith('linux') else {}
    ctx=gl.create_standalone_context(require=330,**options)
    film=Film(ctx)
    w,h=1920,1080
    fb=ctx.simple_framebuffer((w,h));fb.use()
    output=ROOT/'Kill-The-Standard-60fps.mp4'
    if output.exists():raise SystemExit('Move the previous MP4 before exporting again.')
    cmd=[ffmpeg,'-v','error','-n','-f','rawvideo','-s','1920x1080','-pix_fmt','rgb24','-r','60','-i','-','-vf','vflip','-an','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(output)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as process:
        for frame in range(3480):
            film.draw(frame/60,w,h)
            process.stdin.write(fb.read(components=3,alignment=1))
            if frame%60==0:print(frame//60,'/ 58',flush=True)
        process.stdin.close()
        if process.wait():raise SystemExit('FFmpeg could not finish the export.')
    print(output)
if __name__=='__main__':export()
