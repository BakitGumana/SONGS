"""ECLIPSE V9   /   Season 25     14.000 — 86.000
F fullscreen   R restart   Space pause   Escape quit
"""
import sys,time,os
from pathlib import Path
from math import sin,cos,pi
os.environ['PYGAME_HIDE_SUPPORT_PROMPT']='1'
import numpy as np
import pygame as pg
import moderngl as gl
from cues import lines
from model import geometry
pg.font.init()
ROOT=Path(__file__).resolve().parent
NAME='Fckn.g4b'
beat=np.loadtxt(ROOT/'assets'/'beat.txt')
beat=np.column_stack([np.convolve(np.repeat(v,3),np.hanning(11)/5,'same') for v in beat.T])
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def font(name,size):
    return pg.font.Font(str(next((ROOT/'fonts').glob(name.rstrip('.')+('.ttf' if name.endswith('.') else '*.ttf')))),size)
FULL="""#version 330
out vec2 uv;
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p*2.-1.;gl_Position=vec4(uv,0,1);}"""
POINT="""#version 330
uniform sampler2D glyph;
in vec3 ink;flat in float slot;out vec4 color;
void main(){float mask=texture(glyph,vec2((slot+gl_PointCoord.x)/16.,gl_PointCoord.y)).r;
if(slot<0.){color=vec4(0.,0.,0.,1.);return;}if(mask<.10)discard;color=vec4(ink.rgb,clamp(mask*1.55,0.,1.));}"""
TYPEV="""#version 330
in vec4 xyuv;in vec4 tint;out vec2 tex;out vec4 col;
void main(){gl_Position=vec4(xyuv.x/960.-1.,1.-xyuv.y/540.,0,1);tex=xyuv.zw;col=tint;}"""
TYPEF="""#version 330
in vec2 tex;in vec4 col;uniform sampler2D fonts;uniform float sec;out vec4 color;
void main(){
 float s=texture(fonts,tex).r;
 float l=clamp(1.-abs(fract(gl_FragCoord.y*.0013-sec*.46+gl_FragCoord.x*.00018)-.5)*12.,0.,1.);
 vec3 rgb=col.rgb;
 if(col.r>.9 && col.b<.62){
    vec2 d=vec2(.00032,.00048);
    float bevel=texture(fonts,tex+d).r-texture(fonts,tex-d).r;
    float sweep=fract(gl_FragCoord.x*.00072-gl_FragCoord.y*.0005-sec*.78);
    float gleam=pow(max(0.,1.-abs(sweep-.5)*7.),3.);
    rgb=mix(rgb,vec3(1.,.97,.74),.64*gleam+.35*max(0.,bevel));
    rgb*=1.+.25*bevel;
 }
 color=vec4(rgb*(.91+l*.3),s*col.a);
}"""
def atlas(ctx):
    surf=pg.Surface((4096,4096))
    book={}
    x=y=3
    for key,name in [('B','PlayfairDisplay_700Bold.'),('I','PlayfairDisplay_700Bold_Italic'),('X','Oswald'),('M','DMMono')]:
        face=font(name,106)
        chars=sorted(set(''.join(a for row in lines for a in row[1:-1:2])+NAME+'0123456789#?*&+%'))
        for c in chars:
            img=face.render(c,True,'white')
            rect=img.get_bounding_rect()
            w,h=rect.size
            if x+w+6>4096:x=3;y+=144
            assert y+h<4096
            surf.blit(img,(x,y),rect)
            book[key,c]=(face.size(c)[0],rect.left,rect.top-face.get_ascent(),w,h,x/4096,y/4096)
            x+=w+6
    buf=pg.surfarray.array3d(surf)[:,:,0].T.copy()
    tex=ctx.texture((4096,4096),1,buf)
    tex.build_mipmaps()
    # Store sparse interior samples for type that sheds sparks along its strokes.
    seeds={}
    for key,(_,_,_,w,h,u,v) in book.items():
        y,x=int(v*4096),int(u*4096)
        iy,ix=np.where(buf[y:y+h:4,x:x+w:4]>132)
        seeds[key]=np.stack([ix*4,iy*4],1).astype('f4')
    return book,tex,seeds

