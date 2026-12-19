#version 330
uniform sampler2D ornament,clouds;
mat2 spin(float q){return mat2(cos(q),sin(q),-sin(q),cos(q));}
uniform vec4 timing;
in vec2 uv;
out vec4 frag;
float line(float d,float w){return exp(-abs(d)/w);}
void main(){
 float t=timing.x,b=timing.y;
 vec2 p=uv*vec2(1.778,1.);
 vec3 pearl=vec3(.68,.72,.85),gold=vec3(1.,.65,.16),red=vec3(.71,.015,.064);
 float land=smoothstep(38.,39.4,t);
 float fall=smoothstep(27.6,28.12,t)*(1.-land);
 float ruin=smoothstep(16.,22.,t)*(1.-land);
 float palace=smoothstep(3.8,7.,t)*(1.-smoothstep(27.8,29.4,t));
 float x=abs(p.x+.07*sin(t*.44));
 float arch=length(vec2(x-.9,max(0.,p.y-.13)));
 float pillar=abs(x-1.49);
 float column=step(pillar,.107)*(.1+.073*sin(x*209.));
 float r=length(p),a=atan(p.y,p.x);
 float rose=line(r-.78,.005)+line(r-.838,.005)+line(sin(14.*a+t*.36),.034)*step(r,.78);
 rose+=line(length(vec2(r*cos(mod(a+.03*t,.4488)-.2244)-.585,r*sin(mod(a+.03*t,.4488)-.2244)))-.171,.004);
 float window=column+.16*(line(arch-.58,.008)+line(arch-.635,.009))+.172*rose;
 float spot=exp(-abs(p.x+.12*sin(t*.83))*3.3/(1.3-p.y));
 float fog=sin(12.*p.y+t*.76+2.*sin(4.*p.x+t*.46));
 vec3 hue=mix(mix(pearl,gold,smoothstep(7.,11.,t)),red,ruin);
 vec3 c=hue*(.51*window*palace+(.036+.021*b)*spot+.038*pow(abs(fog),4.)*(1.-p.y)*.5);
 c+=red*line(sin(5.*a+.1*sin(40.*r)+.07*cos(71.*r)),.051)*.52*ruin*palace*.53;
 float elapsed=t-28.12;
 if(elapsed>0.)c+=gold*line(r-1.93*elapsed,.028)*exp(-elapsed*1.8);
 c+=gold*.17*exp(-abs(elapsed)*8.);
 float eclipse=length(p-vec2(-.018,.13));
 float broken=smoothstep(-.5,.2,sin(6.*a+.5)+.36*sin(11.*a));
 c+=gold*land*broken*(line(eclipse-.628,.007)*1.3+.51*line(eclipse-.625,.065));
 if(p.y<-.724){
   float wave=length(vec2(p.x*.48,(p.y+.724)*3.));
   c+=gold*land*(.12*line(p.y+.726,.01)+.23*line(wave-mod((t-38.)*.69,1.5),.023));
 }
 float collapse=smoothstep(27.92,29.7,t);
 float holy=smoothstep(3.7,6.,t)*(1.-collapse);
 float sky=smoothstep(9.,13.,t)*(1.-collapse);
 float m=abs(p.x);
 float y=p.y+collapse*(1.-smoothstep(58.,64.,t))*(1.+fract(sin(floor(m*7.))*346.2));
 float cell=mod(m+.055,.43)-.215;
 float vault=length(vec2(abs(cell)+.18,max(0.,y-.45+.18*m)));
 float pane=line(vault-.357,.005)+.5*line(vault-.332,.005);
 pane+=step(vault,.35)*(.35*line(cell,.004)+.4*line(sin(y*16.)+cos(cell*40.),.05));
 float col=abs(m-1.51+.04*sin(.42*t));
 float flutes=step(col,.117)*(.5+.48*cos(col*180.))+.8*line(col-.119,.006);
 float ray=abs(p.x+.18*sin(.6*t))-.52*(1.2+p.y);
 float shafts=0.;
 for(int i=0;i<4;i++){
   float k=float(i);
   shafts+=line(ray-.235*k+.07*sin(.7*t+k),.056+.025*sin(t+k))*(1.-smoothstep(22.+k,23.+k,t));
 }
 c+=hue*holy*(.28*pane+.16*flutes+.14*shafts+.11*rose);
 c+=pearl*line(p.x,.04+.16*(1.-p.y))*.17*(1.-smoothstep(4.,7.,t));
 float ring=.59+.045*sin(t*.62)-.48*smoothstep(22.,27.8,t);
 c+=gold*sky*(line(r-ring,.006)+.6*line(r-ring-.05,.004))*(.16+.19*abs(sin(8.*a+t)));
 c+=mix(gold,red,ruin)*sky*(.47*line(r-.594,.013)+.15*line(r-.6,.084));
 c*=1.-.68*ruin*smoothstep(.75,1.99,r);
 float lane=floor((p.x+2.)*48.);
 float speed=fract(sin(lane*347.)*387.92);
 float streak=fract(y*.55-t*(.35+speed)+speed*8.);
 c+=fall*pearl*.27*pow(streak,8.)*line(fract((p.x+2.)*48.)-.5,.054)*speed;
 float cloud=sin(4.*p.x+2.*sin(5.*p.y-2.*t))+sin(p.y*8.-3.*t+sin(8.*p.x+t));
 c+=fall*vec3(.052,.045,.092)*smoothstep(.13,1.83,cloud);
 for(int i=0;i<3;i++){
   float d=fract((t-28.)*.34+float(i)/3.);
   float dist=length(vec2(p.x,p.y*2.1+2.5-5.*d));
   c+=gold*fall*broken*line(dist-.32-d*1.54,.009)*.58*sin(3.14159*d);
 }
 c+=vec3(.63,.58,.49)*exp(-abs(t-28.12)*16.);
 float night=smoothstep(43.,49.,t);
 float dawn=smoothstep(50.6,56.8,t);
 float lift=smoothstep(58.,65.,t);
 float zen=smoothstep(64.8,70.8,t);
 float curtain=1.-smoothstep(68.8,71.9,t);
 c*=1.-.88*night;
 if(t>38.){
    vec3 sun=vec3(1.,.76,.37),mist=vec3(.46,.51,.74);
    vec2 lamp=vec2(-.03+.09*sin(.46*t),1.17-.32*lift);
    vec2 delta=p-lamp;
    float range=length(delta);
    float theta=atan(delta.x,-delta.y);
    float rayAngle=theta+.028*sin(t*.84);
    float shaft=.34+.29*cos(27.*rayAngle+.4*sin(t))+.17*sin(57.*rayAngle-.4*t)+.09*sin(113.*rayAngle+t);
    float cone=exp(-abs(theta)*3.8);
    float curtainLight=dawn*cone*(.52+shaft)*exp(-.6*range);
    float haze=sin(p.x*5.+t*.33+sin(11.*p.y))+sin(12.*p.y+t*.61+sin(p.x*7.+t*.23))+.39*cos(p.x*19.+p.y*22.+t);
    c+=mist*(.028+.032*night)*smoothstep(.05,2.3,haze)*land;
    c+=sun*curtainLight*(1.12+.13*haze);
    c+=sun*dawn*(.55*exp(-range*4.)+.7*line(range-.18*lift,.008)*lift);
    c+=dawn*sun*(.4*line(eclipse-.63,.009)+.14*line(eclipse-.63,.08))*(.45+.55*broken);
    c+=lift*sun*(.18*pane+.12*flutes+.065*rose);
    c+=zen*sun*(.54*exp(-1.8*eclipse)+.11*line(sin(22.*a+.5*t),.15));
    if(p.y<-.72){
       float yy=-p.y-.72;
       float ringDist=length(vec2(p.x*.58,yy*3.7));
       float caustic=.6+.4*sin(243.*yy+3.*sin(18.*p.x+t*2.)+4.*t);
       c+=sun*dawn*exp(-abs(p.x+.03*sin(t+yy*83.))*3.9)*caustic*.71;
       c+=sun*.44*line(ringDist-mod(max(t-39.,0.)*.65,1.43),.02)*land*(1.-night);
    }
    c*=curtain;
 }
 // Candlelight, cold moonlight, then the coronation.
 vec3 moon=vec3(.24,.38,.72),sunlight=vec3(1.,.74,.32);
 vec2 z=p+vec2(.018,-.035);
 float v=clamp((t-28.)/11.,0.,1.);
 float storm=smoothstep(22.,29.,t)*(1.-smoothstep(37.,40.,t));
 float opening=1.-smoothstep(3.6,7.8,t);
 float recovery=smoothstep(57.7,64.,t);
 float skyEnd=1.-smoothstep(68.5,71.9,t);
 float skyTime=.018*t+.83*v*v;
 vec2 wind=vec2(.017*t,-skyTime);
 float n=texture(clouds,p*vec2(.29,.37)+wind).r;
 float n2=texture(clouds,p*vec2(.43,.72)-vec2(t*.013,skyTime*1.86)+.067*n).r;
 float mass=smoothstep(.21,.86,.53*n+.47*n2);
 float veil=1.-smoothstep(.68,1.32,abs(p.x));
 float edge=1.-smoothstep(1.32,2.15,r);
 float spark=texture(ornament,spin(t*.019)*p*.244+.5).g;
 vec3 tint=mix(moon,sunlight,dawn);
 vec3 air=moon*(opening+.5*night*(1.-dawn))+vec3(.14,.24,.54)*storm;
 air+=mix(vec3(.16,.18,.33),red,ruin)*holy*.52;
 air+=sunlight*dawn*(.2+.3*lift);
 c+=skyEnd*air*(mass*.43+.11*n2)*(.45+.55*edge);
 c+=skyEnd*(.26+.59*opening+.24*zen)*spark*(.38+.62*n)*mix(pearl,gold,dawn);
 float pulse=.76+.24*b;
 float arcTime=.088*t-.27*max(t-22.,0.)+.21*max(t-29.,0.);
 float dial=smoothstep(7.2,11.,t)*(1.-smoothstep(27.85,29.,t));
 float dialScale=.435+.02*sin(.55*t)+.21*smoothstep(24.,28.,t);
 float marks=texture(ornament,spin(arcTime)*vec2(z.x,-z.y)*dialScale+.5).r;
 float rosette=texture(ornament,spin(-.062*t)*z*.41+.5).b;
 vec3 metal=mix(sunlight,vec3(1.,.105,.035),ruin);
 c+=step(length(z)*dialScale,.5)*metal*marks*dial*(.91+.28*b);
 c+=step(length(z),1.21)*rosette*(1.-.81*dial)*(holy+.69*recovery*skyEnd)*mix(hue,sunlight,recovery)*.27;
 // Light through lancet glass, staggered across the nave.
 float cathedral=(holy+recovery*skyEnd);
 float ribbon=abs(p.x)-.25*p.y;
 float glass=smoothstep(4.+floor(m*2.3)*.44,6.4+floor(m*2.3)*.44,t);
 float beam=.5+.5*cos(14.61*ribbon+sin(t*.55)+.28*n);
 vec3 stained=mix(vec3(.27,.44,.9),vec3(1.,.54,.22),.5+.5*cos(14.61*m+.7));
 stained=mix(stained,metal,max(ruin,recovery));
 c+=cathedral*glass*stained*(.25*pow(beam,4.)*mass+.10*step(vault,.34)*(.24+.76*n2))*(.72+.28*p.y);
 c+=cathedral*pulse*line(abs(p.x)-1.47+.032*cos(.54*t),.008)*metal*.55;
 // Forked storm light crawls on the cloud surface.
 if(t>19.&&t<39.){
    float strike=0.;
    for(int i=0;i<4;i++){
       float id=float(i);
       float age=t-(21.6+4.64*id);
       float env=smoothstep(-.09,.01,age)*(1.-smoothstep(.08,.64,age));
       float xx=(mod(id,2.)<1.?1.:-1.)*(1.22+.26*p.y);
       float twig=texture(clouds,vec2(p.y*.67,id*.233)).r-.5;
       float wire=p.x-xx-.45*twig-.05*sin(p.y*57.+id);
       strike+=env*(line(wire,.007)+.24*line(wire,.12)+.5*mass);
    }
    c+=mix(vec3(.95,.08,.12),vec3(.48,.65,1.),fall)*strike*.67;
 }
 if(t>38.){
    vec3 mistColor=mix(moon,sunlight,dawn);
    float groundMist=line(p.y+.63+.21*(n-.5),.11);
    c+=skyEnd*land*mistColor*groundMist*mass*.43;
    if(p.y<-.718){
       vec2 floorP=vec2(.41*p.x,3.2*(p.y+.72));
       float fissure=sin(7.*atan(floorP.y,floorP.x)+1.8*n2+sin(40.*length(floorP))*.15);
       c+=gold*line(fissure,.05)*exp(-length(floorP)*1.7)*land*(1.-night);
    }
    float aperture=smoothstep(.0,.21,abs(p.x)-(.06+.52*dawn)+.32*(n-.5));
    c+=skyEnd*dawn*vec3(1.,.79,.46)*smoothstep(.18,1.,p.y)*(.16+.65*mass)*aperture;
    c+=skyEnd*zen*sunlight*(.52*line(eclipse-.58,.031)+.32*line(eclipse-.58,.15));
 }
 c*=.61+.39*edge;
 c*=smoothstep(0.,2.5,t)*(1.-smoothstep(70.3,72.,t));
 frag=vec4(c,1.);
}
