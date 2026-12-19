"""Build three depth-layered glyph sculptures from the approved design sheet.
Source image is sampled only at load time. Every draw primitive is a glyph.
"""
from pathlib import Path
import pygame as pg
import numpy as np
def geometry():
    art=pg.surfarray.array3d(pg.image.load(str(Path(__file__).parent/'assets'/'angel.png'))).astype('f4').transpose(1,0,2)
    rng=np.random.default_rng(25)
    poses=[]
    for pose,(top,base,hx,hy,angle) in enumerate([(0,476,544,85,0),(487,924,459,607,-.78),(931,1345,535,1055,-.47)]):
        # The fall shares the standing pose's entire garment, shoulders,
        # hands and hood. Its articulated motion is applied in wings.vert.
        if pose==1:
            falling=poses[0].copy()
            falling[:,7]=1
            poses.append(falling)
            continue
        layers=[]
        def emit(x,y,z,l,part,material,detail=0):
            cols=np.broadcast_arrays(x-543,y-top-236,z,l,part,material,detail,pose)
            array=np.stack(cols,-1).reshape(-1,8)
            layers.append(np.column_stack((array,rng.random((len(array),2)))))
        # Cell luminance, pigment and sub-cell centroid capture fine quills and seams.
        Y,X=np.mgrid[top+4:base-3:4,3:1082:3]
        patch=np.stack([art[Y+j,X+i] for i in range(-2,2) for j in range(-2,3)])
        weights=patch.max(3)
        avg=weights.mean(0)
        high=weights.max(0)
        keep=(avg>16)&(high>59)
        rgb=patch.mean(0)
        red=(rgb[:,:,0]>rgb[:,:,1]*1.53+5)
        gold=(rgb[:,:,1]>rgb[:,:,2]*1.18+5)&~red
        if pose==0:
            keep&=~((Y>440)&(X>930))
            keep&=~(gold&(Y<95))
        if pose==2:
            keep&=~(gold&(Y<1170))
            keep&=~((X>435)&(X<570)&(Y<1096))
        if pose==0:
            keep&=~((abs(X-544)<24)&(Y>78)&(Y<118))
        x=X[keep].astype(float);y=Y[keep].astype(float)
        light=np.clip((avg[keep]*1.24+high[keep]*.19)/198,.14,1.15)
        material=np.where(red[keep],1,np.where(gold[keep],2,0))
        if pose==0:
            d=abs(x-543)
            wing=(d>np.interp(y,[0,100,162,220,292,365,476],[65,64,100,149,211,291,358]))&(y<441)
            wing&=~((y>219)&(y<285)&(d<158))
            # Follow the flared cuff and fingertips, with a soft bind to the robe.
            edge=np.interp(y,[115,160,206,229,249,283,308],[55,58,65,81,101,116,127])
            arm=(~wing)&(y>115)&(y<288)&(d>edge)
            hood=(abs(x-544)<np.interp(y,[25,47,85,111,155],[8,28,51,57,58]))&(y>26)&(y<155)
            cowl=(x[hood]-544,y[hood]-90,light[hood],material[hood])
        else:
            # Trace the actual sloping boundaries shared by the feathers,
            # trailing mantle and raised knee. No rectangular cut at the cuff.
            boundary=np.interp(y,[1090,1165,1230,1270,1295,1310,1326,1345],
                                 [467,465,436,410,370,317,248,155])
            knee=np.interp(y,[1092,1179,1188,1200,1216,1260,1305,1345],
                             [605,604,650,675,680,686,704,807])
            wing=(x<boundary)|(x>knee)
            arm=(abs(x-495)<32)&(y>1175)
            # Rows of overlapping bent flight feathers along the grounded wing.
            for row,count in enumerate((14,16,19)):
                for n in range(count):
                    q=n/(count-1)
                    x0=466-260*q+row*17
                    y0=1156+124*q-28*np.sin(q*3.14)-row*5
                    x1=365-354*q+row*(47+18*q)
                    y1=1283+56*q+8*np.sin(2.8*n)-row*(36-6*q)
                    a=np.array([x0,y0])
                    b=np.array([x0-35,y0-8+22*q])
                    c=np.array([x1+61,y1-15-12*q])
                    d=np.array([x1,y1])
                    steps=int(np.linalg.norm(d-a)/3.7)
                    u,v=np.mgrid[0:1:complex(steps),-2:3]
                    t=u[...,None]
                    spine=(1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
                    tangent=(1-t)**2*(b-a)+2*t*(1-t)*(c-b)+t*t*(d-c)
                    tangent/=np.linalg.norm(tangent,axis=2,keepdims=True)
                    width=np.sin(.06+3.07*u)**.66
                    pt=spine+width[...,None]*(v[...,None]*4*tangent[...,::-1]*[-1,1]-abs(v[...,None])*4*tangent)
                    lum=.23+.56*(v==0)+.17*(v>0)+.14*np.sin(22*u+n)**4
                    emit(pt[...,0],pt[...,1],-22+row*6+v,lum,1,0,110+n+row*22)
        crease=np.sin(x*.109+y*.029)
        depth=np.where(wing,-49+23*np.sin((x-hx)*.014)+light*11,30+32*np.exp(-((x-hx)/97)**2)+crease*6+light*6)
        part=np.where(wing,1,np.where(arm,2,0))
        emit(x,y,depth,light,part,material,crease)
        if pose==0:
            # Ten overlapping rows of small coverts with a separate curved
            # rachis, alternating vanes, and an individual motion identifier.
            for sign in [-1,1]:
                i,j,u,v=np.mgrid[0:22,0:10,0:1:7j,-1:2]
                q=(i+.45*(j%2))/22
                dx=15+345*q+u*(13+28*q)+v*4.3*np.sin(u*3.1)
                dy=-4-86*np.sin(q*2.78)+j*(5.4+5*q)+u*(20+10*q)-abs(v)*4
                Xw=543+sign*(67+dx)
                Yw=104+dy
                emit(Xw,Yw,-16+j*.7,.21+.43*(v==0)+.13*(v*sign>0)+.16*u,1,0,sign*(150+i+22*j))
        if pose==0:
            a,b=np.mgrid[-32:33:1.5,-28:37:1.5]
            mask=(b>-25+.92*abs(a))&(abs(a)<28-.18*b)&(b<35-.49*abs(a))
            emit(544+a[mask],85+b[mask],104,0,4,0)
        else:
            # Right profile. Drape runs from the rear of the neck to the brow.
            # The upper rim projects forward. The lower edge stays at the collar.
            cx,cy=531,1062
            levels=[-43,-40,-34,-27,-22,-16,-8,1,12,24,34,44,53]
            def section(y):
                rear=np.interp(y,levels,[0,-11,-21,-26,-28,-30,-32,-35,-40,-45,-50,-54,-61])
                lip=np.interp(y,levels,[4,13,23,33,41,31,21,14,12,14,18,27,36])
                far=np.interp(y,levels,[4,13,23,33,41,41,39,37,35,32,27,27,36])
                return rear,lip,far
            u,y=np.mgrid[0:1:25j,-43:54:3]
            r,l,f=section(y)
            x=r+(l-r)*u
            arc=np.sin(np.pi*u)
            # Use the front hood's silver-thread density on the side pleats.
            X,Y,L,M=cowl
            samples=np.column_stack((X,Y))
            targets=np.stack((-49+40*u,(y+4)*1.19),-1)
            idx=np.argmin(np.sum((targets[...,None,:]-samples)**2,axis=-1),axis=-1)
            fold=2*np.pi*(4*u+.17*np.sin(.066*y+u*4))
            lum=.13+.43*L[idx]+.32*np.maximum(0,np.cos(fold))**4
            lum+=.21*(y<-22)+.18*(u>.92)
            keep=(np.arange(u.shape[0])[:,None] % np.maximum(1,np.round(63/(l-r))))==0
            z=82+arc*(24+5*np.cos(fold))
            emit(cx+x[keep],cy+y[keep],z[keep],lum[keep],3,0)
            v,h=np.mgrid[0:1:19j,-22:41:1.5]
            _,lip,far=section(h)
            emit(cx+lip+(far-lip)*v,cy+h,79,0,4,0)
            h=np.arange(-22,43,2.7)
            _,lip,far=section(h)
            for j in range(3):
                emit(cx+lip-3*j,cy+h,111-j,.94-.25*j+.09*np.cos(h),3,0)
            emit(cx+far,cy+h,88,.42+.14*np.sin(h*.5),3,0)
            # Gathered fabric fills the join with the shoulder.
            u,v=np.mgrid[-1:1:31j,0:1:9j]
            emit(cx+u*(31+20*v),cy+32+26*v+8*(1-u*u),72,.21+.39*np.cos(12*u+v)**6,0,0)
        for n in range(3):
            a=np.linspace(0,2*np.pi,215,endpoint=False)
            emit(hx+(125+n*5)*np.cos(a),hy-75+(23+n*3)*np.sin(a),-31+65*np.sin(a),1-.19*n,5,2,a)
        poses.append(np.vstack(layers).astype('f4'))
    return poses