def heavens(ctx):
    # Three monochrome layers share one texture: clock, stars and a rose window.
    plate=pg.Surface((1536,1536))
    red=(255,0,0)
    def polar(a,r):
        return round(768+r*sin(a)),round(768-r*cos(a))
    for radius,width in [(748,3),(739,1),(689,2),(606,3),(588,2),(530,1)]:
        pg.draw.circle(plate,red,(768,768),radius,width)
    for i in range(240):
        a=2*pi*i/240
        pg.draw.line(plate,red,polar(a,732),polar(a,693 if i%5==0 else 716),4 if i%5==0 else 2)
    face=font('PlayfairDisplay_700Bold.',58)
    for i,roman in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):
        a=i*pi/6
        tile=pg.transform.rotate(face.render(roman,True,red),-30*i)
        plate.blit(tile,tile.get_rect(center=polar(a,648)))
        pg.draw.polygon(plate,red,[polar(a,540),polar(a+.022,568),polar(a,608),polar(a-.022,568)])
    clock=pg.surfarray.array3d(plate)[:,:,0].copy()
    plate.fill('black')
    rng=np.random.default_rng(194)
    for i in range(1450):
        pt=tuple(rng.integers(0,1536,2))
        pg.draw.circle(plate,red,pt,1+i%2)
    for i in range(28):
        center=rng.integers(80,1456,2)
        for j in range(6):
            pt=center+rng.integers(-88,89,2)
            if j:pg.draw.aaline(plate,(141,0,0),last,pt)
            pg.draw.circle(plate,red,pt,3+j%2)
            last=pt
    stars=pg.surfarray.array3d(plate)[:,:,0].copy()
    plate.fill('black')
    for i in range(16):
        a=i*pi/8
        for radius in (157,143,111):
            pg.draw.circle(plate,red,polar(a,483),radius,4)
        for side in (-1,1):
            pg.draw.lines(plate,red,False,[polar(a+side*.174*sin(j*pi/90),120+j*6) for j in range(91)],5)
        for k in range(5):
            pg.draw.circle(plate,red,polar(a+.105*sin(k*2*pi/5),480+48*cos(k*2*pi/5)),31,3)
    for radius in (112,132,656,670,697):
        pg.draw.circle(plate,red,(768,768),radius,5)
    rgb=np.stack((clock,stars,pg.surfarray.array3d(plate)[:,:,0]),axis=2)
    tex=ctx.texture((1536,1536),3,rgb.transpose(1,0,2).copy())
    tex.build_mipmaps()
    # Seamless cloud field for independent depth layers.
    a=np.zeros((1024,1024))
    for n in (5,10,20,40,80,160,320):
        z=rng.normal(size=(n,n))
        u=np.arange(1024)*n/1024
        k=u.astype(int)
        f=u-k
        f=f*f*(3-2*f)
        for _ in range(2):
            z=(z[:,k]*(1-f)+z[:,(k+1)%n]*f).T
        a+=z/(n**.63)
    cloud=ctx.texture((1024,1024),1,np.clip(128+a/a.std()*45,0,255).astype('u1'))
    cloud.build_mipmaps()
    return tex,cloud

