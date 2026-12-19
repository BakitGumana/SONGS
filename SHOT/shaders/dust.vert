#version 330
in vec4 seed;
uniform vec4 timing;
uniform float pixels;
out vec3 ink;
flat out float slot;
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 float t=timing.x,u=seed.x,v=seed.y,w=seed.z,f=seed.w;
 float flight=smoothstep(27.7,31.,t)*(1.-smoothstep(37.7,39.5,t));
 float time=t+13.*clamp(t-28.,0.,9.);
 float size=10.,light=.21,side=sign(v-.5);
 vec2 p=vec2(0.);
 int j=gl_VertexID;
 if(j>=19340){
    float start=j<19940?7.84:(j<20540?15.26:(j<21140?32.23:42.69));
    float q=t-start-.09*w;
    bool drop=start>14.&&start<20.;
    p=vec2((u-.5)*(start>30.&&start<40.?1570.:787.),start>40.?233.:(start>30.?97.:358.));
    if(start>40.)p.x+=522.;
    p+=vec2((f-.5)*q*(drop?60.:1040.),(v-.5)*134.+q*(drop?140.:-630.*v)+q*q*676.);
    light=smoothstep(0.,.09,q)*(1.-smoothstep(.19,.86,q));
    size=5.+q*16.;
 }else if(j<1000){
    p=vec2((u-.5)*2070.+42.*sin(t+v*6.),mod(v*1180.-time*(9.+45.*w),1180.)-590.);
    size=3.+10.*w+flight*4.;
    light=(.12+.42*w*w)*(.6+.4*sin(u*17.+t*2.))+.09*timing.w;
 }else if(j<1900){
    float q=(t-28.1-.3*v)/4.;
    p=turn(u*6.283+q*2.)*vec2(127.+q*(770.+f*645.),112.)+vec2(0.,-330.+q*361.);
    light=smoothstep(0.,.04,q)*(1.-smoothstep(.48,1.,q));
    size=4.+f*18.;
 }else if(j<4300){
    int n=(j-1900)/120;
    float id=float(n);
    vec2 q=vec2(float(j%6)-2.5,float((j-1900)%120/6)-9.5);
    p=vec2(sin(id*4.32)*813.+101.*sin(t+id),mod(id*241.+(47.+id*4.)*t-520.*clamp(t-28.,0.,9.),1330.)-680.);
    p+=turn(id+t*1.7)*vec2(q.x*7.*cos(q.y*.158)+q.y*q.y*.17,q.y*6.-abs(q.x)*4.);
    size=8.;
    light=.43*smoothstep(3.5,7.,t)*(1.-.68*smoothstep(18.,25.,t))*(1.-smoothstep(39.,47.,t));
 }else if(j<5300){
    float n=float(j-4300);
    float a=mod(n,20.)*.31416;
    float h=floor(n/20.);
    float x=h>24.?-1.:1.;
    p=vec2(x*795.+71.*sin(t*1.14+x+h*.04)+12.*cos(a),-531.+mod(h,25.)*46.+25.*sin(a));
    light=.45*(smoothstep(8.,11.,t)-smoothstep(20.,25.,t))*.7;
 }else if(j>=8000){
    float id=floor(float(j-8000)/36.);
    float h=fract(sin(id*43.71)*1937.5),k=fract(sin(id*9.78)*372.7);
    float q=t-27.96-h*.84;
    float d=mod(float(j-8000),36.);
    float a=mod(d,3.)-1.,y=floor(d/3.)-6.;
    p=vec2((k-.5)*(1060.+q*395.)+96.*sin(id+t),-160.+h*380.+q*(k*510.-220.)+70.*q*q);
    if(id>216.){
       q=t-16.-h*10.;
       p=vec2((k-.5)*1750.+106.*sin(t+id),-220.+q*(60.+k*84.));
    }
    p+=turn(t*(.79+k)+id)*vec2(5.*a*cos(y*.24)+.14*y*y,5.*y-3.*abs(a))*(.6+h);
    size=5.+h*6.;
    light=smoothstep(0.,.27,q)*(1.-smoothstep(2.,5.,q))*(.22+.56*k);
 }else{
    float n=float(j-5300),id=floor(n/90.);
    float a=mod(n,9.)-4.,h=floor(mod(n,90.)/9.);
    p=turn(t*.16+id*2.414)*vec2(496.+220.*cos(id*12.),240.);
    p+=turn(t*1.3+id)*vec2(a*(9.-h)*cos(t+id),h*11.);
    light=(smoothstep(16.,19.,t)-smoothstep(31.,33.,t))*(.2+.68*step(2.,a));
    size=8.;
 }
 if(j>=1000&&j<1900&&t<2.){
    float a=u*6.283;
    p=vec2(223.*cos(a),-308.+38.*sin(a))+turn(a)*vec2((1.-smoothstep(.0,1.6,t))*v*1140.,0.);
    light=smoothstep(0.,.65,t)*(1.-smoothstep(1.2,2.,t));
 }
 if(j<1000 && t>28.&&t<31.){
    float q=t-28.;
    p=turn(u*6.283)*vec2(q*(130.+v*750.),35.);
    light+=.61*(1.-smoothstep(1.,3.,q));
 }
 if(t>43.&&j<1000){
   float lift=smoothstep(51.,58.,t);
   light*=.42+lift*1.68*exp(-abs(p.x)*.003);
 }
 if(t>43.&&j>=1900&&j<4300){
   float id=float((j-1900)/120);
   float k=fract(id*.618);
   float lift=smoothstep(57.+k*2.,66.+k*3.,t);
   vec2 q=vec2(float(j%6)-2.5,float((j-1900)%120/6)-9.5);
   p=vec2((k-.5)*1790.+180.*sin(t*.83+id)*lift,429.+41.*sin(id)-1120.*lift);
   p+=turn(id*.3+lift*6.+1.3)*vec2(q.x*5.*cos(q.y*.158)+q.y*q.y*.11,q.y*4.-abs(q.x)*3.);
   light=.38*smoothstep(43.,46.,t)*(.55+smoothstep(50.,56.,t));
 }
 if(j>=8000&&j<19340&&t>57.){
    float id=float(j-8000);
    float s=smoothstep(57.+w*3.,63.+w*3.,t);
    float col=floor(u*8.)-3.5;
    vec2 window=vec2(232.*col+(v-.5)*171.,450.-f*754.-136.*sqrt(max(0.,1.-4.*(v-.5)*(v-.5))));
    p=mix(vec2(1080.*sin(id),630.+400.*w),window,s);
    p.x+=116.*sin(t*3.+id)*(1.-s);
    size=4.+3.*v;
    light=.54*smoothstep(57.,60.,t)*(1.-smoothstep(64.,67.,t))*max(step(.94,f),step(.44,abs(v-.5)));
 }
 if(j>=1900&&j<4300&&t>71.){
    float id=float((j-1900)/120);
    float a=t-71.;
    p=vec2((id-10.)*39.+48.*sin(a*4.+id),264.-a*(392.+12.*id));
    vec2 q=vec2(float(j%6)-2.5,float((j-1900)%120/6)-9.5);
    p+=turn(id*.3+a)*vec2(q.x*4.*cos(q.y*.158)+q.y*q.y*.10,q.y*3.-abs(q.x)*2.);
    light=.68*smoothstep(.32,.64,a);
 }
 ink=mix(vec3(.83,.86,1.),vec3(1.,.62,.15),float((j>=1000&&j<1900)||(j>=4300&&j<5300)||j>=19340||f>.83))*light*smoothstep(.1,1.6,t)*(1.-smoothstep(71.1,72.,t));
 gl_Position=vec4(p.x/960.,-p.y/540.,0,1);
 gl_PointSize=size*pixels;
 slot=floor(f*13.)+2.;
 if(light<.01)gl_Position.x=4.;
}
