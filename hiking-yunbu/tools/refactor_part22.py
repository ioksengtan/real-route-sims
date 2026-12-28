#!/usr/bin/env python3
# 2026-12-28 富士山吉田路線：山屋平台（R.yama）、鳥居、擋土鋼柵、繩索、火山口岩層、放射狀的火山礫顏色、遠方的湖和市鎮、測候所、日出前出發。都要在 routes.js 設定才會出現
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 1. 山屋平台：步道經過屋前，屋子和屋前的平台整成一塊平地，靠下坡的一側是石牆
rep("for(const b of (R.bare||[])){const P=polyXN(b.poly);b.f=","""const YAMA=[];
for(const b of (R.yama||[])){const s=kmToS(b.k),m=b.L/2,a=trailAt(s-m),z=trailAt(s+m),l=Math.hypot(z.x-a.x,z.n-a.n)||1,tx=(z.x-a.x)/l,tn=(z.n-a.n)/l,ux=-tn*b.side,un=tx*b.side;let cx=0,cn=0,k=0,L=0;const Hb=H;for(let q=-m;q<=m;q+=2){const p=trailAt(s+q);cx+=p.x;cn+=p.n;L+=Hb(p.x,p.n);k++;}cx/=k;cn/=k;L=L/k+(b.dy||0);
  // r：0 在步道上，正的往上坡；平地從 -dn 到 up
  const dn=b.dn||2.2,up=(b.gap||2.2)+b.W+(b.back||0.6),hl=m+(b.end||0.8),bl=b.blend||3.2,A=(x,n)=>[(x-cx)*tx+(n-cn)*tn,(x-cx)*ux+(n-cn)*un];
  const sd=(x,n)=>{const [t,r]=A(x,n),dx=Math.abs(t)-hl,dr=Math.max(-dn-r,r-up);return dx>0&&dr>0?Math.hypot(dx,dr):Math.max(dx,dr);};
  const e=Math.max(hl,dn,up)*1.45+bl;H=(x,n)=>{const h=Hb(x,n);if(x<cx-e||x>cx+e||n<cn-e||n>cn+e)return h;const q=sd(x,n);if(q>=bl)return h;const r=A(x,n)[1],w=r<-dn+0.2?sst01(0,1.7,q):sst01(0,bl,q);return L+(h-L)*w;};
  SURF.push({at:(x,n)=>{if(x<cx-e||x>cx+e||n<cn-e||n>cn+e)return 0;const q=sd(x,n);return q>3?0:1-sst01(-0.6,1.6,q);},col:(x,n,h,o)=>o.setHex(b.pave||0x5e5650).multiplyScalar(0.85+0.3*snoise(x*0.9,n*0.9))});BASINS.push({flat:1,sd,L,bx:[cx-e,cx+e,cn-e,cn+e],b:{},e:0,b2:bl,hit:()=>false,cx,cn});
  YAMA.push({b,L,cx,cn,tx,tn,ux,un,dn,up,hl,sd});}
for(const b of (R.bare||[])){const P=polyXN(b.poly);b.f=""")
# 1b. 步道兩旁的火山礫坡（R.cinder）；熔岩岩場（R.lava）：路邊起伏的岩塊，細網格另外鋪
rep("for(const b of (R.bankStrip||[])){","""for(const b of (R.cinder||[])){const s0=kmToS(b.k[0]),s1=kmToS(b.k[1]);let x0=1e9,x1=-1e9,n0=1e9,n1=-1e9;TR.forEach(p=>{if(p.s<s0-20||p.s>s1+20)return;x0=Math.min(x0,p.x-b.w*1.6);x1=Math.max(x1,p.x+b.w*1.6);n0=Math.min(n0,p.n-b.w*1.6);n1=Math.max(n1,p.n+b.w*1.6);});SURF.push({at:(x,n)=>{if(x<x0||x>x1||n<n0||n>n1)return 0;const nt=nearestTrail(x,n,1);if(nt.i<0||nt.d>b.w*1.6)return 0;const q=TR[nt.i].s;if(q<s0-20||q>s1+20)return 0;return (1-sst01(b.w*0.55,b.w*1.25,nt.d+(snoise(x*0.09,n*0.09)-0.5)*b.w*0.7))*sst01(s0-20,s0+25,q)*(1-sst01(s1-25,s1+20,q));},col:(x,n,h,o)=>o.setHex(b.col).multiplyScalar(0.8+0.4*snoise(x*0.12,n*0.12))});}
for(const b of (R.bankStrip||[])){""")
rep("const SLABS=[];\n","""const SLABS=[];
let lavaAt=null;if(R.lava){const LV=R.lava.map(b=>({s0:kmToS(b.k[0]),s1:kmToS(b.k[1]),b})),H1=H,rid=(x,y)=>1-Math.abs(2*snoise(x,y)-1),BW=Math.max(...R.lava.map(b=>b.w));
  const NR=new Set();TR.forEach(p=>{for(const l of LV)if(p.s>=l.s0&&p.s<=l.s1)for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)NR.add((Math.floor(p.x/12)+a)*65536+Math.floor(p.n/12)+b);});
  const amt=(x,n)=>{if(!NR.has(Math.floor(x/12)*65536+Math.floor(n/12)))return 0;const nt=nearestTrail(x,n,1);if(nt.i<0||nt.d>BW)return 0;const q=TR[nt.i].s,hw=R.lava[0].hw||0.95;let a=0;for(const l of LV){if(q<l.s0||q>l.s1||nt.d>l.b.w)continue;a=l.b.amp*sst01(l.s0,l.s0+16,q)*(1-sst01(l.s1-16,l.s1,q))*sst01(hw+0.05,hw+1.1+l.b.w*0.16,nt.d)*(1-sst01(l.b.w*0.7,l.b.w,nt.d+(snoise(x*0.2,n*0.2)-0.5)*3));}
    if(a<=0.01)return 0;for(const Y of YAMA)if(Math.abs(x-Y.cx)<30&&Math.abs(n-Y.cn)<30)a*=sst01(0.3,3.5,Y.sd(x,n));return a;};
  const bump=(x,n)=>{const u=x+(snoise(x*0.4,n*0.4)-0.5)*1.6,v=n+(snoise(x*0.4+9,n*0.4)-0.5)*1.6,r1=rid(u*0.21+3,v*0.21),r2=rid(u*0.55,v*0.55+7),r3=snoise(u*1.5,v*1.5+2);const h=r1*r1*0.62+r2*0.4+r3*0.2-0.22,q=Math.floor(h/0.24),f=h/0.24-q;return(q+(f<0.6?f*0.3:0.18+(f-0.6)*2.05))*0.24;};
  lavaAt=(x,n)=>{const a=amt(x,n);return a<=0?0:a*Math.max(-0.1,bump(x,n));};H=(x,n)=>H1(x,n)+lavaAt(x,n);
  const g=0.42,CH=60,cells=new Set();TR.forEach(p=>{for(const l of LV)if(p.s>=l.s0&&p.s<=l.s1)for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)cells.add((Math.floor(p.x/(g*CH))+a)+','+(Math.floor(p.n/(g*CH))+b));});
  const mt=groundMat({vertexColors:true,flatShading:true},1,false,false,true),c=new THREE.Color();
  for(const key of cells){const [ci,cj]=key.split(',').map(Number),pos=[],col=[],idx=[],W=CH+1,A=new Float32Array(W*W),ok=new Int32Array(W*W).fill(-1);let any=false;for(let j=0;j<W;j++)for(let i=0;i<W;i++){const v=amt((ci*CH+i)*g,(cj*CH+j)*g);A[j*W+i]=v;if(v>0.02)any=true;}if(!any)continue;
    const vid=(i,j)=>{const k=j*W+i;if(ok[k]>=0)return ok[k];const x=(ci*CH+i)*g+(vnoise(ci*CH+i,cj*CH+j)-0.5)*g*0.6*(i&&j&&i<CH&&j<CH?1:0),n=(cj*CH+j)*g+(vnoise(ci*CH+i+7,cj*CH+j)-0.5)*g*0.6*(i&&j&&i<CH&&j<CH?1:0),a=amt(x,n),b=bump(x,n);pos.push(x,H1(x,n)+a*Math.max(-0.1,b)-(a<0.03?0.12:0)+0.03,-n);const m=snoise(x*0.09,n*0.09),k2=(0.62+0.75*Math.max(0,Math.min(1,b*1.25)))*(0.9+0.2*vnoise(i,j));c.setHex(LV[0].b.col[0]).lerp(eB.setHex(LV[0].b.col[1]),Math.max(0,Math.min(1,(m-0.35)*2.5))).lerp(eB.setHex(0x6e4436),Math.max(0,Math.min(0.75,(H1(x,n)-3300)/200))).multiplyScalar(k2);col.push(c.r,c.g,c.b);return ok[k]=pos.length/3-1;};
    for(let j=0;j<CH;j++)for(let i=0;i<CH;i++){const k=j*W+i;if(Math.max(A[k],A[k+1],A[k+W],A[k+W+1])<0.02)continue;const a=vid(i,j),b=vid(i+1,j),d=vid(i,j+1),e=vid(i+1,j+1);if((i+j)&1)idx.push(a,b,e,a,e,d);else idx.push(a,b,d,b,e,d);}
    if(!idx.length)continue;const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));ge.setAttribute('color',new THREE.Float32BufferAttribute(col,3));ge.setIndex(idx);ge.computeVertexNormals();const ms=new THREE.Mesh(ge,mt);ms.name='lava';scene.add(ms);}}
""")
# 火山口岩層：逐像素畫，粗網格也看得清楚；遠景霧氣（R.haze）
rep("float cov=0.;if(uSnow>0.){float up=smoothstep(0.45,0.8,abs(vWN.y));float alt","${CRATER}float cov=0.;if(uSnow>0.){float up=smoothstep(0.45,0.8,abs(vWN.y));float alt")
rep("const FTOP=R.forestTop","""const CRATER=(()=>{const k=R.eco&&R.eco.cone&&R.eco.cone.crater;if(!k)return'';const o=D.origin,x=(k.c[1]-o[0])*111320*Math.cos(o[1]*Math.PI/180),z=-(k.c[0]-o[1])*110574;
  return `{vec2 cz=vec2(${x.toFixed(1)},${z.toFixed(1)});float cq=distance(p,cz),cw=(1.-smoothstep(${(k.r*0.86).toFixed(1)},${(k.r*1.1).toFixed(1)},cq))*smoothstep(.93,.75,vWN.y);if(cw>0.){float y=vWP.y+(gn(p*.013)-.5)*22.+(gn(p*.06)-.5)*5.;float s1=gn(vec2(y*.16,3.)),s2=gn(vec2(y*.55,p.x*.01+7.)),s3=gn(vec2(atan(p.y-cz.y,p.x-cz.x)*38.,y*.02));
  vec3 cc=mix(vec3(.36,.29,.24),vec3(.58,.51,.42),smoothstep(.25,.75,s1*.6+gn(p*.02)*.4));cc=mix(cc,vec3(.40,.21,.155),smoothstep(.66,.84,gn(vec2(y*.07,20.)))*.6);cc*=.80+.36*s2;cc*=.70+.62*s3;cc*=.82+.36*gn(vec2(dot(p,vec2(.5,.5)),y)*.5);diffuseColor.rgb=mix(diffuseColor.rgb,cc,cw*.85);
  float sn=smoothstep(.62,.72,gn(p*.024+4.))*smoothstep(3680.,3640.,vWP.y)*step(${z.toFixed(1)}+40.,p.y);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.89,.92),sn*cw);}}\n`;})();
const FTOP=R.forestTop""")
rep("const WP=weatherStep(dt,h,gmin),wx=WXS.key,fogT=WP.fog;","const WP=weatherStep(dt,h,gmin),wx=WXS.key,fogT=WP.fog*(R.haze||1);")
# 1c. 火山礫（R.rubble.volcanic）：紅的黑的坡面也鋪碎石，只有草綠色的地方不鋪；遠處樹林的顏色（R.farGreen）
rep("float bare=${R.rubble?'smoothstep(.26,.19,(vColor.r-vColor.b)/max(.01,vColor.r))':","float bare=${VOLC?'smoothstep(-.012,.02,vColor.r-vColor.g)':R.rubble?'smoothstep(.26,.19,(vColor.r-vColor.b)/max(.01,vColor.r))':")
rep("if(st<1.)rc=rubCol(q,dd,1.-st)*(1.-st);","${VOLC?'st=0.;':''}if(st<1.)rc=rubCol(q,dd,1.-st)*(1.-st);${VOLC?'rc*=mix(vec3(1.),vColor/max(.03,lum),.42)*vec3(.82,.765,.70);':''}")
rep("${R.rubble?'rkA*=max(smoothstep(.3,.8,vEdge+","${VOLC?'':R.rubble?'rkA*=max(smoothstep(.3,.8,vEdge+")
rep("${R.rubble?'*mix(vec3(1.),vColor/max(.05,lum),.4)':''}","${VOLC?'*mix(vec3(1.),vColor/max(.05,lum),.35)*vec3(.92,.87,.80)':R.rubble?'*mix(vec3(1.),vColor/max(.05,lum),.4)':''}")
rep("function rockShader(sh,mode){","const VOLC=!!(R.rubble&&R.rubble.volcanic);\nfunction rockShader(sh,mode){")
rep("vec3(0.255,0.33,0.215)*(0.75+0.6*c)","${R.farGreen||'vec3(0.255,0.33,0.215)'}*(0.75+0.6*c)")
rep("diffuseColor.rgb=rc*mix(vColor,vColor.rrr,toe)*1.9;`","diffuseColor.rgb=rc*mix(vColor,vColor.rrr,toe)*1.9${VOLC?'*vec3(.97,.89,.81)':''};`")
rep("*(1.-uLedge);vec3 rc=vec3(0.);","*(1.-uLedge);${VOLC?'rb=.62+.38*rb;':''}vec3 rc=vec3(0.);")
rep("${R.rubble?'.80+.40*sp':'.62+.76*sp'}","${VOLC?'.89+.22*sp':R.rubble?'.80+.40*sp':'.62+.76*sp'}")
rep("step(.5,gn(q*exp2(-b-2.)+9.)),f*.6);","step(.5,gn(q*exp2(-b-2.)+9.)),f*${VOLC?'.2':'.6'});")
# 1e. 切坡區的高度直接從網格三角形內插（trailCut.mesh）：石頭、欄杆和腳下跟畫面完全貼合，也比較快
rep("""  TR.forEach(p=>{p.h=H(p.x,p.n);});}
const detMesh""","""  if(CT.mesh){const V=(I,J)=>pos[vmap.get(I*65536+J)*3+1];H=function(x,n){const u=(x-g.x0)/F,v=(n-g.n0)/F,I=Math.floor(u),J=Math.floor(v),ii=Math.floor(I/SUB),jj=Math.floor(J/SUB);if(ii>=0&&jj>=0&&ii<w&&jj<g.h&&CUTSKIP.has(jj*w+ii)){const a=u-I,b=v-J,p0=V(I,J),p3=V(I+1,J+1);return a>=b?p0+(V(I+1,J)-p0)*a+(p3-V(I+1,J))*b:p0+(V(I,J+1)-p0)*b+(p3-V(I,J+1))*a;}return H0(x,n);};}
  TR.forEach(p=>{p.h=H(p.x,p.n);});}
const detMesh""")
# 1d. 火山口：內壁改成一階一階的斷崖，換細網格
rep("for(const b of (R.bare||[])){const P=polyXN(b.poly);b.f=","""if(R.craterCliff){const b=R.craterCliff,c=polyXN([b.c])[0],Hb=H,T=b.step||15;H=(x,n)=>{const h=Hb(x,n),q=Math.hypot(x-c[0],n-c[1]);if(q>=b.r)return h;const nt=nearestTrail(x,n,2),w=(1-sst01(b.r*0.8,b.r,q))*(nt.i<0?1:sst01(14,40,nt.d));if(w<=0)return h;const e=6,sl=Math.hypot(Hb(x+e,n)-Hb(x-e,n),Hb(x,n+e)-Hb(x,n-e))/(2*e),o=(snoise(x*0.02,n*0.02)-0.5)*26+(snoise(x*0.09,n*0.09)-0.5)*7,y=(h+o)/T,i=Math.floor(y),f=y-i,k=(i+(f<0.55?f*0.5:0.275+(f-0.55)*1.611))*T-o,g=(1-Math.abs(2*snoise(x*0.045+3,n*0.045)-1))*5;return h+(k-h-g*0.5)*w*sst01(0.25,0.6,sl);};
  BASINS.push({flat:1,sd:(x,n)=>Math.hypot(x-c[0],n-c[1])-b.r,L:0,bx:[c[0]-b.r-9,c[0]+b.r+9,c[1]-b.r-9,c[1]+b.r+9],b:{},e:0,b2:0,hit:()=>false,cx:c[0],cn:c[1]});}
for(const b of (R.bare||[])){const P=polyXN(b.poly);b.f=""")
# 2. 地表：從山頂往外放射的火山礫色帶、火山口內壁的岩層
rep("  if(SURF.length)for(const f of SURF){const w=f.at(x,n,h,slope);if(w>0)tmp.lerp(f.col(x,n,h,eA),w);}\n  if(ECO.snow)","""  if(ECO.cone)coneColor(h,slope,x,n);
  if(SURF.length)for(const f of SURF){const w=f.at(x,n,h,slope);if(w>0)tmp.lerp(f.col(x,n,h,eA),w);}
  if(ECO.snow)""")
