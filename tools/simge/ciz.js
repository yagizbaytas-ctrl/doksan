// Uygulama ikonu çizimleri: oyundaki dokuz röveşata golü. Oyunun kullandığı: torino. Üretmek için: node tools/simge/uret.js
const N=1024,PI=Math.PI,D=PI/180;let g;
const R=(()=>{let s=11;return()=>{s=s*16807%2147483647;return s/2147483647}})();
const yeni=()=>{const c=document.createElement('canvas');c.width=c.height=N;return c};
const lp=(a,b,t)=>a+(b-a)*t,P=(p,q,t)=>[lp(p[0],q[0],t),lp(p[1],q[1],t)];
const koy=(c,f)=>{const n=parseInt(c.slice(1),16);return`rgb(${[n>>16,n>>8&255,n&255].map(v=>Math.min(255,Math.round(v*f)))})`};
const uc=(p,a,l)=>[p[0]+Math.sin(a*D)*l,p[1]-Math.cos(a*D)*l];
const cok=(p,c)=>{g.beginPath();p.forEach(q=>g.lineTo(...q));g.closePath();g.fillStyle=c;g.fill()};
const dai=(x,y,r,c)=>{g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=c;g.fill()};
const dik=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)};
const gec=(...c)=>{const q=g.createLinearGradient(0,0,0,N);c.forEach((x,i)=>q.addColorStop(i/(c.length-1),x));return q};
const isi=(x,y,r,c,a=1)=>{const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c+'00');g.globalAlpha=a;g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.globalAlpha=1};
/* daire zincirinin dış çizgisi: uzuvlar tek parça, kaslı görünür */
const zincir=c=>{const h=new Path2D();for(let i=0;i<c.length;i++){const[x,y,r]=c[i];const d=new Path2D();d.arc(x,y,r,0,7);h.addPath(d);if(i){const[X,Y,Q]=c[i-1],l=Math.hypot(x-X,y-Y)||1,a=Math.atan2(y-Y,x-X),b=Math.acos(Math.max(-1,Math.min(1,(Q-r)/l))),k=new Path2D();
 k.moveTo(X+Math.cos(a-b)*Q,Y+Math.sin(a-b)*Q);k.lineTo(x+Math.cos(a-b)*r,y+Math.sin(a-b)*r);k.lineTo(x+Math.cos(a+b)*r,y+Math.sin(a+b)*r);k.lineTo(X+Math.cos(a+b)*Q,Y+Math.sin(a+b)*Q);k.closePath();h.addPath(k)}}return h};
