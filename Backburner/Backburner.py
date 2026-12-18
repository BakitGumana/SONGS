"""Still Burning | Fckn.G4b | silent, 01:05 to 01:41."""
import os, sys, math
os.environ['PYGAME_HIDE_SUPPORT_PROMPT']='1'
import numpy as np
import pygame as pg
from math import sin, cos, pi
pg.font.init()
W,H=1920,1080
rng=np.random.default_rng(65)
def smooth(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)
def font(size,bold=False):
    return pg.font.SysFont('consolas,dejavusansmono,couriernew,monospace',size,bold)
small,body,mark=font(21),font(44),font(26)
ivory=(255,227,199)
gold=(239,148,91)
# Each pair is a cue relative to the cut at 65 seconds.
lines=[
(0,'along with'),(1.38,'how much I'),(2.87,'miss you'),
(4.78,"maybe I’m just not better than this"),
(8.35,"I haven’t tried"),(10.58,"maybe life’s less romantic"),
(13.34,"when I don’t wanna die"),
(16.69,"you’d think I’d be a fast learner"),
(20.05,"but guess I won’t ever mind"),
(22.67,"crisping up on your"),(24.51,'backburner'),
(26.9,'backburner'),(29.18,'backburner'),(31.49,'backburner'),
(33.86,'backburner'),(35.21,'')]
# Make a soft pool of light behind the flower.
u,v=np.mgrid[:480,:270]
d=((u-240)/111)**2+((v-102)/77)**2
bg=np.array([8,5,10])+np.exp(-d[:,:,None])*[53,5,8]
bg+=rng.normal(0,.85,(480,270,1))
base=pg.transform.smoothscale(pg.surfarray.make_surface(bg.astype('uint8')),(W,H))
# A curved sheet for each petal. The lip curls out as it opens.
data=[]
for j in range(28):
    f=(j+1)/28
    a,b=np.mgrid[-1:1:61j,0:1:37j]
    angle=j*2.4+a*(1.43-.67*f)+.54*b+.12*a*b**4
    radius=(.055+.945*f**.78)*(.13+.87*b**.8)*(1-.32*a*a+.048*np.sin(5*a+j)*b**4)
    height=-.64+b*(1.42-.51*f*f-.23*a*a+.055*np.cos(4*a+j))-.14*f*b**9+.033*np.sin(10*a+j)*b**6
    light=.045+.31*b+.62*b**9+.065*np.sin(11*a+j)*b+.14*np.abs(a)**6+.07*sin(j)
    burn=22.4+8.2*(1-f)+1.9*(1-b)+.6*np.sin(6*a+j)+.3*np.sin(9*b+j)
    data.append(np.array([angle,radius,height,light,burn,b**5*f]).reshape(6,-1))
angle,radius,height,light,burn,curl=np.hstack(data)
x0,z0=np.cos(angle),np.sin(angle)
# Cache glyphs so the loop only blits visible characters.
mono=font(11,True)
palette=['#561528','#81172e','#a52036','#c42940','#e73649','#ff5458','#ff8070','#ffad88','#ffdbc2','#fea229','#ffda78','#fff1ba']
glyph=[mono.render(ch,True,c) for ch,c in zip('.:+=*xo%#@&*',palette)]
sparks=rng.random((480,6))
ash=[font(15,True).render(c,True,col) for col in ['#62202b','#bd4630','#ff8d36','#ffe39c'] for c in '.*+']
def text(s,face,msg,x,y,color=ivory,alpha=1):
    img=face.render(msg,True,color)
    img.set_alpha(int(255*max(0,min(1,alpha))))
    s.blit(img,img.get_rect(center=(x,y)))
# Sample the ink of each letter so ash starts on the actual strokes.
from functools import lru_cache
@lru_cache(None)
def letter(ch,size):
    face=font(size,True)
    img=face.render(ch,True,ivory)
    x,y=np.where(pg.surfarray.array_alpha(img)>95)
    seed=np.random.default_rng(ord(ch)+size)
    pick=seed.permutation(len(x))[::4]
    return img,x[pick],y[pick],seed.random((5,len(pick)))

