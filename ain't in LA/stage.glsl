#version 330
uniform vec4 clock4;
in vec2 uv;
out vec4 frag;
float hash(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711,.00583))));}
void main(){
 float t=clock4.x,b=clock4.y,h=clock4.w;
 vec2 p=uv*vec2(1.778,1.);
 float drop=smoothstep(25.,29.,t)-smoothstep(42.,45.,t);
 float veil=smoothstep(12.,17.,t)-smoothstep(24.,28.,t)+smoothstep(42.,46.,t)-smoothstep(52.,55.,t);
 float r=length(p);
 vec3 red=vec3(.95,.012,.092),silver=vec3(.78,.85,1.);
 vec3 c=vec3(.015,.016,.022)+silver*.068*exp(-2.8*r*r);
 float ray=sin(p.x*4.+p.y*2.+sin(t*.73)*3.);
 c+=silver*(.028+.05*h)*pow(abs(ray),18.)*(1.-drop);
 c+=red*drop*(.09+.15*b)*exp(-1.25*r);
 for(int i=0;i<3;i++){
  float n=float(i);
  float v=p.y+.24*sin(3.8*p.x+t*.87+n*.26)+.21*cos(t*.58+n+p.x*2.5)+.16;
  float pleat=v*24.+3.*sin(v*10.+p.x*3.+t);
  c+=silver*veil*exp(-abs(v)*6.)*(.02+.17*pow(abs(cos(pleat)),12.));
  float laser=abs(p.y-(n-1.)*.47-p.x*.36*sin(.82*t+n*2.)-.22*sin(t+n));
  c+=red*drop*(.15*exp(-laser*42.)+.45*exp(-laser*450.));
 }
 float a=atan(p.y,p.x);
 float crack=abs(sin(a*5.+.09*sin(r*22.)+.052*sin(64.*r)+.032*sin(117.*r)));
 c+=red*exp(-crack*45.)*smoothstep(25.,28.8,t-r*.45)*(1.-smoothstep(29.3,30.,t));
 c+=silver*.18*exp(-abs(t-43.4)*5.)+red*.29*exp(-abs(t-29.22)*6.);
 c+=.018*hash(gl_FragCoord.xy+floor(t*24.));
 frag=vec4(c*max(.28,1.-.18*r*r)*smoothstep(0.,2.,t)*(1.-smoothstep(54.,58.,t)),1.);
}
