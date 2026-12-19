#version 330
in vec3 xyz,normal;
in vec4 attr;
uniform vec4 timing;
uniform float pixels,side;
flat out float slot;
out vec3 ink;
mat2 roll(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 float t=timing.x,kind=normal.y,mat=normal.z,value=normal.x;
 float pose=attr.y,u=attr.z,v=attr.w,detail=attr.x;
 bool up=pose<.5,fall=pose>.5&&pose<1.5,land=pose>1.5;
 float dissolve=smoothstep(28.14,28.88,t-.18*u);
 float rebuild=smoothstep(38.68,39.15,t-.1*v);
 float form=smoothstep(.45,3.5,t-u*.47);
 float rise=smoothstep(58.7,60.7,t-u*.33);
 float end=smoothstep(68.,71.4,t-v*.48);
 float weight=up?form*(1.-dissolve):(fall?dissolve*(1.-rebuild):rebuild);
 float f=up?1.-form+dissolve:(fall?1.-dissolve+rebuild:1.-rebuild);
 if(t>55.){
   weight=up?rise*(1.-end):(land?1.-rise:0.);
   f=up?.12*(1.-rise)+end:.1*rise;
 }
 vec3 p=xyz;
 float span=abs(p.x),sg=sign(p.x);
 float journey=clamp((t-28.)/11.,0.,1.);
 float scale=up?1.61+.087*cos(t*.69)+.33*(1.-form):(fall?1.42+.09*sin(3.*journey):1.68);
 float a=up?.19*sin(.54*t):.08*cos(t*.81);
 vec2 head=up?vec2(1.,-151.):(fall?vec2(-84.,-116.):vec2(-8.,-112.));
 if(kind==1.){
    float root=up?70.:110.;
    float d=clamp((span-root)/480.,0.,1.);
    float lag=.9*d+xyz.y*.002;
    float flap=.103*sin(2.05*t-lag+sg*.25)+.029*sin(t*4.4-lag);
    float wilt=smoothstep(16.,22.,t)*(.13-.11*sg);
    float fold=smoothstep(22.,28.,t);
    float sweep=up?flap+.96*(1.-smoothstep(1.65,5.8,t))+wilt+.72*fold:(fall?.12*sin(t*1.8)+.61*smoothstep(33.,38.,t)*step(0.,sg):.034*sin(2.*t)+step(0.,sg)*.30*(1.-smoothstep(51.,59.,t)));
    if(t>55.&&up)sweep=flap+.84*(1.-smoothstep(59.,65.,t));
    if(abs(detail)>90.)p.y+=d*2.5*sin(t*2.+detail*.23);
    vec2 shoulder=vec2(sg*root,up?-120.:0.);
    if(fall){
        shoulder=vec2(sg*70.,-120.);
        sweep=-.32+.09*sin(2.2*t-lag)+.50*(1.-smoothstep(28.,30.,t))+.42*smoothstep(34.,38.,t)*max(0.,sg);
    }
    if(land){
       shoulder=vec2(sg<0.?-78.:61.,-3.);
       float flex=smoothstep(0.,200.,abs(p.x-shoulder.x))*(1.-smoothstep(15.,179.,p.y));
       sweep*=flex;
       if(sg<0.)sweep-=.055*flex*sin(1.43*t-lag);
    }
    if(up) p.x-=sg*d*72.*fold;
    p.xy=shoulder+roll(sg*sweep)*(p.xy-shoulder);
    if(land)d*=.26;
    p.z+=d*(85.*sin(t*1.81-lag)+15.*sin(xyz.y*.03));
    p.xz=vec2(shoulder.x,0.)+roll(sg*(up?.21*sin(1.67*t-lag):(land?.01:.09)))*(p.xz-vec2(shoulder.x,0.));
    if(up)p.y+=d*8.*sin(t*2.8+span*.041);
 }else if(kind==2.){
    if(up){
       float reach=smoothstep(16.,21.,t)-smoothstep(22.,25.,t);
       float bind=smoothstep(-119.,-39.,xyz.y)*smoothstep(49.,104.,span);
       vec2 joint=vec2(74.*sg,-90.);
       vec2 elbow=vec2(99.*sg,-25.);
       vec2 local=elbow+roll(-sg*.45*reach*smoothstep(-46.,0.,xyz.y))*(p.xy-elbow);
       p.xy=mix(p.xy,joint+roll(-sg*(.055*sin(t*1.4)+.76*reach))*(local-joint),bind);
       p.z+=bind*26.;
    }else if(fall){
       // Keep wrists and hands on the forearm. The elbow bends out from
       // the same shoulder socket as the front pose.
       vec2 shoulder=vec2(sg*70.,-104.);
       vec2 elbow=vec2(sg*97.,-42.);
       float reach=.28+.09*sin(journey*5.+sg);
       vec2 local=elbow+roll(sg*.14*smoothstep(-57.,-18.,xyz.y))*(p.xy-elbow);
       float bind=smoothstep(-118.,-55.,xyz.y)*smoothstep(45.,96.,span);
       p.xy=mix(p.xy,shoulder+roll(-sg*reach)*(local-shoulder),bind);
       p.z+=bind*13.;
       value*=1.+.35*bind;
    }
 }else if(kind==0.){
    float hem=smoothstep(-45.,229.,p.y);
    if(up)p.y+=hem*16.*smoothstep(4.,9.,t);
    if(fall){
       p.x+=hem*hem*(115.+18.*sin(t*1.9+p.y*.02));
       p.y-=hem*(59.+18.*sin(t*2.+p.x*.019));
    }
    p.z+=hem*10.*sin(t*2.4+p.x*.027);
    p.x+=hem*(10.*sin(2.*t+p.y*.021)+7.*sin(3.3*t+detail))* (land?.14:1.);
    p.y+=hem*6.*sin(1.5*t+p.x*.03)*(land?0.:1.);
 }else if(kind<4.5){
    if(land){
      vec2 neck=vec2(-12.,-73.);
      float nod=smoothstep(51.,57.,t);
      float bind=smoothstep(-19.,14.,neck.y-p.y);
      p.xy=neck+roll((.34-.72*nod)*bind)*(p.xy-neck);
    }
 }else{
    weight=up?smoothstep(0.,1.12,t-.31*v)*(1.-smoothstep(28.05,29.8,t-v*.25)):0.;
    if(t>55.&&up)weight=smoothstep(59.,63.,t)*(1.-end);
    f=1.-weight;
    p.y+=(1.-rise)*smoothstep(10.,16.,t)*8.*sin(4.*t+detail*3.);
    p.xy+=pow(max(0.,min(t-28.,59.-t)),1.2)*roll(detail)*vec2(335.+u*465.,v*210.);
    float piece=floor(2.55*detail);
    p.xy+=smoothstep(17.,28.,t)*(1.-rise)*vec2(10.*cos(3.*piece),11.*sin(7.*piece));
    p.y+=8.*sin(2.2*t);
 }
 if(kind==4.){f=0.;if(weight<.65)weight=0.;}
 if(up){
    float headMask=1.-smoothstep(36.,78.,length(xyz.xy-head));
    p.x+=headMask*15.*sin((t-10.)*.82)*(smoothstep(10.,12.,t)-smoothstep(16.,18.,t));
    p.y+=headMask*25.*smoothstep(22.,26.,t)*(1.-rise);
    if(kind<4.5){
      float lean=smoothstep(22.,28.8,t)*(1.-rise);
      p.yz=roll(.56*lean)*p.yz;
      p.xy=roll(-.32*lean+.055*sin(t*3.)*(smoothstep(16.,18.,t)-smoothstep(22.,24.,t)))*p.xy;
    }
 }
 if(!up)f*=.21;
 if(up&&t>27.&&t<55.)f*=.25;
 if(fall){
    // Pitch the whole figure around the chest before the camera roll.
    if(kind==4.)p.z=81.;
    p.yz=vec2(-68.,40.)+roll(.23+.095*sin(4.*journey))*(p.yz-vec2(-68.,40.));
 }
 p.xz=roll(a)*p.xz;
 p.xy*=scale*1750./(1750.-p.z);
 if(up){
    p.y+=88.-72.*smoothstep(4.,10.,t)+14.*sin(t*1.08)+49.*(1.-form);
    if(t>55.){
       p.y+=126.-239.*smoothstep(59.,70.,t);
       p.xy*=1.-.26*smoothstep(64.,71.,t);
    }
    p.x+=25.*sin(t*.68);
 }else if(fall){
    p.xy=roll(-.31-.28*sin(journey*3.14)+.085*sin(t*1.25))*(p.xy);
    p.y+=-100.+184.*journey+34.*sin(t*1.66)+145.*smoothstep(28.,30.,t)-185.*smoothstep(30.,32.,t)+146.*smoothstep(38.,39.,t);
    p.x+=62.*cos(t);
 }else{
    p.y+=89.+115.*exp(-6.*max(t-39.,0.))*sin(max(t-39.,0.)*8.);
 }
 p.xy+=f*roll(.46*t+v)*vec2((u-.5)*1930.,(v-.5)*1320.);
 float gleam=exp(-abs(xyz.x*.003+sin(t*1.4))*7.);
 vec3 white=vec3(.94,.94,1.),gold=vec3(1.,.72,.235),crimson=vec3(.92,.018,.068);
 vec3 dye=mat>1.5?gold:(mat>.5?crimson:white);
 if(kind==1.)dye=mix(dye,gold,.77*(smoothstep(9.,13.,t)-smoothstep(15.,17.,t))*(.43+gleam*.55));
 if(up&&kind==1.){
    float shine=exp(-abs(span-85.*(t-10.))*.019);
    dye=mix(dye,gold,shine);
    value+=.4*shine;
 }
 float blessing=smoothstep(50.,56.,t);
 if(t>43.) {
    value*=1.-.43*(smoothstep(44.,49.,t)-blessing);
    dye=mix(dye,gold,blessing*(.23+.45*gleam));
    value+=blessing*.24;
 }
 float alpha=weight*(1.-smoothstep(71.2,72.,t));

 if(side>.5){
   if(!land||kind==4.)alpha=0.;
   p.y=786.-p.y;
   p.x+=5.*sin(p.y*.24+t*4.);
   alpha*=.43*clamp((540.-p.y)/145.,0.,1.)*(.69+.31*sin(p.y*1.3));
 }
 ink=dye*value*alpha*(.99+.28*gleam+.11*timing.y);
 slot=(kind==4.)?-1.:clamp(floor(2.+value*11.+v*2.),1.,15.);
 gl_Position=vec4(p.x/960.,-p.y/540.,-p.z/1700.,1.);
 gl_PointSize=pixels*(kind==4.?9.5:8.8);
 if(alpha<.015)gl_Position.x=5.;
}