def caption(s,t,i):
    at,msg=lines[i]
    if not msg:return
    span=lines[i+1][0]-at
    age=t-at
    if age<0 or age>span+1.1:return
    hero=i>=10
    size=([104,89,76,65,49][i-10] if hero else (76 if i==2 else 60 if len(msg)<18 else 49))
    step=size*.62+(7 if hero else 0)
    cells=[]
    for j,ch in enumerate(msg):
        if ch==' ':continue
        frac=j/len(msg)
        delay=(frac if hero else msg[:j].rfind(' ')/len(msg)+1/len(msg))*span*.52
        if i==7:delay=span*.60*frac**.76
        if hero:delay=frac*.37
        a=age-delay-.012*(j-msg[:j].rfind(' ')-1)
        if a<=0:continue
        rise=min(1,a/.31)
        scale1=1+.14*sin(pi*rise)+.045*sin(4*a+frac*2)
        cx=960+(j-(len(msg)-1)/2)*step*(1+.045*age/span)
        cy=873+39*(1-rise)**3-10*sin(rise*pi)+5*sin(3*age-5*frac)
        if i==2: cx+=(j-3.5)*18*(age/span)**2
        if i==7: cx+=85*(1-rise)**2
        if hero:
            cy-=44*(1-rise)**2+min(4,i-10)*34
            scale1+=.46*(1-rise)**3
        end=age-span+min(.74,.4*span)*(1-.88*frac)
        img,xs,ys,dust=letter(ch,size)
        w,h=img.get_size()
        if i<3 and a<.39:
            drift=(1-a/.39)**2
            cells.extend((grit[3],(int(cx+x-w/2),int(cy+y-h/2))) for x,y in zip(xs+(dust[0]-.5)*180*drift,ys-dust[2]*135*drift))
        if end<.16:
            out=pg.transform.smoothscale(img,(int(w*scale1),int(h*scale1)))
            if i==9 and a>.12:out.fill((255,138,59),special_flags=pg.BLEND_RGB_MULT)
            if end>-.15:
                hot=min(1,(end+.15)/.18)
                out.fill((255,int(255-103*hot),int(255-188*hot)),special_flags=pg.BLEND_RGB_MULT)
            out.set_alpha(int(255*rise*max(0,1-max(0,end)/.16)))
            s.blit(out,out.get_rect(center=(cx,cy)))
        if end<=0:continue
        shift=end-.14*dust[0]
        k=shift/(.45+.72*dust[1])
        live=(k>=0)&(k<1)
        xx=cx+xs-w/2+shift*(52+175*dust[2])+np.sin(shift*7+10*dust[3])*41*shift
        yy=cy+ys-h/2-shift*(45+168*dust[4])-66*shift**2
        shade=np.minimum(5,((1-k)*5.99).astype(int))
        cells.extend((grit[c],(int(x),int(y))) for x,y,c in zip(xx[live],yy[live],shade[live]))
    if cells:s.blits(cells,False)
