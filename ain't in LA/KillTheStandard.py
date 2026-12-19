"""KILL THE STANDARD  /  ADÉLA  /  55–113 seconds
R replay | Space pause | Esc exit | F fullscreen
"""
import os,sys,time,math
from math import sin,cos,pi,exp
from pathlib import Path
os.environ['PYGAME_HIDE_SUPPORT_PROMPT']='1'
import numpy as np
import pygame as pg
import moderngl as gl
from signature import NAME,signature
from cues import score,entries
ROOT=Path(__file__).resolve().parent
pg.font.init()
rng=np.random.default_rng(731)
beat=np.loadtxt(ROOT/'beat.txt')
beat=np.column_stack([np.convolve(np.repeat(v,3),np.hanning(13)/6,'same') for v in beat.T])
def font(name,size):
    return pg.font.Font(str(next((ROOT/'fonts').glob(name+'*.ttf'))),size)
def ease(v):
    v=min(1,max(0,v))
    return v*v*(3-2*v)

def sculpture():
    art=pg.surfarray.array3d(pg.image.load(str(ROOT/'portraits.png'))).astype(float)
    parts=[]
    def add(k,x,y,z,value,side=None):
        a=rng.random((len(x),8))
        a[:,0],a[:,1],a[:,2],a[:,3],a[:,4]=x,y,z,value,k
        if side is not None:a[:,7]=side
        parts.append(a)
    for k in (0,1):
        # Recover local ink density. The portrait is projected onto a curved relief.
        lum=art[1024*k:1024*k+512,:820,:].mean(2)
        if k:lum[art[1024:,:820,0]>art[1024:,:820,1]*1.5+20]=0
        lum=lum.reshape(128,4,164,5).mean((1,3))
        i,j=np.where(lum>13)
        x=(i-64)*4.5;y=(j-84)*5.68
        # Rigid ellipsoidal cranium, with fixed cheekbones, brow, nasal bridge
        # and chin. All points rotate together about the center of the skull.
        def bump(cx,cy,rx,ry):
            return np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
        z=258*np.sqrt(np.maximum(.002,1-(x/296)**2-((y+32)/416)**2))
        if k==0:
            z+=39*bump(7,-4,35,89)+34*bump(7,20,38,33)+24*bump(12,173,80,54)
            z+=18*bump(10,96,83,39)
            for side in [-1,1]:
                z+=22*bump(side*118,5,70,54)-26*bump(side*94,-61,58,31)+19*bump(side*104,-105,91,29)
        else:
            z+=38*bump(-126,60,82,96)-26*bump(-37,-11,76,53)
        # Sort fixed surface samples from far to near, with a dark rear shell.
        strength=np.clip(lum[i,j]/153,.09,1)
        rear=(abs(x)>184)&(y<205)&(z<175)
        add(k,x[rear],y[rear],-z[rear]*.74,strength[rear]*.32)
        order=np.argsort(z)
        add(k,x[order],y[order],z[order],strength[order])
    # Papilio wing outline with radial veins, marginal spots and swallowtails.
    for side in [0,1]:
        for sign in [-1,1]:
            x,y=np.mgrid[0:206:4,-167:179:5]
            a=np.arctan2(y,x+1);r=np.hypot(x,y)
            R=196*np.exp(-((a+.68)/.72)**2)+129*np.exp(-((a-.63)/.56)**2)+46*np.exp(-((a-1.1)/.1)**2)
            f=r/R
            v=np.where((f>.89)|(abs(np.sin(13*a+f))<.16),1.,.22+.12*np.sin(11*f))
            v=np.where((f>.58)&(f<.78)&(np.cos(19*a)>.25),.89,v)
            mask=(f<1)&((f>.18)|(x<10))
            add(2,x[mask]*sign,y[mask],15*sin(side)+22*f[mask],v[mask],side)
    add(3,np.zeros(2100),0,0,rng.random(2100))
    for j in [0,.5,1]:add(4,np.zeros(800),0,0,.73,j) if False else None
    for j in [0,.5,1]:
        add(4,np.zeros(850),0,0,.86)
        parts[-1][:,5]=np.arange(850)/850
        parts[-1][:,6]=j
    # Floating crown
    x,y=np.mgrid[-162:163:4,-95:55:4]
    edge=-74+77*np.abs(np.sin(x*pi/79))+.12*np.abs(x)
    keep=((y>edge)&(y<38)&((y<edge+9)|(y>24)|(abs(np.sin(x*.12+y*.09))<.26)))
    add(5,x[keep],y[keep],25*np.cos(x[keep]/102),np.where(y[keep]>30,.5,1.))
    x,y=np.mgrid[-475:476:5,-475:476:6]
    keep=(np.sqrt(abs(x))+np.sqrt(abs(y)))<21.8
    add(6,x[keep],y[keep],0,np.where(x[keep]*y[keep]>0,.92,.54))
    for j in range(15):
        x,y=np.mgrid[-54:55:5,-54:55:5]
        m=np.sqrt(abs(x))+np.sqrt(abs(y))<7.6
        add(7,x[m],y[m],0,.96)
        parts[-1][:,5:7]=rng.random(2)
    # Faceted pieces of mirror and separate falling feather barbs
    for j in range(68):
        a,b=np.mgrid[-1:1:13j,0:1:14j]
        add(8,(a*(1-b)*22).ravel(),((b-.45)*85).ravel(),0,np.where(a<0,.77,.28).ravel())
        parts[-1][:,5:8]=rng.random(3)
    for j in range(22):
        x,y=np.mgrid[-1:1:11j,0:1:23j]
        add(9,(x*18*np.sin(y*pi)+22*y*y).ravel(),(y*119-60-abs(x)*13).ravel(),0,(.92-.48*abs(x)).ravel())
        parts[-1][:,5:8]=rng.random(3)
    return np.vstack(parts).astype('f4')