let IS=[-1,-1],AY=1;/* ışığın geldiği yön */
const par=(c,renk,golge=.76,kay=.42)=>{const h=zincir(c),r=Math.max(...c.map(q=>q[2]));g.fillStyle=koy(renk,golge);g.fill(h);g.save();g.clip(h);g.fillStyle=renk;g.translate(IS[0]*AY*r*kay,IS[1]*r*kay);g.fill(h);g.restore()};
const ekl=q=>{const k=[q[0],q[1]],om=uc(k,q[2],43),b=uc(om,q[3],21),e1=uc(om,q[4],22),e2=uc(om,q[6],22),d1=uc(k,q[8],32),d2=uc(k,q[10],32);return{k,om,b,a1:[om,e1,uc(e1,q[5],21)],a2:[om,e2,uc(e2,q[7],21)],b1:[k,d1,uc(d1,q[9],33)],b2:[k,d2,uc(d2,q[11],33)]}};
const figur=(q,Y)=>{const e=ekl(q),kl=Y.kol||Y.forma;
 const bacak=(b,ay,f,m)=>{const c=x=>f<1?hex(koy(x,f)):x,ax=ay+m,tb=ax+90;/* ayak yönü */
  par([[...P(b[0],b[1],.35),12],[...P(b[0],b[1],.55),12],[...b[1],8.6]],c(Y.ten));
  par([[...b[1],8.2],[...P(b[1],b[2],.35),9.2],[...P(b[1],b[2],.75),6.4],[...b[2],5.6]],c(Y.ten));
  par([[...P(b[1],b[2],.2),9.2],[...P(b[1],b[2],.4),9.4],[...P(b[1],b[2],.78),6.8],[...b[2],6]],c(Y.corap));
  if(Y.serit)par([[...P(b[1],b[2],.2),9.4],[...P(b[1],b[2],.27),9.7]],c(Y.serit));
  const t=uc(b[2],ax+180,5),u=uc(b[2],ax,18),al=uc([0,0],tb,2.2);
  par([[t[0]+al[0],t[1]+al[1],6],[b[2][0]+al[0]*.6,b[2][1]+al[1]*.6,6.6],[u[0]+al[0],u[1]+al[1],4.4]],c(Y.krampon||'#1B1B22'),.6);
  for(const i of[-3,9,15]){const z=uc(b[2],ax,i),y=uc(z,tb,9.4);par([[...uc(z,tb,5),1.8],[...y,1.4]],c(Y.krampon||'#1B1B22'),.6)}
  par([[...b[0],13.6],[...P(b[0],b[1],.35),13.8],[...P(b[0],b[1],.68),14]],c(Y.sort),.78);
 };
 const kol=(a,f)=>{const c=x=>f<1?hex(koy(x,f)):x;par([[...a[0],7.6],[...a[1],6]],c(Y.ten));par([[...a[1],6],[...P(a[1],a[2],.35),6.1],[...a[2],4.3]],c(Y.ten));const el=uc(a[2],Math.atan2(a[2][0]-a[1][0],-(a[2][1]-a[1][1]))/D,4);par([[...a[2],4.4],[...el,5.6]],c(Y.ten));par([[...a[0],10],[...P(a[0],a[1],.8),9]],c(kl))};
 kol(e.a2,.7);bacak(e.b2,q[11],.74,-48);
 par([[...e.om,7.5],[...P(e.om,e.b,.7),7]],Y.ten,.7);
 const gv=[[...uc(e.k,q[2],3),13.6],[...uc(e.k,q[2],22),14.4],[...uc(e.om,q[2],-3),16.8]];par(gv,Y.forma);
 if(Y.cizgi){g.save();g.clip(zincir(gv));g.translate(...e.k);g.rotate(q[2]*D);for(const x of[-13,-1,11])dik(x,-70,6,80,Y.cizgi);g.restore()}
 par([[...uc(e.k,q[2],-1),13.8],[...uc(e.k,q[2],5),13.9]],Y.sort,.78);
 bacak(e.b1,q[9],1,q[12]??-42);
 /* baş: yüzsüz, oyundaki gibi */
 g.save();g.translate(...e.b);g.rotate(q[3]*D);g.scale(1.06,1.06);
 g.beginPath();g.ellipse(0,-2,11,12.8,0,0,7);g.fillStyle=Y.ten;g.fill();g.beginPath();g.ellipse(4.5,6.5,7,5.8,.2,0,7);g.fill();cok([[9,-4],[14.4,2],[9,4.5]],Y.ten);
 g.beginPath();g.moveTo(11,-7.5);g.quadraticCurveTo(8,-18.5,-3,-17.6);g.quadraticCurveTo(-15,-15,-13.2,0);g.quadraticCurveTo(-12,8,-5.4,8);g.lineTo(-3.4,-2.6);g.quadraticCurveTo(3,-4,11,-7.5);g.fillStyle=Y.sac;g.fill();
 dai(-2.4,1.6,2.9,koy(Y.ten,.8));g.restore();
 kol(e.a1,1);return e};