grit=[]
for j,color in enumerate(['#391b22','#6a4140','#947268','#d49365','#ff983d','#fff3bf']):
    chip=pg.Surface((1+j//2,2+j//2))
    chip.fill(color)
    grit.append(chip)

# Additive light falls off beyond each spark.
def halo(radius):
    a,b=np.mgrid[-radius:radius,-radius:radius]
    lum=np.maximum(0,1-np.sqrt(a*a+b*b)/radius)**3
    return pg.surfarray.make_surface((lum[:,:,None]*[74,26,4]).astype('uint8'))
fire=halo(34)
flare=halo(135)
flare_sequence=[pg.transform.smoothscale(flare,(2*r,2*r)) for r in range(1,136,3)]

from pathlib import Path
beats=np.repeat(np.loadtxt(Path(__file__).with_name('pulse.txt')),3)
beats=np.convolve(beats,np.hanning(17)/8,mode='same')
# Low-resolution moving smoke and ember light.
U,V=np.mgrid[-1:1:240j,-1:1:135j]
haze=np.exp(-2.4*U**2-1.75*(V+.2)**2)
grain=rng.normal(0,1.3,(240,135))
mist=pg.Surface((240,135))
def stage(s,t):
    strength=smooth((t-.4)/4)*(1-.5*smooth((t-15)/5))*smooth((34-t)/5)
    heat=smooth((t-19)/5)*smooth((34-t)/7)
    pulse=beats[min(2159,int(t*60))]
    flash=math.exp(-abs(t-24.79)*5)
    wave=np.sin(11*U+3*V+t*.7+2*np.cos(V*6+t*.55))
    wisp=np.sin(8*V+t+wave+2*np.sin(5*U-t*.4))
    fog=haze*(1+.21*wave+.18*wisp+.12*pulse)
    a=pg.surfarray.pixels3d(mist)
    a[:,:,0]=np.clip(5+grain+fog*(53*strength+55*heat+95*flash),0,255)
    a[:,:,1]=np.maximum(0,3+grain+fog*(5*strength+15*heat+43*flash))
    a[:,:,2]=np.maximum(0,6+grain+fog*(15*strength+7*heat+11*flash))
    del a
    pg.transform.smoothscale(mist,(W,H),s)

# Fragments launch from the flower and follow curved paths as drag slows them.
theta,speed,depth0,life,spin,seed=rng.random((6,3400))
theta=theta*2*pi
debris=[font(size,True).render(ch,True,c) for size in (10,15,22) for c in
        ('#381827','#675059','#967379','#d25334','#ff9539','#ffe4a4') for ch in '+*%:.']
def scatter(s,t):
    dt=t-24.70
    if dt<0 or dt>9.8:return
    age=dt-.28*seed
    u=np.maximum(0,age)
    k=u/(2.7+life*6.7)
    visible=(age>0)&(k<1)
    u,k,th,vel,z,sp,sd=[a[visible] for a in (u,k,theta,speed,depth0,spin,seed)]
    rad=90+180*z+vel**1.6*(560*(1-np.exp(-5*u))+36*u)
    turn=th+(.16+.38*sp)*u+.35*np.sin(sp*6+u)
    X=960+rad*np.cos(turn)+u*24
    Y=398+.77*rad*np.sin(turn)-34*u+40*np.sin(4*sd+u)
    shade=np.clip((5.95-6*k+np.sin(u*6+sp*33)*.52).astype(int),0,5)
    idx=(z**6*2.96).astype(int)*30+shade*5+(sd*4.99).astype(int)
    s.blits([(debris[n],(int(x),int(y))) for x,y,n in zip(X,Y,idx) if 0<x<1920 and 0<y<1040],False)
    for x,y,h in zip(X[::43],Y[::43],shade[::43]):
        if h>=3:s.blit(fire,(x-34,y-34),special_flags=pg.BLEND_RGB_ADD)

def render(s,t):
    stage(s,t)
    pulse=beats[min(int(t*60),2159)]
    impact=max(0,t-24.7)
    shock=impact*13*math.exp(-impact*7)
    shake=14*shock
    # Petal depth and position are computed before quantizing to terminal cells.
    phase=.19*t+.26*sin(.39*t)+1.92*smooth((t-20)/6)+.87*smooth((t-4.5)/2.4)
    opening=smooth((t-3.45)/3.8)
    scale=365-73*smooth((t-5)/4)+16*sin(t*.55)+72*smooth((t-19)/5)+46*shock+6*pulse
    r=radius*(.73+.27*opening)+curl*.12*opening
    wilt=smooth((t-15.4-1.4*np.cos(angle))/6)
    r+=curl*(.04*np.sin(angle*2+1.4*t)+.08*wilt)
    x=r*(x0*cos(phase)-z0*sin(phase))
    z=r*(z0*cos(phase)+x0*sin(phase))
    y=height+.26*(1-opening)*radius-.38*curl*wilt
    tilt=1.05+.19*sin(.48*t)-.28*(1-opening)
    depth=z*cos(tilt)+y*sin(tilt)
    px=960+scale*x+shake*sin(74*t)
    py=411+shake*cos(69*t)+scale*(z*sin(tilt)-y*cos(tilt))+9*sin(.58*t)
    # Store the foremost sample per character.
    cell=(py//10).astype(int)*275+(px//7).astype(int)
    valid=(burn>t)&(py>0)&(py<1060)
    ids=np.flatnonzero(valid)
    keys=(cell[ids]<<20)+((depth[ids]+2)*100000).astype(int)
    buf=np.full(275*109,-1,dtype=int)
    np.maximum.at(buf,cell[ids],keys)
    ids=ids[keys==buf[cell[ids]]]
    X=cell[ids]%275*7
    Y=cell[ids]//275*10
    lum=light[ids]-.065*x[ids]+.06*np.sin(phase+angle[ids])
    col=np.clip((lum*8.8).astype(int),0,8)
    edge=burn[ids]-t
    col=np.where(edge<1.3,9+(edge<.85).astype(int)+(edge<.39).astype(int),col)
    if impact>0:
        q=smooth(impact/.61)
        keep=(radius[ids]<1-.54*q)&(edge>smooth((impact-4)/3)*1.85)
        X,Y,col,edge,ids=[a[keep] for a in (X,Y,col,edge,ids)]
    if t<4.9:
        q=1-smooth((t-.6-1.5*radius[ids])/2.75)
        dx,dy=X-960,Y-410
        rot=q*3
        X=960+(dx*np.cos(rot)-dy*np.sin(rot))*(1+q*2.6)+q*275*np.sin(ids)
        Y=410+(dx*np.sin(rot)+dy*np.cos(rot))*(1+q*2.6)+q*185*np.cos(ids)
        col=(col*smooth((t-.55)/2.3)).astype(int)
        mask=(ids%97<97*smooth((t-.68)/2.9))
        X,Y,col=X[mask],Y[mask],col[mask]
    # Stem and paired leaves in the same type.
    for k in range(16):
        fade=smooth((25.6-t-k*.17)/1.6)*smooth((t-2-k*.07)/2)
        if fade>.04:
            xx=960+int(27*sin(k*.21+t*.33))
            yy=548+k*15
            s.blit(glyph[int(4*fade)],(xx,yy))
            s.blit(glyph[int(3*fade)],(xx+3,yy+7))
            if k in (8,13):
                side=1 if k==8 else -1
                for n in range(1,20):
                    for m in range(-2,3):
                        if abs(m)<2.85*sin(pi*n/20):
                            s.blit(glyph[int((4-abs(m))*fade)],(xx+side*n*7,yy-5*n+10*m))
    s.blits([(glyph[c],(int(xx),int(yy))) for xx,yy,c in zip(X,Y,col)],False)
    if 22<t<34:
        for n in np.flatnonzero(edge<.42)[::6]:
            s.blit(fire,(X[n]-31,Y[n]-29),special_flags=pg.BLEND_RGB_ADD)
    # Loose petals follow a tumbling arc. Sparks lick the hot rim.
    for j in range(15):
        age=(t-14.5-j*.69)/4.6
        if 0<age<1:
            side=(-1)**j
            xx=960+side*(211+age*408+44*sin(age*7))
            yy=390+62*cos(j)+385*age**1.6
            for a in range(-3,4):
                for b in range(-1,2):
                    if a*a+5*b*b>10:continue
                    angle2=age*7+j
                    dx=a*14*cos(angle2)-b*14*sin(angle2)
                    dy=a*14*sin(angle2)+b*14*cos(angle2)
                    s.blit(glyph[int((6+b)*sin(pi*age))],(xx+dx,yy+dy))
    if 22<t<34:
        for j in np.flatnonzero(edge<.38)[::3]:
            a=(t*2.1+ids[j]*.319)%1
            s.blit(ash[int(3*(1-a))*3+1],(X[j]+7*sin(a*6+j),Y[j]-55*a))
    # Embers rise faster as the rim burns.
    for i,(a,b,c,e,f,g) in enumerate(sparks):
        age=(b+t*(.065+.08*f))%1
        if i>75:
            age=(t-20-11*b)/5
            if not 0<age<1: continue
        xx=960+(a-.5)*(1860 if i<76 else 740)+80*sin(5*age+7*c)+130*age*(e-.5)
        yy=(950 if i<76 else 650-370*g)-age*(1100 if i<76 else 630)
        level=int(3.95*sin(pi*age)*(1 if i>75 else .63)*smooth((35-t)/2))
        if .7<t<34.45:s.blit(ash[level*3+i%3],(xx,yy))
    scatter(s,t)
    if t<4.6:
        alpha=smooth(t/.65)*smooth((4.6-t)/1.55)
        text(s,mark,'Fckn.G4b',960,91,ivory,alpha)
    if t<4:
        s.blit(flare_sequence[29],(872,322),special_flags=pg.BLEND_RGB_ADD)
        text(s,mark,'*',960,419,gold,smooth((4-t)/1.7))
    i=max(j for j,(at,_) in enumerate(lines) if at<=t)
    for row in range(max(0,i-1),i+1):
        caption(s,t,row)
    if t>34.95:
        s.fill((int(255*(1-smooth((t-34.95)/.65))),)*3,special_flags=pg.BLEND_RGB_MULT)
    if t>33:
        k=smooth((t-33)/1.15)
        if t>33.8:
            r=int(44*smooth((t-33.8)/.65))
            size2=1+3*r
            s.blit(flare_sequence[r],(960-size2,413-size2),special_flags=pg.BLEND_RGB_ADD)
        text(s,font(35),'*',960,420,gold,k)
    if t<.5 or t>35.35:
        s.fill((int(255*min(smooth(t/.5),smooth((36-t)/.65))),)*3,special_flags=pg.BLEND_RGB_MULT)

# Pygame handles the glyphs. OpenGL composites the full frame on the display.
class Display:
    def __init__(self,ctx):
        self.ctx=ctx
        program=ctx.program(vertex_shader="""#version 330
        out vec2 uv;
        void main(){
            vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
            uv=vec2(p.x,1.-p.y);
            gl_Position=vec4(2.*p-1.,0.,1.);
        }""",fragment_shader="""#version 330
        in vec2 uv;
        uniform sampler2D frame;
        out vec4 color;
        void main(){
            vec3 c=texture(frame,uv).bgr;
            vec3 bloom=vec3(0.);
            for(int i=0;i<12;i++){
                float a=float(i)*2.39996;
                vec2 d=vec2(cos(a),sin(a))*(2.+float(i))/vec2(1920.,1080.);
                bloom+=max(texture(frame,uv+d).bgr-.58,vec3(0.));
            }
            color=vec4(c+bloom*.047,1.);
        }""")
        self.texture=ctx.texture((W,H),4)
        self.vao=ctx.vertex_array(program,[])
    def show(self,canvas,w,h):
        scale=min(w/W,h/H)
        a,b=int(W*scale),int(H*scale)
        self.ctx.clear()
        self.ctx.viewport=((w-a)//2,(h-b)//2,a,b)
        self.texture.write(canvas.get_view('1'))
        self.texture.use()
        self.vao.render(vertices=3)

def main():
    import time
    pg.display.init()
    canvas=pg.Surface((W,H))
    gpu=None
    try:
        import moderngl
        pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION,3)
        pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION,3)
        pg.display.gl_set_attribute(pg.GL_CONTEXT_PROFILE_MASK,pg.GL_CONTEXT_PROFILE_CORE)
        pg.display.set_mode((0,0),pg.OPENGL|pg.DOUBLEBUF|pg.FULLSCREEN)
        gpu=Display(moderngl.create_context())
    except Exception as err:
        print('Using Pygame display:',err)
        pg.display.quit()
        pg.display.init()
        screen=pg.display.set_mode((W,H),pg.SCALED|pg.FULLSCREEN)
    pg.display.set_caption('Still Burning | Backburner V3')
    pg.mouse.set_visible(False)
    clock=pg.time.Clock()
    t=0
    paused=False
    last=time.perf_counter()
    while True:
        clock.tick(60)
        now=time.perf_counter()
        if not paused:t=min(36,t+now-last)
        last=now
        for event in pg.event.get():
            if event.type==pg.QUIT:return
            if event.type==pg.KEYDOWN:
                if event.key==pg.K_ESCAPE:return
                if event.key==pg.K_SPACE:paused=not paused
                if event.key==pg.K_r:t,paused=0,False
        if paused:continue
        render(canvas,t)
        if gpu:gpu.show(canvas,*pg.display.get_window_size())
        else:screen.blit(canvas,(0,0))
        pg.display.flip()
        if t>=36:paused=True

if __name__=='__main__':
    try:main()
    finally:pg.quit()
