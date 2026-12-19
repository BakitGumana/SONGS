// Raindance • Dave & Tems — seconds relative to the 02:15 cut.
// Each phrase is typed through its vocal accents. A pipe splits the words.
const score=[
[0,'const iWanna = takeYouBack(', 'i|Wanna|takeYou|Back',[0,.08,.25,.54]],
[.74,'  "to a time, back to a trip"', 'to a|time,|back|to a|trip',[0,.29,.56,.82,1.15]],
[2.18,');'],
[2.36,'you.hadThatWhiteWine(', 'you.|hadThat|White|Wine',[0,.23,.56,.82]],
[3.44,'  "that I never got to sip"', 'that I|never|got|to|sip',[0,.23,.52,.7,.94]],
[4.61,');'],
[4.73,'and.dinnerWasRuined(', 'and.|dinner|Was|Ruined',[0,.16,.45,.63]],
[5.52,'  "cause you never got to pick"', 'cause you|never|got to|pick',[0,.23,.53,.86]],
[6.54,');'],
[6.63,'i.knowThatEverybody(', 'i.|knowThat|Every|body',[0,.15,.48,.78]],
[7.62,'  "tell me that I’m sick"', 'tell me|that|I’m|sick',[0,.34,.49,.71]],
[8.57,'); // cause…'],
[8.93,'function theWay() {','the|Way',[0,.25]],
[9.7,'  const myMind = [','my|Mind',[0,.42]],
[10.72,'    "falling in a way",','falling|in|a|way',[0,.85,1.07,1.33]],
[13.1,'    "in my heart"','in|my|heart',[0,.25,.62]],
[14.18,'  ];'],
[14.34,'  i.know(','i.|know',[0,.34]],
[15.32,'    "you feel the same",','you|feel|the|same',[0,.49,.83,1.04]],
[16.92,'    "when you’re with me"','when|you’re|with|me',[0,.25,.54,.83]],
[18.17,'  );'],
[18.39,'  you.know("I’m all you need");','you.|know|I’m|all|you|need',[0,.29,.51,.83,1.16,1.48]],
[20.63,'  return "you’re where I wanna be";','you’re|where|I|wanna|be',[.12,.43,.68,.98,1.6]],
[22.78,'}'],
[22.93,'my.darling("can’t you see?");','my.|darling|can’t|you|see',[0,.33,.97,1.36,1.82]],
[25.15,'const iLoveYou = async () => {','i|Love|You',[0,.57,1.26]],
]
for(let k=0;k<4;k++){
 const a=26.54+k*4.53
 score.push([a,'  await me.andYou(', 'me.|and|You',[0,.39,.64]],
 [a+1.08,'    "never let me go",','never|let|me|go',[0,.31,.53,.77]],
 [a+2.21,'    "me and you",','me|and|you',[0,.31,.55]],
 [a+3.16,'    "tell me two times");','tell|me|two|times',[0,.19,.38,.63]])
}
const clamp=x=>Math.min(1,Math.max(0,x)),smooth=x=>clamp(x)**2*(3-2*clamp(x))
const {sin,cos,PI,exp}=Math
score.forEach(([t,s,keys,beats],i)=>{
 let end=score[i+1]?.[0]??44, stops=[[0,0]],prev=0
 if(keys)keys.split('|').forEach((w,j)=>{
   let p=s.indexOf(w,prev);if(p<0)return
   let start=Math.max(0,beats[j]-.09)
   if(!j&&p>0)stops.push([Math.max(start,Math.min(.14,.014*p)),p])
   else if(j)stops.push([start,p])
   prev=p+w.length
   stops.push([Math.min(start+.23,beats[j]+.14,(beats[j+1]??(end-t))-.06),prev])
 })
 stops.push([Math.max(0,end-t-.04),s.length])
 // Keep cue boundaries monotonic and provide a short runway for punctuation.
 let lastTime=0
 score[i].stops=stops.map(([a,x])=>[lastTime=Math.min(end-t-.015,Math.max(a,lastTime+(x>0?.042:0))),x])
})
function count(row,age){
 let a=0,b=0
 for(let [end,column] of row.stops){
   if(age<end&&end>a){
     const f=clamp((age-a)/(end-a))
     return b+(column-b)*(.42*f+.58*smooth(f))
   }
   a=end;b=column
 }
 return row[1].length
}
function mixColor(a,b,t){
 const rgb=[1,3,5].map(k=>Math.round(parseInt(a.slice(k,k+2),16)*(1-t)+parseInt(b.slice(k,k+2),16)*t))
 return '#'+rgb.map(n=>n.toString(16).padStart(2,'0')).join('')
}
const ice='#8be5ff',lav='#c7acff',amber='#ffd097',rose='#ff8fa9',fog='#8192ab',paper='#e5efff'
function tokens(s){
 return s.match(/\/\/.*|"[^"]*"?|[a-zA-Z]+|./g)||[]
}
function paint(c,t,W,H){
 const wide=W>H,w=wide?1280:720,h=wide?720:1280
 c.setTransform(W/w,0,0,H/h,0,0)
 const rect=(x,y,a,b,col)=>{c.fillStyle=col;c.fillRect(x,y,a,b)}
 const line=(x,y,a,b,col,l=1)=>{c.strokeStyle=col;c.lineWidth=l;c.beginPath();c.moveTo(x,y);c.lineTo(a,b);c.stroke()}
 const txt=(s,x,y,size,col)=>{c.font=size+'px DM';c.fillStyle=col;c.fillText(s,x,y)}
 const glow=(x,y,r,col)=>{let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'transparent');rect(x-r,y-r,r*2,r*2,g)}
 let i=score.findLastIndex(r=>r[0]<=t),row=score[i],age=t-row[0],n=count(row,age),s=row[1]
 let f=t*20,j=Math.floor(f),beat=((bass[j]||0)*(1-smooth(f-j))+(bass[j+1]||0)*smooth(f-j))/100
 let phase=t<8.93?0:t<25.15?1:2,last=smooth((t-24.5)/1.4),warm=smooth((t-8.25)/1.4)
 const tint=(a,b,d)=>mixColor(mixColor(a,b,warm),d,last)
 let accent=tint(ice,amber,'#efaaff')
 rect(0,0,w,h,'#05080e')
 glow(w*.65,0,w*.9,tint('#102c43','#35202d','#251b48'))
 // A continuous camera track anticipates long lines without snapping on Enter.
 let scroll=0,room=0
 for(let k=0;k<score.length;k++){
   let d=t-score[k][0]
   if(k)scroll+=smooth((d+.085)/.45)
   const span=score[k][1].length
   let until=score[k+1]?.[0]??44
   room=Math.max(room,clamp((span-19)/12)*smooth((d+.55)/.86)*(1-smooth((t-until+.1)/.82)))
 }
 let scale=wide?1.075+.017*sin(.53*t):1.36+.107*sin(t*.58-.65)+.045*sin(t*1.09)+.08*last-.29*room
 let rot=(wide?.008:.059)*sin(.57*t-1.4)+.007*cos(t*1.42)
 let x0=wide?389+6*sin(.31*t):87+12*cos(t*.52)
 let y0=wide?354:606+19*sin(.63*t)
 let pan=0
 for(let k=-12;k<=12;k++){
    let a=Math.max(0,t+.021*k),j=score.findLastIndex(r=>r[0]<=a)
    pan+=Math.max(0,count(score[j],a-score[j][0])*16.8*scale-(w-x0-75))*(13-Math.abs(k))/169
 }
 // Dolly between vocal accents. Smooth the cursor reset across each line break.
 let drift=0, lift=0, focus=0
 if(wide){
   const track=[[0,0],[2,.74],[4.65,.34],[6.35,.86],[8.52,0],[10.8,.72],[13.85,1],[16.7,.42],[18.15,.82],[21.3,.21],[24.62,.95],[26.42,0],[28.83,.82],[31,.36],[33.6,1],[35.65,.12],[38.33,.84],[40.3,.48],[42,1],[44,0]]
   const k=Math.max(1,track.findIndex(r=>r[0]>=t))
   const [start,v]=track[k-1], [end,b]=track[k]
   focus=v+(b-v)*smooth((t-start)/(end-start))
   let cursor=0, weight=0
   for(let m=-24;m<=24;m++){
     const at=Math.max(0,t+m*.015),r=score[score.findLastIndex(q=>q[0]<=at)]
     const wgt=1+cos(PI*m/25)
     cursor+=count(r,at-r[0])*16.8*wgt
     weight+=wgt
   }
   cursor/=weight
   let push=0
   for(const hit of [.54,3.18,6.38,8.93,10.72,13.72,16.36,19.87,22.23,24.75,26.41,28.39,30.33,32.92,34.86,37.45,39.39,41.98,43.7])
     push+=exp(-(((t-hit)/.22)**2))
   scale=1.075+focus*(.94-.34*room)+.064*push
   rot=(.009+.053*focus)*sin(.72*t-1.4)+.012*focus*cos(1.43*t)
   pan=0
   x0=389+focus*(12-.48*cursor+49*sin(.83*t)) - 16*push
   y0=354+focus*(44*sin(.92*t)+18*cos(.43*t))-rot*cursor*scale*.7
   drift=x0-389+235*(scale-1.075)
   lift=y0-354
 }
 c.save();c.translate(x0-pan,y0);c.rotate(rot);c.transform(scale,.012*scale*sin(t),0,scale,0,0)
 // Editor shell, file breadcrumbs and miniature source map.
 let top=wide?-248:-385
 rect(-900,top,2350,wide?482:826,'#0c1018')
 glow(260,0,605,tint('#102034','#291b24','#191c35'))
 rect(-900,top,2350,44,'#121721')
 rect(-900,top+44,2350,32,'#0b0f17')
 rect(-75,top,202,44,'#181f2c')
 rect(-75,top,202,2,accent)
 ;['TS  rain.ts   ×','TS  memories.ts',' #  lyrics.txt'].forEach((s,j)=>txt(s,-55+205*j,top+28,17,j?fog:paper))
 txt('src  ›  feelings  ›  rain.ts  ›  '+['takeYouBack','theWay','iLoveYou'][phase]+'()',-46,top+66,14,fog)
 rect(-720,top,625,740,'#080c13')
 if(wide){
   rect(-334,top,46,532,'#101621')
   rect(-334,top,2,48,accent)
   for(let k=0;k<5;k++){
      c.save(); c.translate(-311,top+25+45*k)
      c.strokeStyle=k?fog:paper;c.lineWidth=1.6
      if(!k){c.strokeRect(-8,-9,12,15);c.strokeRect(-4,-5,12,15)}
      if(k==1){c.beginPath();c.arc(-2,-2,7,0,PI*2);c.stroke();line(3,3,10,10,fog,2)}
      if(k==2){line(-5,-7,-5,7,fog);line(-5,2,6,-6,fog);for(let [x,y] of [[-5,-8],[-5,8],[6,-7]]){c.beginPath();c.arc(x,y,2.7,0,PI*2);c.stroke()}}
      if(k==3){c.beginPath();c.moveTo(-6,-9);c.lineTo(8,0);c.lineTo(-6,9);c.closePath();c.stroke()}
      if(k==4)for(let [x,y] of [[-8,-8],[-8,2],[2,2],[3,-9]])c.strokeRect(x,y,6,6)
      c.restore()
   }
   txt('EXPLORER',-271,top+26,12,paper);txt('···',-130,top+26,16,fog)
   txt('v RAINDANCE',-276,top+61,14,paper)
   txt('v src',-259,top+92,14,fog)
   rect(-287,top+102,191,28,'#203046')
   line(-250,top+101,-250,top+189,'#243046')
   ;['rain.ts','memories.ts','lyrics.txt','package.json'].forEach((a,j)=>{
     let x=j==3?-256:-239,y=top+121+29*j
     txt(['TS','TS','≡','{}'][j],x,y,12,[ice,ice,fog,'#82d3b4'][j]);txt(a,x+25,y,14,j?fog:paper)
   })
   txt('M',-117,top+121,12,amber)
   line(-287,top+410,-95,top+410,'#243243')
   txt('› OUTLINE',-274,top+431,12,fog);txt('› TIMELINE',-274,top+458,12,fog)
   rect(-334,top+516,1090,23,'#16314b')
   txt('  main*    0 errors',-312,top+532,11,paper)
   txt('Ln '+(i+1)+', Col '+(1+Math.floor(n))+'    Spaces: 2    UTF-8    LF    TypeScript    Go Live',254,top+532,11,paper)
 }
 rect(629,top+77,116,332,'#080d15')
 for(let k=0;k<score.length;k++){
    let mx=638,my=top+91+k*6
    for(let part of tokens(score[k][1])){
       if(part.trim())rect(mx,my,part.length*2.48,2.5,(part.startsWith('"')?amber:part.length>5?lav:ice)+(k>i?'25':'92'))
       mx+=part.length*2.6
    }
 }
 rect(631,top+81+Math.max(0,scroll-3)*6,102,38,accent+'20')
 rect(638,top+91+scroll*6,90,2,accent)
 c.save();c.beginPath();c.rect(-94,top+78,722,wide?335:646);c.clip()
 let cy=(i-scroll)*49
 let activeY=cy-(i?49:0)*(1-smooth(age/.19))
 for(let guide=0;guide<2;guide++){
   let start=guide?25.15:8.93
   if(t>start)line(guide*33+7,-250,guide*33+7,cy,'#829cb128')
 }
 rect(-91,activeY-31,719,46,'#73bfff15');rect(-92,activeY-31,2,46,accent)
 let sheen=c.createLinearGradient(-60,0,615,0)
 sheen.addColorStop(0,accent+'19');sheen.addColorStop(.9,accent+'00')
 rect(-89,activeY-31,713,46,sheen)

 for(let k=Math.max(0,i-10);k<=i;k++){
   let y=(k-scroll)*49,live=k==i
   c.globalAlpha=live?1:Math.max(.16,1-.21*smooth(age/.25)-.116*Math.max(0,scroll-k))
   if(!live&&Math.abs(y)>213)continue
   c.filter=live?'none':'blur('+(.12+(1.58+focus*1.35)*smooth((Math.abs(y-activeY)-8)/110)).toFixed(2)+'px)'
   txt(String(k+1).padStart(2,' '),-64,y,17,live?paper:fog)
   let p=0,full=score[k][1]
   for(let a of tokens(full)){
     let col=a.startsWith('"')?amber:a.startsWith('//')?'#7fbaa6':/^(const|return|function|async|await)$/.test(a)?rose:/^[a-z]/i.test(a)?(full[p-1]=='.'||full[p+a.length]=='('?lav:ice):'#efde9a'
     let part=live?a.slice(0,Math.max(0,Math.floor(n)-p)):a
     if(live&&part){c.shadowBlur=9;c.shadowColor=col+'80'}
     txt(part,p*16.8,y,28,col)
     if(live&&n>=p&&n<p+a.length){
       c.save();c.globalAlpha=smooth(n%1)
       txt(a[Math.floor(n)-p],Math.floor(n)*16.8,y+3*(1-n%1),28,col);c.restore()
     }
     p+=a.length;c.shadowBlur=0
   }
 }
 c.filter="none";c.globalAlpha=1
 let x=n*16.8+2
 c.save();c.globalAlpha=.28+.72*smooth(age/.07)
 c.shadowColor=accent;c.shadowBlur=11
 rect(x,cy-25,2.5,33,paper);c.restore()
 if(n>1&&n<s.length&&s.length>8&&s.trim()[0]!='"'&&s.slice(0,n).split('"').length%2){
    let fade=smooth((age-.04)/.16)*smooth((s.length-n)/3)*smooth(((s.indexOf('"')<0?s.length:s.indexOf('"'))-n)/3)
    c.globalAlpha=fade
    let a=Math.max(0,Math.min(374,x-9,(w-x0+pan-35)/scale-247)),b=cy+24+(1-fade)*8
    rect(a-1,b-1,247,106,'#40546a');rect(a,b,245,104,'#111a28')
    let pick=i%3
    rect(a+2,b+2+pick*24,241,25,'#234267')
    ;[['takeYouBack','hadThatWhiteWine','dinnerWasRuined'],['theWay','myMind','youFeelTheSame'],['meAndYou','neverLetMeGo','iLoveYou']][phase].forEach((key,j)=>txt('f  '+key,a+10,b+19+j*24,14,j==pick?paper:fog))
    txt('>> accept suggestion',a+10,b+94,13,ice)
 }
 c.restore()
 let term=wide?162:274
 rect(-94,term,837,wide?106:184,'#090e16')
 line(-94,term,740,term,'#293548')
 txt('TERMINAL    PROBLEMS    OUTPUT    DEBUG CONSOLE',-54,term+25,14,fog)
 rect(-54,term+31,66,1,ice)
 c.save();c.beginPath();c.rect(-65,term+31,630,wide?74:89);c.clip()
 for(let q=Math.max(0,i-5);q<=i;q++){
    let y=term+(wide?96:117)+(q-scroll)*(wide?17:21)
    txt('[02:'+String(15+Math.floor(score[q][0])).padStart(2,'0')+']  GET  /lyrics/'+String(q+1).padStart(2,'0')+'   200   '+(8+q%19)+'ms',-54,y,14,q==i?'#81d7b9':'#7187a3')
 }
 c.restore()
 c.restore()
 // Slanted rain, drifting in two depths. Light follows the vocal change.
 for(let j=0;j<106;j++){
   let z=(j%7)/7,py=((j*193+t*(112+238*z))%(h+100))-45,px=(j*331+sin(t*.55+j)*17-py*.12+w)%w
   line(px,py,px-2-z*3,py+14+25*z,'rgba(160,205,251,'+(.04+.14*z*(.35+last))+')',.45+z)
 }
 // Screen reflections move independently of the editor.
 let glass=c.createLinearGradient(0,0,w,h*.45)
 let center=.25+.05*sin(t*.36)+.0002*drift
 for(let [at,a] of [[0,.008],[center-.17,.012],[center-.13,.06],[center-.085,.014],[center,.052],[center+.12,0],[.81,0],[.93,.06],[1,.018]])glass.addColorStop(at,'rgba(172,215,255,'+a+')')
 rect(0,0,w,h,glass)
 let shade=c.createLinearGradient(0,0,0,h)
 for(let [p,a] of [[0,.88],[.2,.22],[.45,0],[.62,0],[.87,.21],[1,.95]])shade.addColorStop(p,'rgba(3,5,10,'+a+')')
 rect(0,0,w,h,shade)
 // Refraction samples a single frozen copy so lenses cannot feed back.
 if(!paint.lens)paint.lens=typeof document==='undefined'?makeSurface(900,900):document.createElement('canvas')
 const lens=paint.lens
 if(lens.width!==w||lens.height!==h){lens.width=w;lens.height=h}
 lens.getContext('2d').drawImage(c.canvas,0,0,w,h)
 for(let j=1;j<=54;j++){
    const z=.5+.5*cos(112.8*j),r=2+7*z**4
    const u=(t*(.009+.025*z)+j*.61803)%1
    const y=h*u+6*sin(j+u*12)+lift*.32*z,x=w*((j*.34357)%1)+9*sin(5*u+j)+drift*(.1+.32*z)
    const gain=smooth(u*12)*smooth((1-u)*10)*(1-.95*smooth((100-Math.abs(y-y0))/64)*smooth((x-260)/120)*smooth((1110-x)/110))
    if(gain<.02)continue
    c.save();c.translate(x,y);c.globalAlpha=gain*.77
    c.beginPath();c.ellipse(0,0,r,1.23*r,-.1,0,PI*2);c.clip()
    c.drawImage(lens,x-r*.6,y-r*1.4,1.2*r,1.4*r,-r,-1.25*r,2*r,2.5*r)
    let g=c.createRadialGradient(-.28*r,-.4*r,0,0,0,1.24*r)
    g.addColorStop(0,'#ffffffa6');g.addColorStop(.17,'#adcce029');g.addColorStop(.62,'#0208116b');g.addColorStop(.84,'#5e8ebd75');g.addColorStop(1,'#e6fcffb4')
    rect(-r,-1.3*r,2*r,2.6*r,g);c.restore()
 }
 const pad=wide?40:40
 if(wide){c.save();c.translate(0,-21)}
 txt('R A I N D A N C E',pad,55,16,paper);txt('DAVE  /  TEMS',pad,80,13,fog)
 txt('Fckn.g4b',w-pad-96,55,19,accent)
 txt('rain.ts',w-pad-62,80,14,fog)
 if(wide)c.restore()
 // Hand-drawn margin accents for time, rain and the layered refrain.
 let cycle=(t-25.15)%4.53
 let strength=t<2.3?sin(t/2.3*PI):t>25.15?smooth(cycle/.4)*(1-smooth((cycle-2.8)/.65)):t>12.7&&t<15?sin((t-12.7)/2.3*PI):0
 if(strength>0){
    c.save();c.translate(w-103,wide?144:285+14*sin(t*2));c.rotate(.17*sin(t*3))
    c.scale(strength*(1+.12*beat),strength*(1+.12*beat))
    c.shadowColor=accent;c.shadowBlur=16;c.lineWidth=3
    if(t<2.3){
       c.beginPath();c.arc(0,0,30,0,2*PI);c.strokeStyle=ice;c.stroke()
       line(0,0,0,-22,ice,3);line(0,0,15*sin(t*4),-15*cos(t*4),ice,3)
    }else{
       c.beginPath();c.moveTo(0,25);c.bezierCurveTo(-62,-11,-19,-45,0,-19);c.bezierCurveTo(19,-45,62,-11,0,25)
       c.fillStyle='#fb809f';c.fill();c.strokeStyle='#ffe2e9';c.stroke()
    }
    c.restore()
 }
 // Two vocal tracks in the last refrain.
 if(t>25.3){
   c.save();if(wide)c.translate(312,-16)
   let q=(t-25.3)%4.53
   c.globalAlpha=smooth(q/.57)*(1-smooth((q-3.48)/1.05))*.85
   rect(w/2-159,h-155,318,60,'#080c16dc')
   let words=['I','LOVE','YOU']
   for(let j=0;j<3;j++){
     let u=smooth((q-j*.54)/.43)
     c.save();c.globalAlpha*=.26+.74*u
     c.shadowBlur=14*u;c.shadowColor=lav
     txt(words[j],w/2+[-102,-60,34][j],h-116+8*(1-u),25,lav)
     c.restore()
   }
   c.restore()
 }
 if(wide){c.save();c.translate(0,28)}
 let seconds=135+Math.floor(t)
 txt('0'+Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0'),pad,h-42,15,paper)
 txt('02:59',w-pad-46,h-42,15,fog)
 for(let j=0;j<88;j++){
    let v=2+bass[j*10]/100*15+exp(-Math.abs(j-t*2)*.65)*(5+beat*13)
    rect(pad+68+j*(w-2*pad-135)/88,h-48-v/2,2,v,j/88<t/44?accent:'#354358')
 }
 if(wide)c.restore()
 rect(0,0,w,h,'rgba(1,3,8,'+Math.max(1-smooth(t/.28),smooth((t-43.6)/.4))+')')
}