const hex=s=>'#'+s.match(/\d+/g).map(v=>(+v).toString(16).padStart(2,'0')).join('');
const topu=(x,y,r,a=20)=>{g.save();g.translate(x,y);dai(0,0,r,'#CFCBD2');g.beginPath();g.arc(0,0,r,0,7);g.clip();dai(IS[0]*r*.2,IS[1]*r*.2,r*.97,'#FFFFFF');g.rotate(a*D);
 const bes=(m,q,s)=>{const p=[];for(let j=0;j<5;j++){const w=q+j*72*D;p.push([Math.sin(q)*m+Math.sin(w)*r*s,-Math.cos(q)*m-Math.cos(w)*r*s])}return p};
 g.strokeStyle='#1B1B22';g.lineWidth=r*.055;for(let i=0;i<5;i++){const w=i*72*D;g.beginPath();g.moveTo(Math.sin(w)*r*.3,-Math.cos(w)*r*.3);g.lineTo(Math.sin(w)*r*.7,-Math.cos(w)*r*.7);g.stroke()}
 cok(bes(0,0,.36),'#1B1B22');for(let i=0;i<5;i++){const w=(i*72+0)*D,p=[];for(let j=0;j<5;j++){const v=w+PI+j*72*D;p.push([Math.sin(w)*r*1.0+Math.sin(v)*r*.36,-Math.cos(w)*r*1.0-Math.cos(v)*r*.36])}cok(p,'#1B1B22')}
 g.restore()};
const TR=12.5,topYeri=(q)=>{const e=ekl(q),ax=q[9]+(q[12]??-42),o=uc(e.b1[2],ax,15);return uc(o,ax-62,TR+4)};
const sigdir=(q,w,cx,cy,m=1,h=w)=>{const e=ekl(q),t=topYeri(q),n=[[...t,TR],[...e.b,17],[...e.a1[2],9],[...e.a2[2],9],[...e.a1[1],9],[...e.a2[1],9],[...e.b1[1],14],[...uc(e.b2[2],q[11]-48,18),6],[...e.b2[2],10],[...e.k,15],[...uc(e.b1[2],q[9]-42,18),6]];
 const a=Math.min(...n.map(p=>p[0]-p[2])),b=Math.max(...n.map(p=>p[0]+p[2])),c=Math.min(...n.map(p=>p[1]-p[2])),d=Math.max(...n.map(p=>p[1]+p[2])),s=Math.min(w/(b-a),h/(d-c));return{s,m,x:cx-m*s*(a+b)/2,y:cy-s*(c+d)/2}};
/* figürü ayrı katmana çizip kenar ışığı verir */
const koyFig=(q,Y,o)=>{const kat=yeni(),e0=g;if(o.w)Object.assign(o,sigdir(q,o.w,o.cx??512,o.cy??512,o.m||1,o.h));const s=o.s;AY=o.m||1;g=kat.getContext('2d');g.translate(o.x,o.y);g.rotate((o.a||0)*D);g.scale(s*(o.m||1),s);const e=figur(q,Y);
 const M=g.getTransform();const nk=p=>{const z=M.transformPoint(new DOMPoint(...p));return[z.x,z.y]};g=e0;
 const kn=yeni(),b=kn.getContext('2d');b.drawImage(kat,0,0);b.globalCompositeOperation='source-in';b.fillStyle=o.isik;b.fillRect(0,0,N,N);
 const w=o.kenar??9;if(o.hale){for(let i=0;i<40;i++){g.drawImage(kn,Math.cos(i*PI/20)*o.hale,Math.sin(i*PI/20)*o.hale)}}else for(let i=1;i<=w;i++)g.drawImage(kn,IS[0]*i,IS[1]*i);
 g.drawImage(kat,0,0);AY=1;const T=nk(topYeri(q));return{r:TR*s,t:T,ayak:nk(e.b1[2]),ayak2:nk(e.b2[2]),bas:nk(e.b),k:nk(e.k)}};
