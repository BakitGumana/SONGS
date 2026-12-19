"""Render a silent 1080p60 film, or add --music to include the synchronized clip."""
from FallenAngel import *
import subprocess,shutil
def export():
    ffmpeg=shutil.which('ffmpeg')
    if not ffmpeg:
        import imageio_ffmpeg
        ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    ctx=gl.create_standalone_context(require=330,**({'backend':'egl'} if sys.platform.startswith('linux') else {}))
    film=Film(ctx)
    preview='--preview' in sys.argv
    music='--music' in sys.argv and (ROOT/'sync.ogg').is_file()
    w,h=(960,540) if preview else (1920,1080)
    fb=ctx.simple_framebuffer((w,h));fb.use()
    name='Eclipse-V9'+('-Preview' if preview else '-1080p')+('-Music' if music else '')+'.mp4'
    cmd=[ffmpeg,'-v','error','-n','-f','rawvideo','-s',f'{w}x{h}','-pix_fmt','rgb24','-r','60','-i','-']
    if music:cmd+=['-i',str(ROOT/'sync.ogg'),'-c:a','aac','-b:a','224k']
    cmd+=['-vf','vflip','-c:v','libx264','-threads','3','-preset','veryfast','-crf','20','-maxrate','16M','-bufsize','24M','-pix_fmt','yuv420p','-movflags','+faststart',str(ROOT/name)]
    if (ROOT/name).exists():sys.exit('Move the previous export first: '+name)
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for frame in range(4320):
            film.draw(frame/60,w,h)
            p.stdin.write(fb.read())
            if frame%120==0:print(frame//60,'/ 72 seconds',flush=True)
        p.stdin.close()
        if p.wait():sys.exit('FFmpeg could not finish the export')
    print(name)
if __name__=='__main__':export()