# Each row gives the phrase, style, center, width, tilt, and entrance time.
# B = Bodoni, I = italic, X = condensed, M = mono. Lowercase draws behind.
layouts=[
[('at home','I',960,747,725,-6,0)],
[('MAYBE','x',960,350,1580,0,0),('Tonight','I',1090,784,1050,-11,.24)],
[('WE','X',363,302,433,0,0),('DON’T','B',388,534,570,0,.14),('GOTTA','X',1530,630,543,6,.37)],
[('RUN','x',950,450,1440,0,0),('AWAY','X',1200,775,1020,-7,.31)],
[('IT’S','B',350,253,379,0,0),('ALL A','x',1515,333,552,0,.17),('ALL A','x',1515,537,552,0,.22),('LIE','X',949,680,684,-9,.38)],
[('THE','M',382,137,220,0,0),('BADDEST','x',959,399,1680,0,.06),('Ladies','I',1195,801,930,-6,.3)],
[('AIN’T IN','B',449,280,660,-9,0),('LA','X',1450,580,590,4,.25)],
[('Enjoy','I',487,257,662,-12,0),('THE','M',1553,315,320,90,.15),('RIDE','X',1076,733,1090,-8,.36)],
[('I KNOW','X',415,304,590,-4,0),('that you','I',1470,702,637,6,.25)],
[('MIGHT','B',457,547,657,-7,0),('WANNA','X',1430,513,737,6,.23)],
[('ESCAPE','X',960,598,1560,0,0)],
]
layouts.extend(layouts[4:7])
for i,(at,msg,mode) in enumerate(score[len(layouts):-1],len(layouts)):
    words=msg.split()
    if mode=='hit':
        if len(words)<2:
            layouts.append([(msg,'x',960,353,1250,0,0),(msg,'X',962,782,650,(-1)**i*7,.08)])
        else:
            layouts.append([(' '.join(words[:-1]),'M',405,245,545,-5,0),(words[-1],'X',1380,690,690,5,.23)])
    else:
        n=max(1,len(words)//2)
        layouts.append([(' '.join(words[:n]),'B',461,236,735,-5,0),(' '.join(words[n:]).title().replace('’R','’r'),'I',1340,787,855,-9,.21)])

FULL="""#version 330
out vec2 uv;
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p*2.-1.;gl_Position=vec4(uv,0,1);}"""
POINT="""#version 330
uniform sampler2D glyph;
in vec4 ink;flat in float slot;out vec4 color;
void main(){float mask=texture(glyph,vec2((slot+gl_PointCoord.x)/16.,gl_PointCoord.y)).r;
color=vec4(ink.rgb,mask*ink.a);}"""
TYPEV="""#version 330
in vec4 xyuv;in vec4 tint;out vec2 tex;out vec4 col;
void main(){gl_Position=vec4(xyuv.x/960.-1.,1.-xyuv.y/540.,0,1);tex=xyuv.zw;col=tint;}"""
TYPEF="""#version 330
in vec2 tex;in vec4 col;uniform sampler2D fonts;uniform float sec;out vec4 color;
void main(){
 float s=texture(fonts,tex).r;
 float l=clamp(1.-abs(fract(gl_FragCoord.y*.0013-sec*.46+gl_FragCoord.x*.00018)-.5)*12.,0.,1.);
 color=vec4(col.rgb*(.88+l*.32),s*col.a);
}"""
def atlas(ctx):
    surf=pg.Surface((2048,2048))
    book={}
    x=y=3
    for key,name in [('B','Bodoni'),('I','Cormorant'),('X','Bebas'),('M','DMMono')]:
        face=font(name,106)
        chars=sorted(set(''.join(a[0] for row in layouts for a in row)+NAME+'#?*&+%'))
        for c in chars:
            img=face.render(c,True,'white')
            rect=img.get_bounding_rect()
            w,h=rect.size
            if x+w+6>2048:x=3;y+=144
            assert y+h<2048
            surf.blit(img,(x,y),rect)
            book[key,c]=(face.size(c)[0],rect.left,rect.top-face.get_ascent(),w,h,x/2048,y/2048)
            x+=w+6
    buf=pg.surfarray.array3d(surf)[:,:,0].T.copy()
    tex=ctx.texture((2048,2048),1,buf)
    tex.build_mipmaps()
    return book,tex

class Film:
    def __init__(self,ctx):
        self.ctx=ctx
        self.stage=ctx.program(vertex_shader=FULL,fragment_shader=(ROOT/'stage.glsl').read_text())
        self.stagevao=ctx.vertex_array(self.stage,[])
        self.points=ctx.program(vertex_shader=(ROOT/'points.glsl').read_text(),fragment_shader=POINT)
        cloud=sculpture()
        self.cloud=ctx.vertex_array(self.points,[(ctx.buffer(cloud),'4f 4f','loc','info')])
        self.matte=ctx.program(vertex_shader=FULL,fragment_shader="""#version 330
        in vec2 uv;uniform float t;out vec4 color;
        void main(){
         vec2 p=uv-vec2(.026*sin(.61*t),-.039*sin(.89*t));
         float d=length(p*vec2(3.2,1.53));
         float alpha=(1.-smoothstep(.73,1.18,d))*smoothstep(2.5,4.6,t)*(1.-smoothstep(52.,53.8,t));
         color=vec4(.006,.004,.009,.96*alpha);
        }""")
        self.mask=ctx.vertex_array(self.matte,[])
        self.ty=ctx.program(vertex_shader=TYPEV,fragment_shader=TYPEF)
        self.book,self.fonttex=atlas(ctx)
        self.buf=ctx.buffer(reserve=1024*6*32,dynamic=True)
        self.typevao=ctx.vertex_array(self.ty,[(self.buf,'4f 4f','xyuv','tint')])
        mono=font('DMMono',22)
        surf=pg.Surface((384,24))
        for j,c in enumerate(' .:;-=+*/X%MW#@8'):
            a=mono.render(c,True,'white')
            surf.blit(a,a.get_rect(center=(12+j*24,12)))
        self.glyph=ctx.texture((384,24),1,pg.surfarray.array3d(surf)[:,:,0].T.copy())
        self.glyph.build_mipmaps()
        ctx.enable(gl.BLEND|gl.PROGRAM_POINT_SIZE)
        ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA

    def phrase(self,vertices,row,p,i,t,accent):
        msg,key,cx,cy,width,deg,delay=row
        style=key.upper()
        q=(p-delay)/(1-delay)
        seconds=score[i+1][0]-score[i][0] if i>=0 else 1
        phase=(p-delay)*seconds
        duration=min(.165,seconds*(1-delay)*.32)
        if q<=0:return
        book=self.book
        hitline=14<=i<29 and style=='X' and len(msg)<=3
        total=sum(book[style,c][0] for c in msg)
        scale=min(width/total,4.95 if hitline else 6.55 if style=='X' else 3.72)
        pen=-total*.5
        exit=ease(1-(1-p)*seconds/min(.16,seconds*.21))
        bass,mid,hat=accent
        hit=14<=i<29
        tint=(1.,.045,.185) if msg in ('LIE','LA','RUN','RIDE') or hit and style=='X' and i%2 else (.98,.955,.97)
        for j,c in enumerate(msg):
            advance,left,top,w,h,u,v=book[style,c]
            f=j/max(len(msg)-1,1)
            rise=ease((phase-f*duration*.34)/(duration*.66))
            size=scale*(1+.035*mid+.017*sin(5*t+f))
            x=cx;y=cy
            angle=deg*pi/180+.024*sin(t*3)
            alpha=rise*(1-exit)
            if i==-1:
                alpha=signature(t)[2]
                size=scale;angle=0
            elif hit:
                size*=1+.11*bass+.29*(1-rise)
                y+=13*hat*sin(t*39)
                angle+=.09*exit
            elif i==0 or i>=34:
                x+=(1-rise)*330*sin(j*7.2)+exit*355*cos(2*j)
                y+=(1-rise)*380*cos(j*6.98)-exit*430*sin(j+.6)
                angle+=1.32*(1-rise+exit)*sin(j)
            elif msg in ('Tonight','Enjoy','AIN’T IN'):
                y+=58*sin(pi*(f+.18*q))
                angle+=.22*cos(f*pi)
                x+=exit*210
            elif msg in ('LIE','LA','ESCAPE'):
                size*=1+.36*(1-rise)+.38*exit
                y+=exit*310*cos(5*j)
                angle+=exit*sin(j*6.8)
            elif msg=='GOTTA':y-=780*(1-rise)
            else:
                x+=(1 if cx>960 else -1)*(425*(1-rise)+280*exit)
                y+=14*sin(f*4+t*3)
            if w and alpha>.001:
                dx=(pen+left)*size;dy=(top+34)*size
                co,si=cos(angle),sin(angle)
                for offset,factor in ([(14,.21),(7,.32),(0,1.)] if hit or msg=='ESCAPE' else [(4,.72),(0,1.)]):
                    rgb=tint if not offset else ((.68,.02,.09) if hit else (.002,.002,.01))
                    for a,b in [(0,0),(0,1),(1,1),(0,0),(1,1),(1,0)]:
                        X=dx+a*w*size;Y=dy+b*h*size
                        vertices.append((x+X*co-Y*si+offset,y+X*si+Y*co+offset,u+a*w/2048,v+b*h/2048,*rgb,alpha*factor))
            pen+=advance

    def draw(self,t,w,h):
        ctx=self.ctx
        ctx.clear()
        ratio=min(w/1920,h/1080)
        a,b=int(1920*ratio),int(1080*ratio)
        ctx.viewport=((w-a)//2,(h-b)//2,a,b)
        levels=beat[min(int(t*60),3479)]
        self.stage['clock4'].value=self.points['clock4'].value=(t,*levels)
        self.points['pixels'].value=ratio
        self.ty['sec'].value=t
        self.stagevao.render(vertices=3)
        t=min(57.999,t+.065)
        i=max(k for k,row in enumerate(score[:-1]) if row[0]<=t+55)
        p=(t+55-score[i][0])/(score[i+1][0]-score[i][0])
        for back in (True,False):
            verts=[]
            for line,row in enumerate(layouts[i]):
                stamps=entries[i]
                onset=stamps[min(line,len(stamps)-1)]
                delay=(onset-score[i][0])/(score[i+1][0]-score[i][0])
                row=(*row[:-1],delay)
                if row[1].islower()==back:self.phrase(verts,row,p,i,t,levels)
            if not back:
                mark=signature(t)
                if mark:
                    x,y,_=mark
                    self.phrase(verts,(NAME,'M',x,y,213,0,0),1,-1,t,levels)
            if verts:
                self.fonttex.use()
                self.buf.write(np.array(verts,'f4'))
                self.typevao.render(vertices=len(verts))
            if back:
                self.matte['t'].value=t
                self.mask.render(vertices=3)
                self.glyph.use()
                self.cloud.render(mode=gl.POINTS)
def run():
    pg.display.init()
    fullscreen='--window' not in sys.argv
    pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION,3)
    pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION,3)
    pg.display.gl_set_attribute(pg.GL_CONTEXT_PROFILE_MASK,pg.GL_CONTEXT_PROFILE_CORE)
    def open_screen():
        pg.display.set_mode((0,0) if fullscreen else (1280,720),pg.OPENGL|pg.DOUBLEBUF|(pg.FULLSCREEN if fullscreen else 0))
        pg.display.set_caption("Kill the Standard / ADÉLA")
        pg.mouse.set_visible(False)
        return Film(gl.create_context(require=330))
    film=open_screen()
    film.draw(0,*pg.display.get_window_size())
    pg.display.flip()
    music='--music' in sys.argv
    if music:
        pg.mixer.init(48000,buffer=512)
        pg.mixer.music.load(str(ROOT/'sync.ogg'))
        pg.mixer.music.play()
    clock=pg.time.Clock()
    t=0; paused=False
    last=time.perf_counter()
    while True:
        clock.tick(60)
        now=time.perf_counter()
        if not paused:
            audio_ms=pg.mixer.music.get_pos() if music else -1
            t=min(58,audio_ms/1000 if audio_ms>=0 else t+now-last)
        last=now
        for event in pg.event.get():
            if event.type==pg.QUIT:return
            if event.type==pg.KEYDOWN:
                if event.key==pg.K_ESCAPE:return
                if event.key==pg.K_r:
                    t,paused=0,False
                    if music:pg.mixer.music.play()
                if event.key==pg.K_SPACE:
                    paused=not paused
                    if music:
                        if paused:pg.mixer.music.pause()
                        else:pg.mixer.music.unpause()
                if event.key==pg.K_f:
                    fullscreen=not fullscreen
                    film=open_screen()
                    last=time.perf_counter()
        film.draw(t,*pg.display.get_window_size())
        pg.display.flip()
        if t>=58:paused=True
if __name__=='__main__':
    try:run()
    finally:pg.quit()