rep("// 碎石流 0..1（ECO.scree","""// 火山錐（ECO.cone）：c 山頂中心；bands 放射狀色帶 [[低,高,顏色,門檻,細度]]；green 樹林上緣伸進礫坡的草叢；crater:{c,r,layers}
let CONE=null;function coneColor(h,slope,x,n){const K=ECO.cone;if(!CONE){CONE={c:llXN(K.c[0],K.c[1])};if(K.crater)CONE.k=llXN(K.crater.c[0],K.crater.c[1]);}
  const dx=x-CONE.c.x,dn=n-CONE.c.n,r=Math.hypot(dx,dn),th=Math.atan2(dn,dx);
  for(const [h0,h1,col,g,f] of K.bands){if(h<h0||h>h1)continue;const u=th*(f||30)+Math.sin(r*0.004)*0.6,v=snoise(u,r*0.0022+(f||30))*0.6+snoise(u*2.7+5,r*0.006)*0.28+snoise(x*0.05,n*0.05)*0.12,w=Math.max(0,Math.min(1,(v-g)*6))*Math.min(1,(h-h0)/60,(h1-h)/60);if(w>0)tmp.lerp(eA.setHex(col),w);}
  if(K.green&&h<K.green[1]){const [g0,g1,col]=K.green,v=snoise(th*46,r*0.004)*0.55+snoise(x*0.045,n*0.045)*0.45,w=Math.max(0,Math.min(1,(v-(h-g0)/(g1-g0)*0.62-0.18)*7))*sst01(g0-160,g0,h);if(w>0)tmp.lerp(eA.setHex(col),w*0.8*(0.6+0.55*snoise(x*0.16,n*0.16)));}
  if(CONE.k){const q=Math.hypot(x-CONE.k.x,n-CONE.k.n),R0=K.crater.r;if(q<R0*1.15){const w=1-sst01(R0*0.92,R0*1.15,q),y=h+snoise(x*0.03,n*0.03)*16+snoise(x*0.11,n*0.11)*5,B=K.crater.layers;tmp.lerp(bandColor(B,y),w*Math.min(1,0.25+slope*1.3));if(slope>0.55){const s1=snoise(x*0.02+3,y*0.32)*0.6+snoise(y*0.9,4)*0.4;tmp.multiplyScalar(1+w*(s1-0.5)*0.85);}}}}
// 碎石流 0..1（ECO.scree""")
# 2b. 熔岩砌石的貼圖：不規則的多角石塊
rep("const wood=new THREE.MeshLambertMaterial({color:0x6b4b33})","""let LWT=null;function lavaWallTex(){if(LWT)return LWT;const N=256,cv=document.createElement('canvas');cv.width=cv.height=N;const x=cv.getContext('2d'),P=[],G=7,c=N/G;for(let j=0;j<G;j++)for(let i=0;i<G;i++){const v=104+vnoise(i*3.1,j*7.7)*66,r=vnoise(i+40,j)<0.2?1.22:1.04;P.push([(i+0.5+(vnoise(i,j)-0.5)*0.75)*c,(j+0.5+(vnoise(i+9,j)-0.5)*0.75)*c,v*(r>1.1?1.12:1.03),v,v*(r>1.1?0.88:0.96)]);}
  for(let b=0;b<N;b+=2)for(let a=0;a<N;a+=2){let d=1e9,e=1e9,q=null;for(const p of P)for(const ox of[-N,0,N]){const X=Math.abs(p[0]+ox-a);if(X>c*2.2)continue;for(const oy of[-N,0,N]){const Y=Math.abs(p[1]+oy-b);if(Y>c*2.2)continue;const t=Math.hypot(X,Y*1.15);if(t<d){e=d;d=t;q=p;}else if(t<e)e=t;}}const k=(e-d<3?0.34:Math.min(1,0.72+(e-d)*0.03))*(0.86+0.28*vnoise(a,b));x.fillStyle=`rgb(${Math.round(q[2]*k)},${Math.round(q[3]*k)},${Math.round(q[4]*k)})`;x.fillRect(a,b,2,2);}
  const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return LWT=t;}
const wood=new THREE.MeshLambertMaterial({color:0x6b4b33})""")
# 3. 氣候：富士山
rep("  'canyon':{sea:0.03","  'fuji':{sea:[.45,.45,.45,.5,.55,.6,.6,.6,.6,.55,.5,.45],fog:[.2,.2,.25,.35,.4,.5,.45,.45,.45,.35,.25,.2],storm:[0,0,0,.02,.06,.12,.25,.3,.15,.03,0,0],snow:[.22,.25,.28,.22,.12,.02,0,0,.02,.12,.18,.2],rain:[.02,.03,.05,.08,.1,.18,.12,.12,.16,.1,.05,.02],snowLine:[1500,1400,1600,2100,2700,3300,9e3,9e3,3600,3000,2300,1700]},\n  'canyon':{sea:0.03")
rep("({ebc:'himalaya'","({fuji:'fuji',ebc:'himalaya'")
# 4. 出發時間可以寫成「日出前幾分鐘」（starts 的 dawn）
rep("/* ===== 遊戲狀態 ===== */\nconst today=new Date();","""/* ===== 遊戲狀態 ===== */
const today=new Date();
for(const st of R.starts)if(st.dawn){let m=180;while(m<600&&sunPos(m,today).el<-0.0145)m++;const v=Math.max(0,m-st.dawn);st.min=v-v%5;const f=q=>String(Math.floor(q/60)).padStart(2,'0')+':'+String(Math.floor(q%60)).padStart(2,'0');st.desc=st.desc.replace('{t}',f(st.min)).replace('{sun}',f(m));st.toast=st.toast.replace('{t}',f(st.min));}""")
# 5. 成就
rep("  {k:'sun5',n:'追日的人'","  {k:'goraiko',n:'御來光',d:'在富士山劍峰看到日出',on:RS.some(r=>r.id==='fuji'),p:()=>[LOG.routes.fuji&&LOG.routes.fuji.sun?1:0,1]},\n  {k:'sun5',n:'追日的人'")
# 6. 繩索：錨鏈以外的選擇
rep("if(prev&&Math.hypot(top[0]-prev[0],top[2]-prev[2])<gap*1.4){const N=Math.round(gap/0.1);","if(prev&&ch.rope){if(Math.hypot(top[0]-prev[0],top[2]-prev[2])<gap*1.4)for(const dy of (ch.two?[0,-0.45]:[0]))for(let i=0;i<4;i++){const f1=u=>[prev[0]+(top[0]-prev[0])*u,prev[1]+dy-0.06+(top[1]-prev[1])*u-Math.sin(u*Math.PI)*0.16,prev[2]+(top[2]-prev[2])*u];rp.push(bar(f1(i/4),f1((i+1)/4)));}}\n        else if(prev&&Math.hypot(top[0]-prev[0],top[2]-prev[2])<gap*1.4){const N=Math.round(gap/0.1);")
rep("gap=ch.gap||4,post=[],lk=[];","gap=ch.gap||4,post=[],lk=[],rp=[];")
rep("inst(new THREE.BoxGeometry(0.012,0.038,0.86),0x73757a,lk);}","inst(new THREE.BoxGeometry(0.012,0.038,0.86),0x73757a,lk);if(rp.length)inst(new THREE.BoxGeometry(0.03,0.03,1),ch.rope,rp);}")
rep("const o=(HW+0.62)*upSide(s)*f,b=at(s,o,0);","const o=(HW+0.62)*upSide(s)*f,b=at(s,o,0);if(YAMA.some(Y=>Y.sd(b[0],-b[2])<0.6)){prev=null;continue;}")
# 6b. 北坡多半背光：白天的環境光可以加亮（R.amb）
rep("hemi.color.copy(skyU.zen.value)","if(R.amb)hemi.intensity*=1+(R.amb-1)*Math.max(0,Math.min(1,(deg+1)/9))*(1-0.7*Math.max(0,Math.min(1,(deg-28)/25)));hemi.color.copy(skyU.zen.value)")
# 7. 新地標
rep("    else if(mk.type==='boulders'){// 巨石群","""    else if(mk.type==='torii'){// 鳥居：兩柱、笠木（兩端微翹）、貫、額束。石座或黑色根卷
      const w=mk.w||3.4,h=mk.h||4,r=mk.r||0.17,col=mk.color||0xc23a22,bs=[],B=(a,b,c,cl,x,y,z,rz)=>{const q=new THREE.BoxGeometry(a,b,c);if(rz)q.rotateZ(rz);q.translate(x,y,z);bs.push([q,C(cl)]);};
      for(const sd of[-1,1]){const q=new THREE.CylinderGeometry(r*0.88,r,h+0.6,12);q.rotateZ(sd*0.035);q.translate(sd*(w/2+0.02),h/2-0.3,0);bs.push([q,C(col)]);const b=new THREE.CylinderGeometry(r*(mk.stone?1.9:1.16),r*(mk.stone?2.2:1.2),mk.stone?0.9:1.4,mk.stone?8:12);b.translate(sd*(w/2+0.05),0,0);bs.push([b,C(mk.stone||0x2a2725)]);
        B(w*0.36,0.3,0.42,col,sd*(w*0.5),h+0.17,0,sd*0.07);B(w*0.37,0.1,0.52,mk.cap||0x37302c,sd*(w*0.505),h+0.37,0,sd*0.07);B(w*0.2,0.24,0.34,col,sd*w*0.42,h-0.08,0,sd*0.02);}
      B(w*0.7,0.3,0.42,col,0,h+0.13,0);B(w*0.7,0.1,0.52,mk.cap||0x37302c,0,h+0.33,0);B(w*0.7,0.24,0.34,col,0,h-0.1,0);B(w*1.28,0.24,0.16,col,0,h*0.8,0);B(0.34,h*0.15,0.1,mk.gaku||0x3a332c,0,h*0.88,0);
      if(mk.rope){for(let i=0;i<14;i++){const u=i/13,x=(u-0.5)*w*0.94;B(w*0.075,0.12,0.12,0xd8c9a0,x,h*0.76-Math.sin(u*Math.PI)*0.18,0.02,-Math.cos(u*Math.PI)*0.12);if(i%4===2)B(0.16,0.36,0.02,0xf0eee6,x,h*0.76-0.32,0.06);}}
      g.add(new THREE.Mesh(mergeGeos(bs),new THREE.MeshLambertMaterial({vertexColors:true})));const y=mk.k!=null?trailLevel(kmToS(mk.k)):H(P.x,P.n);g.position.set(P.x,y+(mk.dy||0),-P.n);g.rotation.y=face+(mk.rot||0);for(const sd of[-1,1])CLEAR.push({x:P.x-P.d.n*w/2*sd,n:P.n+P.d.x*w/2*sd,r:0.9});}
    else if(mk.type==='lattice'){// 擋土鋼柵：沿步道一側一排排生鏽的鋼架，裡面填石塊
      const s0=kmToS(mk.k[0]),s1=kmToS(mk.k[1]),h=mk.h||1.9,PW=2.0,F=[],K=[],mm=new THREE.Matrix4(),qq=new THREE.Quaternion(),v1=new THREE.Vector3(1,1,1);
      for(let r=0;r<(mk.rows||1);r++){const off=(mk.off||2.6)+r*(mk.gap||6);let prev=null;for(let s=s0+(r%2)*3;s<=s1;s+=1){const p=trailAt(s),d=trailDir(s),u=(mk.side||upSide(s)),x=p.x-d.n*off*u,n=p.n+d.x*off*u;if(!prev){prev=[x,n];continue;}const l=Math.hypot(x-prev[0],n-prev[1]);if(l<PW)continue;if(l>PW*2){prev=[x,n];continue;}const cx=(x+prev[0])/2,cn=(n+prev[1])/2,ry=Math.atan2(n-prev[1],x-prev[0])+(u>0?0:Math.PI);prev=[x,n];if(nearestTrail(cx,cn,1).d<off*0.72||nearestTrail(cx,cn,1).d<1.6)continue;const gy=Math.min(H(cx+Math.sin(ry)*0.6,cn-Math.cos(ry)*0.6),H(cx,cn));
          qq.setFromEuler(new THREE.Euler(0,ry,0));mm.compose(new THREE.Vector3(cx,gy-0.25,-cn),qq,v1);F.push(mm.clone());CLEAR.push({x:cx,n:cn,r:1.2});}}
      if(F.length){const bs=[],B=(a,b,c,x,y,z,cl)=>{const q=new THREE.BoxGeometry(a,b,c);q.rotateX(-0.2);q.translate(x,y,z-(y-h/2)*0.2);bs.push([q,C(cl)]);};B(PW+0.1,h,0.1,0,h/2,-0.02,0x5a4f49);const ns=Math.round(h/0.21);for(let i=0;i<ns;i++)B(PW+0.08,0.07,0.1,0,(i+0.6)*h/ns,0.08,i%3?0x8a6c5a:0x9c725a);B(0.2,h+0.25,0.14,-PW/2,h/2+0.06,0.13,0x6a625c);B(PW+0.1,0.1,0.3,0,h,0,0x5e4a3e);
        const ge=mergeGeos(bs),m=stoneMat();for(let i=0;i<F.length;i+=24){const c=Math.min(24,F.length-i),im=new THREE.InstancedMesh(ge,m,c);for(let j=0;j<c;j++)im.setMatrixAt(j,F[i+j]);im.computeBoundingSphere();scene.add(im);}}
      continue;}
    else if(mk.type==='masonry'){// 熔岩砌石牆：沿步道 k 一段，離步道 lr（正的在左邊），牆頂跟著地形走
      const s0=kmToS(mk.k[0]),s1=kmToS(mk.k[1]),h=mk.h||1.1,pos=[],uv=[],idx=[],t=0.28;let i=0,u=0;const tx=lavaWallTex();for(let s=s0;s<=s1+0.01;s+=0.8,i++){const p=trailAt(s),d=trailDir(s),L=[mk.lr-t,mk.lr-t*0.8,mk.lr+t*0.8,mk.lr+t].map(o=>[p.x-d.n*o,p.n+d.x*o]),b=trailLevel(s),y=Math.max(b,H(L[1][0],L[1][1])-0.4)+h*(0.92+0.16*snoise(s*0.8,3)),g0=Math.min(H(L[0][0],L[0][1]),H(L[3][0],L[3][1]))-0.8;u+=0.8;
        L.forEach((q,j)=>{const yy=j===0||j===3?g0:y;pos.push(q[0],yy,-q[1]);uv.push(u/3,(j===2||j===3?-1:1)*yy/3+(j===2||j===3?0.18:0));});if(i){const a=(i-1)*4,c=i*4;for(let j=0;j<3;j++)idx.push(a+j,a+j+1,c+j+1,a+j,c+j+1,c+j);}if(i%2===0)CLEAR.push({x:L[1][0],n:L[1][1],r:0.8});}
      const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));ge.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));ge.setIndex(idx);const gn=ge.toNonIndexed();gn.computeVertexNormals();scene.add(new THREE.Mesh(gn,new THREE.MeshLambertMaterial({map:tx,color:mk.color||0xc6bcb6,side:THREE.DoubleSide})));continue;}
    else if(mk.type==='station'){// 劍峰的舊測候所：兩層的深色方盒、窗列、圓塔基座、鐵梯和欄杆
      const bs=[],B=(a,b,c,x,y,z,cl)=>{const q=new THREE.BoxGeometry(a,b,c);q.translate(x,y,z);bs.push([q,C(cl)]);},wl=mk.wall||0x8e8880,dk=0x4b4a4a,[L,W0,h]=mk.size||[22,8,5.4],wn=[];
      B(L,h+16,W0,0,h/2-8,0,wl);B(L+0.5,0.3,W0+0.5,0,h+0.1,0,dk);B(W0*0.9,h+16,W0*1.5,L*0.36,h/2-8,W0*0.95,0x9a948b);B(W0*0.9+0.4,0.3,W0*1.5+0.4,L*0.36,h+0.1,W0*0.95,dk);B(6,3,5,-L*0.24,h+1.4,0,0x7f7b76);B(6.4,0.25,5.4,-L*0.24,h+3,0,dk);
      const cy=new THREE.CylinderGeometry(2.4,2.6,2.6,16);cy.translate(L*0.3,h+1.4,-0.4);bs.push([cy,C(0x8d8983)]);const c2=new THREE.CylinderGeometry(2.65,2.65,0.25,16);c2.translate(L*0.3,h+2.7,-0.4);bs.push([c2,C(dk)]);
      for(let i=0;i<4;i++)for(const y of[1.5,4]){if(y>h)continue;for(const z of[1,-1]){const x=-L/2+2.4+i*3.2;B(1.5,1.1,0.1,x,y,z*(W0/2+0.03),0x3a3a3c);const q=new THREE.PlaneGeometry(1.25,0.85);if(z<0)q.rotateY(Math.PI);q.translate(x,y,z*(W0/2+0.1));wn.push([q,C(0xffffff)]);}}
      for(let x=-L/2;x<=L/2+0.1;x+=2)B(0.07,1.1,0.07,x,h+0.75,W0/2,0x7a3a2e);B(L,0.07,0.07,0,h+1.28,W0/2,0x7a3a2e);B(L,0.06,0.06,0,h+0.85,W0/2,0x7a3a2e);
      g.add(new THREE.Mesh(mergeGeos(bs),stoneMat()));const wm=new THREE.MeshBasicMaterial({color:0x8a7a62});g.add(new THREE.Mesh(mergeGeos(wn),wm));const y=H(P.x,P.n)+(mk.dy||0);g.position.set(P.x,y,-P.n);g.rotation.y=mk.rot||0;CLEAR.push({x:P.x,n:P.n,r:L*0.6});}
    else if(mk.type==='farlakes'){// 遠方的湖面：照輪廓畫一片，周圍的地形壓到水面下
      for(const lk of mk.list){const Q=polyXN(lk.poly),sh=new THREE.Shape();Q.forEach((q,i)=>i?sh.lineTo(q[0],q[1]):sh.moveTo(q[0],q[1]));const ge=new THREE.ShapeGeometry(sh);ge.rotateX(-Math.PI/2);const ms=new THREE.Mesh(ge,new THREE.MeshLambertMaterial({color:mk.color||0x4f7f9c,emissive:0x0a1a26}));ms.position.y=lk.level+(mk.lift||14);scene.add(ms);}continue;}
    else if(mk.type==='towns'){// 山腳下的市鎮：小方塊房子，晚上是燈光。list:[[緯度,經度,半徑,幾棟]]
      const LK=(mk.avoid||[]).map(l=>polyXN(l.poly)),M=[],cs=[],lp=[],q2=new THREE.Quaternion(),up=new THREE.Vector3(0,1,0),PC=[0xcfcac0,0xb9b4aa,0x9fa3a8,0xa88f7a,0x8b98a3,0xd8d5cd];seed=733;
      for(const [la,lo,rr,N] of mk.list){const c=llXN(la,lo);for(let i=0;i<N;i++){const a=rnd()*6.283,r=rr*Math.pow(rnd(),0.7),x=c.x+Math.cos(a)*r,n=c.n+Math.sin(a)*r*0.8,dm=snoise(x*0.0022,n*0.0022);if(dm<0.36&&rnd()<0.8)continue;if(LK.some(Q=>polySD(Q,x,n)<40))continue;const h=H(x,n);q2.setFromAxisAngle(up,0.5+(rnd()<0.5?0:1.571));const w=16+rnd()*26,ht=7+rnd()*rnd()*16;M.push(new THREE.Matrix4().compose(new THREE.Vector3(x,h+ht/2,-n),q2,new THREE.Vector3(w,ht,w*(0.6+rnd()*0.5))));cs.push(PC[Math.floor(rnd()*PC.length)]);lp.push(x,h+ht+4,-n);}}
      const im=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshLambertMaterial(),M.length),cc=new THREE.Color();M.forEach((m,i)=>{im.setMatrixAt(i,m);im.setColorAt(i,cc.setHex(cs[i]));});im.frustumCulled=false;scene.add(im);
      const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(lp,3));const pts=new THREE.Points(lg,new THREE.PointsMaterial({color:0xffcf90,size:1.7,sizeAttenuation:false,transparent:true,opacity:0,depthWrite:false,fog:false}));pts.frustumCulled=false;scene.add(pts);(window._nightPts=window._nightPts||[]).push(pts);continue;}
    else if(mk.type==='boulders'){// 巨石群""")