const vurCiz=(x,y,r,c,n=9,a0=0,a1=360,w=15)=>{g.strokeStyle=c;g.lineCap='round';g.lineWidth=w;for(let i=0;i<n;i++){const a=(a0+(a1-a0)*i/(n-(a1-a0<360?1:0)))*D;g.beginPath();g.moveTo(x+Math.sin(a)*r*1.3,y-Math.cos(a)*r*1.3);g.lineTo(x+Math.sin(a)*r*(1.62+(i%2)*.16),y-Math.cos(a)*r*(1.62+(i%2)*.16));g.stroke()}};
const kalabalik=(y,renk,ten,r=20,sat=3)=>{for(let j=0;j<sat;j++)for(let i=-1;i<N/(r*2.1)+1;i++){const x=i*r*2.1+(j%2)*r+R()*6,Y=y+j*r*1.9+R()*6,c=renk[R()*renk.length|0];g.beginPath();g.ellipse(x,Y+r*1.5,r*.98,r*1.05,0,0,7);g.fillStyle=c;g.fill();dai(x,Y,r*.56,ten[R()*ten.length|0])}};
const TEN=['#D9A17A','#E9BE9E','#A9734C','#7A4A30'];
/*      k      gövde baş  ön kol     arka kol   vuran    diğer     ayak açısı*/
const KLA=[0,0,-80,-46,215,185,250,205, 2,12, 66,124,-44],
      DIK=[0,0,-116,-80,196,160,262,238, -12,-4, 58,116,-36],
      MAK=[0,0,-62,-30,232,258,196,170, 12,26, 88,152,-50],
      YAT=[0,0,-96,-62,222,250,186,160, -6,6, 46,94,-40],
      ACI=[0,0,-74,-40,238,262,205,182, -2,14, 96,166,-46];