class Film:
    def __init__(self,ctx):
        self.ctx=ctx
        def source(name):return (ROOT/'shaders'/name).read_text()
        self.stage=ctx.program(vertex_shader=FULL,fragment_shader=source('cathedral.frag'))
        self.sky,self.cloud=heavens(ctx)
        self.stage['ornament'].value=1
        self.stage['clouds'].value=2
        # Keep the luminous sky soft while preserving native-resolution glyphs.
        self.skyframe=ctx.texture((960,540),3)
        self.skybuffer=ctx.framebuffer([self.skyframe])
        self.screen=ctx.program(vertex_shader=FULL,fragment_shader="""#version 330
in vec2 uv;uniform sampler2D image;out vec4 color;
void main(){color=texture(image,uv*.5+.5);}""")
        self.screenvao=ctx.vertex_array(self.screen,[])
        self.stagevao=ctx.vertex_array(self.stage,[])
        self.points=ctx.program(vertex_shader=source('wings.vert'),fragment_shader=POINT)
        cloud=geometry()
        self.poses=[ctx.vertex_array(self.points,[(ctx.buffer(part),'3f 3f 4f','xyz','normal','attr')]) for part in cloud]
        self.fx=ctx.program(vertex_shader=source('dust.vert'),fragment_shader=POINT)
        bits=np.random.default_rng(9).random((21740,4)).astype('f4')
        self.dust=ctx.vertex_array(self.fx,[(ctx.buffer(bits),'4f','seed')])
        self.sparkProgram=ctx.program(vertex_shader="""#version 330
in vec4 point;uniform float pixels;out float brightness;
void main(){
 gl_Position=vec4(point.x/960.-1.,1.-point.y/540.,0.,1.);
 gl_PointSize=point.z*pixels;
 brightness=point.w;
}""",fragment_shader="""#version 330
in float brightness;out vec4 frag;
void main(){
 vec2 d=abs(gl_PointCoord-.5);
 float core=max(0.,1.-2.*(d.x+d.y));
 frag=vec4(1.,.64+.3*core,.22+.4*core,brightness*core);
}""")
        self.sparkBuf=ctx.buffer(reserve=16384*16,dynamic=True)
        self.sparkVAO=ctx.vertex_array(self.sparkProgram,[(self.sparkBuf,'4f','point')])
        self.ty=ctx.program(vertex_shader=TYPEV,fragment_shader=TYPEF)
        self.book,self.fonttex,self.seeds=atlas(ctx)
        self.buf=ctx.buffer(reserve=2048*6*32,dynamic=True)
        self.typevao=ctx.vertex_array(self.ty,[(self.buf,'4f 4f','xyuv','tint')])
        surf=pg.Surface((384,24))
        mono=font('DMMono',22)
        for j,c in enumerate(' .:;-=+*/X%MW#@8'):
            img=mono.render(c,True,'white')
            surf.blit(img,img.get_rect(center=(12+j*24,12)))
        self.glyph=ctx.texture((384,24),1,pg.surfarray.array3d(surf)[:,:,0].T.copy())
        self.glyph.build_mipmaps()
        ctx.enable(gl.BLEND|gl.PROGRAM_POINT_SIZE)
        ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA

    def lettering(self,out,msg,style,x,y,width,angle,a,age,release,mode,t,accent,focus):
        book=self.book
        total=sum(book[style,c][0] for c in msg)
        scale=min(width/total,4.55 if msg=="SHOTTA’S" else 2.33 if focus else 1.29)
        pen=-total*.5
        for j,c in enumerate(msg):
            f=j/max(1,len(msg)-1)
            rise=ease((age-.061*f)/.105) if mode!='tag' else 1
            if mode=='numbers' and focus and age<.105+f*.12:c=str((int(t*45)+j)%10)
            advance,left,top,w,h,u,v=book[style,c]
            fac=scale
            xx,yy=x,y
            theta=angle
            alpha=rise*a*(1-ease((t-71.83)/.17))
            if mode!='tag':
                # The accent lands on the sung syllable, then settles.
                local=max(0.,age-f*.064)
                lift=1-ease(local/.235)
                if focus:
                    strike=mode in ('strike','split','title','rattle','glass','numbers')
                    drift=mode in ('spiral','gold','royal','ashes')
                    impulse=sin(local*21)*np.exp(-local*10)
                    fac*=1+(.22 if strike else .11)*impulse
                    xx+=(f-.5)*(110 if strike else 164)*lift
                    yy+=(-1 if j%2 else 1)*lift*(44 if strike else 21)
                    theta+=lift*.1*sin(j*1.7)
                    if drift:
                        yy+=9*sin(t*4.6-5*f)-release*66
                    elif mode=='echo':
                        xx+=32*sin(11*t-f*4)*lift
                else:
                    yy+=lift*30-24*release
                    xx+=(f-.5)*63*lift
                    alpha*=.95
                if msg=='ONE THING' and t<5:
                    fac*=.5+.76*ease(age/.31)
                    pull=ease((age-.32)/.23)
                    xx-=pen*fac*pull
                    yy+=(346-y)*pull
                if 16<t<22:
                    xx+=sin(t*7+j)*19*(1-rise+.15)
                    theta+=.045*sin(t*5+j)
                if 22<t<28.55:
                    yy+=sin(j*4+t*4)*11+release**2*(92+52*f)
                if 33<t<39:
                    theta+=.75*(1-rise)*sin(j+1)
                    yy+=22*sin(t*1.72+f)
                    fac*=1+.25*(1-rise)
                if msg=='SHAME':yy-=310*(1-rise)
                if msg=='BRAIN':
                    xx+=(960-x+285*cos(f*5+age*11))*(1-rise)
                    yy+=(332-y+138*sin(f*5+age*11))*(1-rise)
                if msg=='GOLD':yy+=release**2*138*sin(j*6.9)
                if msg=='knows':theta+=(1-rise)*cos(j)*1.7
                if msg=='COME':xx+=180*(1-rise)*sin(8*j)
                fac*=1+.022*accent+.024*sin(t*4+j*.11)
                yy+=sin(3*t+f*2)*6
                if mode in ('glass','rattle','title'):
                    xx+=release*249*cos(j*22.77)
                    yy+=release*220*sin(j*17.41)
                    theta+=release*sin(j*1.5)
                if mode=='ashes' and focus:
                    scatter=ease((t-71.58)/.4)
                    yy-=scatter*(210+150*cos(j*4))
                    xx+=scatter*350*sin(j*2)
                    theta+=scatter*j*.53
                    alpha*=1-scatter
                if focus and mode=='split':
                    xx+=(1 if f<.5 else -1)*27*sin(24*local)*np.exp(-8*local)
                if focus and mode=='gold':
                    yy+=14*cos(6*f-10*age)*np.exp(-age*2.)
                if mode=='rattle':yy+=16*sin(j*3.1+t*52)*accent
                if mode=='split':xx+=(1-rise)*440*(-1 if f<.5 else 1)
                elif mode=='spiral':
                    yy+=47*sin(pi*f)+150*(1-rise)*sin(t+f*4)
                    theta+=.28*cos(f*pi)
                elif mode in ('strike','title','glass') and focus:
                    fac*=1+.33*(1-rise)+.043*accent
                    yy-=126*(1-rise)
                else:xx+=(1-rise)*250*(-1 if x<960 else 1)
            col=(1.,.945,.83)
            if focus:
                col=(1.,.66+.22*sin(t*3+f*4),.17+.16*f)
                if mode=='gold' and age<.32*f:col=(.94,.96,1.)
            if focus and 16<t<28:
                col=(1.,.49+.32*f,.18+.14*f)
            if focus and 29<t<39:
                col=(.99,.84+.12*f,.58+.38*f)
            if msg=='GOLD':
                glint=max(0,cos(7*t-f*6))**5
                col=(1.,.68+.31*glint,.11+.74*glint)
            if mode=="tag":col=(1.,.82,.5)
            if mode=='rattle' and focus:col=(1.,.94,.81)
            if alpha>.001 and w:
                dx=(pen+left)*fac;dy=(top+34)*fac
                co,si=cos(theta),sin(theta)
                layers=[(-3,.57),(6,.75),(4,1.),(0,1.)]
                if focus:
                    # Moving echoes behind impact words. Floor reflections
                    # are clipped below the baseline by their vertical fade.
                    if msg=='CALL':layers=[(85,.10),(52,.20),(24,.32)]+layers
                    elif mode=='echo' or 33<t<39 or (strike and lift>.03):
                        layers=[(45,.14),(23,.27)]+layers
                    if 39<t<58 and y>650:
                        layers=[(99,.22)]+layers
                    if mode in ('gold','ashes','glass','rattle','title','strike','split','royal','numbers','spiral'):
                        # Wave of sparks travels from the first stroke to the last.
                        sweep=max(0,1-abs(local-.19-.24*f)/.19)
                        pct=max(lift*.56,release,.27*sweep)
                        if mode=='ashes':pct=max(pct,scatter)
                        if pct>.012:
                            points=self.seeds[style,c]
                            if len(points):
                                px,py=points.T
                                angleSeed=px*1.713+py*2.913+j*6.7
                                size=4.5+3.5*np.sin(angleSeed)**2
                                vel=pct**1.3*(70+89*np.cos(angleSeed*1.12)**2)
                                ax=dx+px*fac;ay=dy+py*fac
                                sx=xx+ax*co-ay*si+vel*np.sin(angleSeed)
                                sy=yy+ax*si+ay*co+vel*(np.cos(angleSeed)+(.79 if mode=='glass' else -.62))
                                self.sparks.append(np.column_stack((sx,sy,size,angleSeed*0+min(1.,pct*2.4)*(1-release**3))))
                for offset,power in layers:
                    rgb=col if offset not in (-3,4,6) else (.003,.002,.002)
                    for i,k in ((0,0),(0,1),(1,1),(0,0),(1,1),(1,0)):
                        X=dx+i*w*fac;Y=dy+k*h*fac
                        tx=xx+X*co-Y*si
                        ty=yy+X*si+Y*co
                        if offset==99:
                            ty=941+(932-ty)*.36
                            tx+=7*sin(ty*.22+t*4)
                            opacity=alpha*power*(.19+.81*k)
                        elif offset in (85,52,24):
                            spread=1+offset*.003*(.5+age)
                            tx=x+(tx-x)*spread
                            ty=y+(ty-y)*spread
                            opacity=alpha*power
                        elif offset in (45,23):
                            tx+=offset*sin(t*4.+j*.3)
                            ty+=offset*(.55+lift)
                            opacity=alpha*power
                        else:
                            tx+=offset;ty+=offset
                            opacity=alpha*power
                        out.append((tx,ty,u+i*w/4096,v+k*h/4096,*rgb,opacity))
            pen+=advance
    def draw(self,t,w,h):
        self.sparks=[]
        ctx=self.ctx
        ctx.clear(depth=1.)
        scale=min(w/1920,h/1080)
        ww,hh=int(scale*1920),int(scale*1080)
        ctx.viewport=((w-ww)//2,(h-hh)//2,ww,hh)
        pulse=beat[min(4319,int(60*t))]
        for shader in (self.stage,self.points,self.fx):shader['timing'].value=(t,*pulse)
        self.points['pixels'].value=self.fx['pixels'].value=scale
        self.sky.use(1);self.cloud.use(2)
        target=ctx.fbo
        bounds=ctx.viewport
        self.skybuffer.use()
        ctx.viewport=(0,0,960,540)
        self.stagevao.render(vertices=3)
        target.use()
        ctx.viewport=bounds
        self.skyframe.use()
        self.screenvao.render(vertices=3)
        self.glyph.use()
        self.dust.render(mode=gl.POINTS)
        clock=t+14.082
        verts=[]; behind=[]
        self.ty['sec'].value=t
        for i,row in enumerate(lines):
            end=lines[i+1][0] if i+1<len(lines) else 86.08
            if not row[0]<=clock<end:continue
            mode=row[-1]
            tail=min(.26,(end-row[-3])*.33)
            release=ease((clock-end+tail)/tail)
            words=row[1:-1:2]
            side=(-1)**i
            for j,(at,msg) in enumerate(zip(row[:-1:2],words)):
                if at>clock:continue
                focus=j==len(words)-1
                x=960+side*583
                y=602+j*114
                width=565
                style='I' if j==0 else 'B'
                tilt=-side*.069
                if focus:
                    x=960-side*576;y=753
                    style='X' if len(msg)>=6 or mode in ('title','strike') else 'B'
                    width=610
                    if mode in ('glass','gold','split','rattle'):
                        x=960;y=914;width=867;tilt=-.04
                        style='X'
                    if mode=='rattle':y=897;width=847
                    if mode=='title':x=1490;y=793;width=658;tilt=-.11
                if msg=='SHAME':x,y,tilt,width=1690,542,1.48,704
                if msg=='ONE THING':x,y,width=960,801,1140
                if msg=="BATTLE":x,y,width=1468,352,616
                if msg=="RATTLES":x,y,width=1415,844,775
                if not focus and mode in ('glass','gold','rattle','title'):y=253+j*113
                if not focus and mode=='split':x=410;y=218+123*j
                if mode=='title' and not focus:x=393
                if 19<=i<=23:
                    if not focus:x,y,width=1510,159+116*j,571
                    else:x,y,width,tilt=1460,442,697,-.047
                    if mode=='title' and focus:y=462
                if i>=24:
                    if not focus:x,y,width=368,180+j*108,548
                    else:x,y,width=1527,768,591
                if i in (21,23):
                    x=406 if focus else 378
                    y+=125
                if msg=='SHOTTA’S':x,y,width,tilt=957,687,1610,-.08
                if msg=='ONE THING':y=780
                if i==0 and not focus:y=405
                if 19<=i<=23 and focus and mode!='title':y+=82
                if i>=26:
                    left=i%2==0
                    x=395 if left else 1525
                    y=177+109*j
                    width=632
                    tilt=(-.053 if left else .053)
                    if focus:
                        style='X' if len(msg)>4 else 'B'
                        width=648
                        y=(516 if i==27 else 484) if i<34 else 822
                        if i>=34:x=1525 if left else 395
                    if not focus and j>0:y+=16
                    if i==39:width=min(width,564)
                    if i==41:
                        x=960
                        y=808 if focus else 222
                        width=860
                back=i<26 and (msg in ('ONE THING','SHOTTA’S') or (4<t<10 and not focus))
                self.lettering(behind if back else verts,msg,style,x,y,width,tilt,1-release,clock-at,release,mode,t,pulse[0],focus)
        for start,end,x,y in [(0,3,960,299),(6,9,302,957),(12,15,1603,947),(18,21,1597,952),(24,27,380,940),(29,32,1640,91),(34,37,383,958),(39,42.74,1650,86),(44,47,968,987),(51,54,301,954),(60,63,1559,960),(66,68,970,994)]:
            if start<t<end:self.lettering(verts,NAME,'M',x,y,202,0,.87*ease((t-start)/.27)*ease((end-t)/.36),1,0,'tag',t,0,False)
        if t>69.95:
            self.lettering(verts,NAME,'M',960,548,478,0,ease((t-69.95)/.97)*(1-ease((t-71.68)/.32)),1,0,'tag',t,0,False)
        if behind:
            self.fonttex.use()
            self.buf.write(np.array(behind,'f4'))
            self.typevao.render(vertices=len(behind))
            self.glyph.use()
        ctx.enable(gl.DEPTH_TEST)
        for side in ([1,0] if t>38.5 else [0]):
            self.points['side'].value=side
            if t<30. or t>58.:self.poses[0].render(mode=gl.POINTS)
            if 28.1<t<39.6:self.poses[1].render(mode=gl.POINTS)
            if 38.<=t<61.5:self.poses[2].render(mode=gl.POINTS)
        ctx.disable(gl.DEPTH_TEST)
        if verts:
            self.fonttex.use()
            self.buf.write(np.array(verts,'f4'))
            self.typevao.render(vertices=len(verts))
        if self.sparks:
            dust=np.vstack(self.sparks).astype('f4')[:16384]
            self.sparkProgram['pixels'].value=scale
            self.sparkBuf.write(dust)
            self.sparkVAO.render(mode=gl.POINTS,vertices=len(dust))
def run():
    pg.display.init()
    fullscreen='--window' not in sys.argv
    pg.display.gl_set_attribute(pg.GL_DEPTH_SIZE,24)
    pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION,3)
    pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION,3)
    pg.display.gl_set_attribute(pg.GL_CONTEXT_PROFILE_MASK,pg.GL_CONTEXT_PROFILE_CORE)
    def open_screen():
        pg.display.set_mode((0,0) if fullscreen else (1280,720),pg.OPENGL|pg.DOUBLEBUF|(pg.FULLSCREEN if fullscreen else 0))
        pg.display.set_caption("Eclipse V9 | Season 25")
        pg.mouse.set_visible(False)
        return Film(gl.create_context(require=330))
    film=open_screen()
    film.draw(0,*pg.display.get_window_size())
    pg.display.flip()
    muted=False
    track=ROOT/'sync.ogg'
    music='--music' in sys.argv and track.is_file()
    if music:
        pg.mixer.init(48000,buffer=512)
        pg.mixer.music.load(str(track))
        pg.mixer.music.play()
    clock=pg.time.Clock()
    t=0; paused=False
    last=time.perf_counter()
    while True:
        clock.tick(60)
        now=time.perf_counter()
        if not paused:
            audio_ms=pg.mixer.music.get_pos() if music else -1
            t=min(72,audio_ms/1000 if audio_ms>=0 else t+now-last)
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
                if event.key==pg.K_m and music:
                    muted=not muted
                    pg.mixer.music.set_volume(0 if muted else 1)
                if event.key==pg.K_f:
                    fullscreen=not fullscreen
                    film=open_screen()
                    last=time.perf_counter()
        film.draw(t,*pg.display.get_window_size())
        pg.display.flip()
        if t>=72:paused=True
if __name__=='__main__':
    try:run()
    finally:pg.quit()
