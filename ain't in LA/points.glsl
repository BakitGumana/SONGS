#version 330
uniform vec4 clock4;
uniform float pixels;
in vec4 loc;
in vec4 info;
out vec4 ink;
flat out float slot;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 float t=clock4.x,b=clock4.y,h=clock4.w;
 vec3 p=loc.xyz;
 float val=loc.w,k=info.x,u=info.y,v=info.z,w=info.w;
 float fade=1.,sz=10.;
 vec3 steel=vec3(.86,.91,1.),ruby=vec3(1.,.035,.17);
 vec3 col=steel;
 float skull=smoothstep(29.2,30.6,t)*(1.-smoothstep(42.9,44.7,t));
 float hit=exp(-abs(t-29.23)*4.)+.53*exp(-abs(t-43.35)*3.);
 float phase=t*.49;
 float end=smoothstep(52.,54.5,t);
 vec2 randomPos=vec2((u-.5)*2260.,(v-.5)*1310.);
 float yaw=.276*sin(t*.56-.92);
 float drift=0.;
 if(k<1.5){
  bool dead=k>.5;
  vec2 raw=p.xy;
  float eye=exp(-pow(abs(abs(raw.x)-103.)/47.,2.)-pow(abs(raw.y+62.)/19.,2.));
  float appear=dead?skull:smoothstep(1.2,3.65,t-w*.8);
  float burst=dead?1.-skull:max(1.-appear,skull);
  if(dead && t<29.2)fade=0.;
  if(!dead && t<5.5){
    float gaze=smoothstep(.0,.85,t)*smoothstep(.34,.75,eye);
    burst*=1.-gaze;
    fade=max(gaze,appear);
  }
  float spread=smoothstep(28.93,29.8,t-u*.32)*(1.-smoothstep(42.95,44.8,t-w*.41));
  if(!dead && t>=5.5){burst=spread;fade=1.-smoothstep(.67,1.,spread);}
  if(dead)fade=skull;
  // Rigid rotation around the neck axis. No beat scaling or screen-space shear.
  p.xz=rot(dead?yaw*.62:yaw)*p.xz;
  p.yz=rot(.032*sin(.46*t))*p.yz;
  p.y+=dead?49.:4.;
  col*=.9;
  p.xy+=rot(t*.68+v)*randomPos*burst;
  float sweep=exp(-abs(raw.x*.004+raw.y*.002-sin(t*1.41))*9.);
  col=steel*(.47+val*.91+sweep*.45+.09*b)*clamp(.93-.22*sin(yaw)*raw.x/160.,.66,1.18);
  if(!dead){
   float split=abs(sin(atan(raw.y,raw.x)*4.+.12*sin(length(raw)*.09)+.065*sin(length(raw)*.35)));
   if(split<.082 && t>25.+length(raw)*.006 && t<30.)col=ruby*1.48;
   if(eye>.34 && abs(raw.y+66.)<7.)col=mix(steel,ruby,.58);
   if(t<3.6 && eye>.4){sz+=7.*(1.-smoothstep(1.,3.6,t));col=steel*1.7;}
  }
  fade*=1.-smoothstep(51.7,53.5,t-u*.6);
  p.xy+=randomPos*end;
  sz=9.7+1.3*sweep;
 }else if(k<2.5){
  // Wing hinge rotates in depth; flight slows before the fracture.
  float side=sign(info.w-.5);
  float a=min(t,26.)+max(0.,t-44.);
  p.xz=rot(sign(p.x)*(.60+.53*sin(a*6.4+side)))*p.xz;
  p.xy=rot(.28*sin(a*1.64+side)+.18*side)*p.xy;
  p.xy*=1.+.23*sin(a*1.6+side);
  p.xy+=vec2(side*(572.+110.*sin(a*.81+side)),78.+171.*sin(a*.94+side));
  float emerge=smoothstep(2.9,7.5,t);
  float shatter=smoothstep(29.,30.,t-u*.45)*(1.-smoothstep(43.,45.,t));
  p.xy*=emerge;
  p.xy+=randomPos*shatter;
  fade=emerge*(1.-shatter)*(1.-end);
  col=val<.48?ruby*1.18:steel*(.48+val);
  sz=9.;
 }else if(k<3.5){
  // Orbiting glints, dust and a burst of mirror fragments
  float a=t*(.16+.41*w)+6.283*u;
  float rad=391.+580.*v;
  p.xy=rot(.17*sin(t*.29))*vec2(cos(a)*rad,sin(a)*rad*.61);
  p.z=cos(a)*180.;
  float shard=smoothstep(28.92,29.58,t-.39*v)*(1.-smoothstep(42.9,44.4,t));
  p.xy=mix(p.xy,rot(t*(.13+w*.34))*randomPos*(.16+shard),shard);
  sz=3.+5.*w+shard*(3.+24.*w*w);
  fade=(.13+.71*shard)*(.65+.45*sin(t*2.+u*7.))+.08*b;
  col=u>.8?ruby:steel;
  p.xy*=1.-end;
  fade*=1.-end;
 }else if(k<4.5){
  float a=6.283*u+t*.31;
  p.xy=rot(-.41+.27*sin(.4*t)+v*.9)*vec2(595.*cos(a),161.*sin(a));
  sz=5.5;
  col=v>.7?ruby:steel;
  fade=.65*smoothstep(.9,3.,t)*(1.-smoothstep(22.,27.,t))*(.42+.5*cos(a+t));
 }else if(k<5.5){
  p.y+=-348.+20.*sin(t*2.);
  p.xz=rot(yaw*.62)*p.xz;
  p.x+=drift;
  p.xy+=randomPos*(1.-skull);
  sz=10.;fade=skull;
  col=val>.7?steel:ruby;
 }else if(k<6.5){
  float q=smoothstep(52.,54.4,t-u*.43);
  float explode=smoothstep(56.4,57.9,t-v*.33);
  p.xy=rot(.33*sin(t*2.))*p.xy*(1.+.09*b);
  p.xy+=rot(t*.71)*randomPos*(1.-q+1.7*explode);
  fade=q*(1.-explode);
  col=val>.37?steel:ruby;
  sz=11.;
 }else if(k<7.5){
  float a=t*(.27+u*.3)+u*6.28;
  vec2 home=p.xy;
  p.xy=vec2(cos(a)*672.,sin(a)*379.)+rot(t+v*4.)*home;
  col=u>.72?ruby:steel;
  fade=smoothstep(5.,8.,t)*(1.-smoothstep(24.,27.,t))+smoothstep(44.,46.,t)*(1.-smoothstep(51.,53.,t));
  sz=8.;
 }
 if(k>7.5 && k<8.5){
   float q=smoothstep(28.98,30.1,t-.4*u)*(1.-smoothstep(42.6,44.75,t-.4*v));
   vec2 target=rot(.3*t+w*6.)*vec2(335.+640.*u,190.*sin(t+v*7.));
   target.y*=.62;
   p.x*=cos(3.*t+w*8.);
   p.xy=rot(t*(1.+w))*p.xy+q*target;
   fade=q*.85;sz=7.;
   col=(val>.5?steel:ruby)*(.51+.39*sin(t*3.+v*15.));
 }
 if(k>8.5){
   p.xy=rot(t*1.7+u*8.)*p.xy+vec2((u-.5)*1970.+81.*sin(t+v*9.),mod(1230.*v+129.*t,1330.)-665.);
   fade=.68*smoothstep(43.1,45.,t)*(1.-smoothstep(50.1,52.8,t));sz=7.;
 }
 if(k>1.5 && k!=5.)p.xy+=hit*vec2(12.*sin(t*90.),9.*cos(t*79.));
 gl_Position=vec4(p.x/960.,-p.y/540.,0.,1.);
 gl_PointSize=sz*pixels;
 slot=clamp(floor(val*13.+1.),1.,14.);
 ink=vec4(col,clamp(fade,0.,1.));
}