const IK={
manchester(){IS=[.8,-.8];dik(0,0,N,N,gec('#8E3B46','#E0704A','#F9B25E','#FFD98F'));dai(560,480,400,'#FFC56E');dai(560,480,325,'#FFE9B5');
 cok([[0,800],[0,640],[210,690],[210,790],[N,790],[N,N],[0,N]],'#5A2338');cok([[N,800],[N,655],[770,715],[770,800]],'#5A2338');kalabalik(790,['#7E2B3C','#C3161F','#6B2438'],['#C98B66','#E0A980'],24,2);dik(0,905,N,N,'#2F7A4A');dik(0,905,N,16,'#FFE9B5');
 const e=koyFig(KLA,{ten:'#E9BE9E',sac:'#6A4A32',forma:'#D01822',sort:'#F8F4EC',corap:'#1D1B24',serit:'#D01822'},{w:900,cy:500,isik:'#FFF6DA'});vurCiz(...e.t,e.r,'#FFF6DA',7,-120,60);topu(...e.t,e.r)},
torino(w=860,cy=505,cx=512){IS=[-.7,-.9];dik(0,0,N,N,gec('#0B1430','#16305E','#2F5E93'));for(const x of[150,874])cok([[x,-20],[x-210,N],[x+210,N]],'#FFFFFF12');isi(150,-10,420,'#BFD9FF',.7);isi(874,-10,420,'#BFD9FF',.7);
 kalabalik(850,['#0A0F20','#131C36'],['#1D2A4C','#26365E'],34,3);
 const e=koyFig(DIK,{ten:'#D9A17A',sac:'#1B120E',forma:'#F7F8FA',sort:'#F7F8FA',corap:'#F7F8FA',serit:'#9AA6BC'},{w,cy,cx,isik:'#A9D4FF'});vurCiz(...e.t,e.r,'#D9ECFF',6,-125,15);topu(...e.t,e.r,-10);
 g.lineCap='round';for(let i=0;i<46;i++){const x=R()*1200-50,y=R()*N,l=36+R()*44;g.strokeStyle='#CFE4FF'+(i%2?'55':'88');g.lineWidth=5;g.beginPath();g.moveTo(x,y);g.lineTo(x-l*.3,y+l);g.stroke()}},
kadikoy(){IS=[-.8,-.8];dik(0,0,N,N,'#F9C615');const du=(c,n,y,r)=>{for(let i=0;i<n;i++)dai(R()*N,y+R()*180,r*(.6+R()*.7),c)};du('#FFD94A',9,120,170);du('#FFE680',9,560,190);du('#FFF0AE',9,760,170);
 cok([[0,930],[N,890],[N,N],[0,N]],'#1B2A66');kalabalik(925,['#1B2A66','#142052'],['#F9C615','#1B2A66','#26398A'],30,2);
 const e=koyFig(MAK,{ten:'#6B432C',sac:'#17100D',forma:'#1C2F78',cizgi:'#F9C615',kol:'#1C2F78',sort:'#FFFFFF',corap:'#1C2F78',serit:'#F9C615'},{w:1130,cx:500,cy:560,isik:'#FFFDF0',kenar:12});vurCiz(...e.t,e.r,'#1C2F78',7,-120,60);topu(...e.t,e.r,8)},
dolmabahce(){IS=[.8,-.8];dik(0,0,N,N,gec('#120B2E','#3A1B5C','#8C2F6B','#E0607A'));dai(250,250,120,'#FFE3C9');dai(300,222,104,'#321956');
 const m='#1A0F38';/* cami ve boğaz */dik(0,770,N,N,m);g.beginPath();g.arc(300,770,150,PI,0);g.fillStyle=m;g.fill();dik(292,585,16,60,m);for(const x of[95,505]){dik(x-13,470,26,320,m);dik(x-24,590,48,16,m);cok([[x-15,472],[x,390],[x+15,472]],m)}
 dik(0,850,N,N,'#5E2A66');for(let i=0;i<16;i++)dik(R()*N,868+R()*140,60+R()*130,8,'#F2869055');
 const e=koyFig(YAT,{ten:'#DDAE8B',sac:'#2A1C15',forma:'#F8F6F2',sort:'#17151F',corap:'#F8F6F2',serit:'#17151F'},{w:910,m:-1,cy:500,isik:'#FFC2A8'});vurCiz(...e.t,e.r,'#FFE3C9',7,-60,120);topu(...e.t,e.r,30)},
lusail(){IS=[-.8,-.8];dik(0,0,N,N,'#4A0E33');const X=600,Y=330;['#6A1440','#8E1F4B','#B93A4F','#DE6A4C','#F3A04E'].forEach((c,i)=>{g.beginPath();g.ellipse(X,Y,860-i*135,760-i*125,0,0,7);g.fillStyle=c;g.fill()});g.strokeStyle='#FFFFFF1C';g.lineWidth=10;for(let i=0;i<32;i++){const a=i*PI/16;g.beginPath();g.moveTo(X+Math.cos(a)*330,Y+Math.sin(a)*270);g.lineTo(X+Math.cos(a)*1100,Y+Math.sin(a)*1000);g.stroke()}g.beginPath();g.ellipse(X,Y,300,245,0,0,7);g.fillStyle='#FFD98A';g.fill();
 const e=koyFig(ACI,{ten:'#C98A5E',sac:'#F0CE7C',forma:'#FFD91F',kol:'#FFD91F',sort:'#1F55B5',corap:'#FFFFFF',serit:'#1F9A5A',krampon:'#1B1B22'},{w:910,cy:530,isik:'#FFF7D0'});vurCiz(...e.t,e.r,'#FFF7D0',7,-120,60);topu(...e.t,e.r,0)},
solna(){IS=[-.8,-.8];dik(0,0,N,N,'#1456B8');cok([[0,0],[N,0],[N,560],[0,560]],'#0F479E');
 cok([[0,462],[N,462],[N,N],[0,N]],'#1C6AD6');g.strokeStyle='#FFFFFF';g.lineWidth=16;g.lineJoin='round';g.strokeRect(80,290,250,172);g.lineWidth=4;g.globalAlpha=.6;for(let i=1;i<8;i++){g.beginPath();g.moveTo(80+i*31,290);g.lineTo(80+i*31,460);g.stroke()}for(let i=1;i<6;i++){g.beginPath();g.moveTo(80,290+i*29);g.lineTo(330,290+i*29);g.stroke()}g.globalAlpha=1;
 const F=[0,0,-106,-72,206,176,258,232,-10,0,56,112,-38],Y={ten:'#DDAE8B',sac:'#1E1613',forma:'#FFD21C',sort:'#0B2F78',corap:'#FFD21C',serit:'#0B2F78'},e=koyFig(F,Y,{w:800,cx:575,cy:575,isik:'#FFFBE2'});
 g.lineCap='round';g.strokeStyle='#FFD21C';g.lineWidth=17;g.setLineDash([1,40]);g.beginPath();g.moveTo(e.t[0]-50,e.t[1]-92);g.quadraticCurveTo(300,-10,210,255);g.stroke();g.setLineDash([]);topu(...e.t,e.r,-20)},
sevilla(){IS=[-.8,-.8];dik(0,0,N,N,'#F4DFB6');['#7A2E2A','#C24A2C','#E8812F','#F5B942'].forEach((c,i)=>dai(N/2,650,520-i*82,c));dai(N/2,650,196,'#F4DFB6');dik(0,800,N,N,'#2E5A3C');dik(0,800,N,18,'#F4DFB6');dik(0,890,N,N,'#264C33');
 const e=koyFig(KLA,{ten:'#E2B692',sac:'#5A3420',forma:'#FFFBF0',kol:'#FFFBF0',sort:'#1E1C22',corap:'#FFFBF0',serit:'#1E1C22'},{w:880,cy:500,isik:'#2A1512',hale:9});topu(...e.t,e.r,12);
 g.strokeStyle='#2A1512';g.lineWidth=9;g.beginPath();g.arc(...e.t,e.r,0,7);g.stroke();for(let i=0;i<1500;i++)dai(R()*N,R()*N,1+R()*2.2,i%2?'#2A151222':'#FFFFFF2A')},
antalya(){IS=[.8,-.8];dik(0,0,N,N,gec('#1C8FA8','#53BDBB','#BDE6C8','#F6EBBE'));dai(210,220,105,'#FFF6CF');cok([[0,720],[0,520],[150,400],[270,500],[430,330],[600,520],[730,430],[900,560],[N,480],[N,720]],'#2B6E8A');cok([[0,720],[0,610],[200,540],[420,630],[640,560],[860,650],[N,600],[N,720]],'#1C5673');dik(0,715,N,N,'#127C97');for(let i=0;i<14;i++)dik(R()*N-50,740+R()*150,70+R()*150,9,'#8FE0DA88');dik(0,905,N,N,'#F3DDA0');
 const e=koyFig(DIK,{ten:'#5A3826',sac:'#E0B45A',forma:'#FBB01E',kol:'#C31F31',sort:'#C31F31',corap:'#C31F31',serit:'#FBB01E'},{w:910,m:-1,cy:495,isik:'#FFF8DC'});vurCiz(...e.t,e.r,'#FFF8DC',7,-60,120);topu(...e.t,e.r,40)},
barselona(){IS=[-.8,-.8];dik(0,0,N,N,gec('#1A0C3A','#4B1460','#B02A5E'));g.save();g.strokeStyle='#FFFFFF38';g.lineWidth=7;for(let i=-10;i<22;i++){g.beginPath();g.moveTo(i*96,0);g.quadraticCurveTo(i*96+400,560,i*96+N,N);g.stroke();g.beginPath();g.moveTo(i*96,0);g.quadraticCurveTo(i*96-400,560,i*96-N,N);g.stroke()}g.restore();for(let i=0;i<9;i++)isi(R()*N,R()*330,30+R()*60,'#FFE9D0',.9);
 const e=koyFig(YAT,{ten:'#A9734C',sac:'#15100D',forma:'#A31A4A',cizgi:'#23479E',kol:'#23479E',sort:'#23479E',corap:'#23479E',serit:'#F6C945'},{w:910,m:-1,cy:510,isik:'#FFD9B8',kenar:12});vurCiz(...e.t,e.r,'#FFE9D0',7,-60,120);topu(...e.t,e.r,15)}
};
const yap=(k,...a)=>{const c=yeni();g=c.getContext('2d');IK[k](...a);return c};