# 8. 山屋：低矮的深色長屋、鐵皮屋頂壓石塊、熔岩石牆基座、屋前長凳
rep("function buildLandmarks(){\n","""function buildYama(){const wins=[],wm=new THREE.MeshBasicMaterial({color:0x6f6450});(window._marksWin=window._marksWin||[]).push(wm);const ST=stoneMat(),tx=lavaWallTex(),WM=new THREE.MeshLambertMaterial({map:tx,color:0xb09a90}),sq=chunkGeo(3),RK=[0x4d4643,0x6a5148,0x7a6a60,0x8a8078,0x3f3b3a];
  YAMA.forEach((Y,yi)=>{const {b,L,cx,cn,tx:ax,tn:an,ux,un,dn,up,hl}=Y,W=b.W,Lh=b.L,h=b.h||2.5,gap=b.gap||2.2,g=new THREE.Group(),bs=[],wn=[];seed=300+yi*17;
    // 區域座標：x 沿步道，z 往下坡（面向步道），原點在步道中線
    const sg=b.side,B=(a,q,c,cl,x,y,z,rx,ry)=>{const e=new THREE.BoxGeometry(a,q,c);if(rx)e.rotateX(rx);if(ry)e.rotateY(ry);e.translate(x,y,z);bs.push([e,C(cl)]);};
    const z0=-(gap+W/2),wall=b.wall||0x3b322c,roof=b.roof||0x6b3f33,trim=b.trim||0x251f1b;
    B(Lh,h+0.6,W,wall,0,h/2-0.3,z0);for(let x=-Lh/2+0.25;x<Lh/2;x+=0.5)B(0.05,h,0.05,trim,x,h/2,z0+W/2+0.02);
    // 屋頂：兩片低斜面，壓木條和石塊
    const rs=b.rise||W*0.17,sl=Math.atan2(rs,W/2),rl=(W/2+0.75)/Math.cos(sl);for(const d of[1,-1]){const zc=z0+d*(W/4+0.375),yc=h+rs/2-0.375*Math.tan(sl)+0.06;B(Lh+1.1,0.1,rl,roof,0,yc,zc,d*sl);for(let x=-Lh/2;x<=Lh/2;x+=1.5)B(0.07,0.07,rl,trim,x,yc+0.09,zc,d*sl);
      for(let i=0;i<Math.round(Lh*(b.stones==null?1.7:b.stones));i++){const x=(rnd()-0.5)*Lh,t=(Math.floor(rnd()*3)+0.5+(rnd()-0.5)*0.4)/3,zz=z0+d*(W/2+0.5)*t,yy=h+rs*(1-t*(1+1/W))+0.2,q=sq.clone();const z=0.2+rnd()*0.22;q.deleteAttribute('color');q.scale(z*1.3,z*0.8,z);q.rotateY(rnd()*6);q.translate(x,yy,zz);bs.push([q,C(RK[Math.floor(rnd()*5)])]);}}
    for(const x of[-Lh/2,Lh/2])for(let i=0;i<4;i++){const u=(i+0.5)/4;B(0.1,rs*(1-u)+0.05,W/8,wall,x*0.995,h+rs*(1-u)/2,z0+u*W/2);B(0.1,rs*(1-u)+0.05,W/8,wall,x*0.995,h+rs*(1-u)/2,z0-u*W/2);}
    // 門、窗、短簷、名牌
    const dr=b.door==null?-Lh*0.18:b.door;B(1.9,2.0,0.1,0x5b4632,dr,1.0,z0+W/2+0.05);B(2.3,0.16,0.9,trim,dr,2.2,z0+W/2+0.4);{const q=new THREE.PlaneGeometry(1.5,1.1);q.translate(dr,1.25,z0+W/2+0.12);wn.push([q,C(0xffffff)]);}
    for(let x=-Lh/2+1.3;x<Lh/2-0.8;x+=1.9){if(Math.abs(x-dr)<1.8)continue;B(1.5,0.95,0.09,0x8b8376,x,1.55,z0+W/2+0.03);const q=new THREE.PlaneGeometry(1.32,0.78);q.translate(x,1.55,z0+W/2+0.1);wn.push([q,C(0xffffff)]);B(0.05,0.8,0.05,0x4b4238,x,1.55,z0+W/2+0.12);}
    for(let i=0;i<Math.max(1,Math.round(Lh/7));i++){const x=dr+2.4+i*4.6;if(x>Lh/2-1.2)break;B(1.8,0.07,0.42,0x7d6248,x,0.45,z0+W/2+0.5);for(const e of[-0.7,0.7])B(0.09,0.45,0.36,0x5f4a36,x+e,0.22,z0+W/2+0.5);}
    // 靠下坡的木柵、長凳
    for(let x=-hl+0.5;x<=hl-0.4;x+=1.9)B(0.1,1.05,0.1,0x4c3d31,x,0.5,dn+0.6);for(const y of[0.55,0.98])B(hl*2-0.9,0.07,0.07,0x5a4838,0,y,dn+0.6);
    const m=new THREE.Mesh(mergeGeos(bs),ST);g.add(m);wins.push([wn,Y,sg]);
    // 石牆：平台外緣和屋後
    const wl=(w,hh,d,x,y,z)=>{const e=new THREE.BoxGeometry(w,hh,d),u=e.attributes.uv,nq=e.attributes.normal;for(let i=0;i<u.count;i++){const X=Math.abs(nq.getX(i))>0.5?d:w,V=Math.abs(nq.getY(i))>0.5?d:hh;u.setXY(i,u.getX(i)*X/3.2,u.getY(i)*V/3.2);}const q=new THREE.Mesh(e,WM);q.position.set(x,y,z);g.add(q);};
    wl(hl*2+0.2,b.drop||5,1.5,0,-(b.drop||5)/2-0.03,dn+0.55);wl(Lh+0.5,1.0,0.35,0,0.12,z0+W/2+0.02-0.12);wl(Lh+1.6,1.7,0.5,0,0.75,z0-W/2-0.55);
    if(b.text){const q=new THREE.Mesh(new THREE.PlaneGeometry(0.42,1.5),new THREE.MeshLambertMaterial({map:signTex([...b.text],'#4b3a2a','#efe6cf',64,230)}));q.position.set(dr+1.35,1.35,z0+W/2+0.14);g.add(q);}
    // x 軸沿步道方向；side=1 時上坡在左邊
    g.position.set(cx,L,-cn);g.rotation.y=Math.atan2(an,ax)+(sg>0?0:Math.PI);scene.add(g);
    for(let t=-hl;t<=hl;t+=3.2)for(let r=-dn;r<=up;r+=3.2)CLEAR.push({x:cx+ax*t+ux*r,n:cn+an*t+un*r,r:2.6});});
  // 所有窗子合成一個，晚上一起亮
  const all=[];for(const [wn,Y,sg] of wins){const ry=Math.atan2(Y.tn,Y.tx)+(sg>0?0:Math.PI);for(const [q,c] of wn){q.rotateY(ry);q.translate(Y.cx,Y.L,-Y.cn);all.push([q,c]);}}
  if(all.length)scene.add(new THREE.Mesh(mergeGeos(all),wm));}
function buildLandmarks(){if(YAMA.length)buildYama();
""")
open(p,'w',encoding='utf8').write(s)
