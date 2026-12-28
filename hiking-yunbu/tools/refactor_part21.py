#!/usr/bin/env python3
# 2026-12-28 合歡山兩條步道照街景：公路（R.roads）、枕木階（R.sleepers）、路緣石（R.curbs）、山頂房舍、纜車站遺址、柵門、電塔。都要在 routes.js 設定才會出現
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 1. 公路：沿折線把地形整平，路面另外鋪
rep("function surfAt(x,n){","""const ROADS=[];
for(const r of (R.roads||[])){const P0=polyXN(r.line),P=[];for(let i=0;i<P0.length-1;i++){const a=P0[i],b=P0[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(1,Math.round(l/6));for(let j=0;j<k;j++)P.push([a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k]);}P.push(P0[P0.length-1]);
  const Hb=H,raw=P.map(q=>Hb(q[0],q[1])),W=r.win||6,Y=raw.map((_,i)=>{let a=0,c=0;for(let j=Math.max(0,i-W);j<=Math.min(raw.length-1,i+W);j++){a+=raw[j];c++;}return a/c;}),hw=(r.w||7)/2,fl=hw+(r.flat||6),bl=r.blend||11,C=32,M=new Map(),rm=fl+bl;
  P.forEach((q,i)=>{const x0=Math.floor((q[0]-rm-6)/C),x1=Math.floor((q[0]+rm+6)/C),n0=Math.floor((q[1]-rm-6)/C),n1=Math.floor((q[1]+rm+6)/C);for(let a=x0;a<=x1;a++)for(let b=n0;b<=n1;b++){const k=a*4001+b;(M.get(k)||M.set(k,[]).get(k)).push(i);}});
  if(!r.plain)r.plain=0;const near=(x,n)=>{const L=M.get(Math.floor(x/C)*4001+Math.floor(n/C));if(!L)return null;let d=1e18,y=0;for(const i of L){if(i>=P.length-1)continue;const a=P[i],b=P[i+1],vx=b[0]-a[0],vn=b[1]-a[1],u=Math.max(0,Math.min(1,((x-a[0])*vx+(n-a[1])*vn)/(vx*vx+vn*vn||1))),e=(a[0]+vx*u-x)**2+(a[1]+vn*u-n)**2;if(e<d){d=e;y=Y[i]+(Y[i+1]-Y[i])*u;}}return d<rm*rm?[Math.sqrt(d),y]:null;};
  H=(x,n)=>{const h=Hb(x,n),q=near(x,n);if(!q)return h;return q[1]-0.25+(h-q[1]+0.25)*sst01(fl,rm,q[0]);};
  SURF.push({at:(x,n)=>{const q=near(x,n);return q?1-sst01(hw+0.8,hw+2.6,q[0]):0;},col:(x,n,h,o)=>o.setHex(r.edge||0x77736a).multiplyScalar(0.88+0.24*snoise(x*0.5,n*0.5))});ROADS.push({P,Y,hw,r});}
function surfAt(x,n){""")
# 2. 枕木階、路緣石、公路路面和護欄
rep("  // 石砌擋土牆：貼著上坡側","""  // 枕木階（R.sleepers）：舊枕木橫鋪，中間填碎石；坡越陡越密
  for(const w of (R.sleepers||[])){const s0=kmToS(w.k[0]),s1=kmToS(w.k[1]),L=[],cs=[],rs=w.rise||0.17,c=new THREE.Color(),ww=w.wide||0;
    for(let s=s0;s<s1;){const g=Math.abs(trailLevel(s+1.5)-trailLevel(s-1.5))/3,gap=Math.max(0.42,Math.min(w.max||1.5,rs/Math.max(0.05,g)));if(g>=(w.minG==null?0.08:w.minG)&&!onBridge(s)){const a=at(s,(rnd()-0.5)*0.14,-0.015+rnd()*0.03),hw=twS(s);a[3]+=(rnd()-0.5)*0.09;a[4]=(rnd()-0.5)*0.05;a[5]=(rnd()-0.5)*0.035;a[6]=new THREE.Vector3(hw*2+0.1+ww+rnd()*0.35,0.85+rnd()*0.4,0.85+rnd()*0.35);L.push(a);c.setHex(w.col[Math.floor(rnd()*w.col.length)]).multiplyScalar(0.85+rnd()*0.3);cs.push(c.clone());}s+=gap*(0.9+rnd()*0.2);}
    if(!L.length)continue;const g=new THREE.BoxGeometry(1,0.2,0.2,7,1,1),p=g.attributes.position,mp=new Map();for(let k=0;k<p.count;k++){const key=[p.getX(k),p.getY(k),p.getZ(k)].map(v=>v.toFixed(2)).join();if(!mp.has(key))mp.set(key,[(rnd()-0.5)*0.03,(rnd()-0.5)*0.035]);const j=mp.get(key);p.setY(k,p.getY(k)+j[0]);p.setZ(k,p.getZ(k)+j[1]);}
    const gn=g.toNonIndexed();gn.computeVertexNormals();const vc=new Float32Array(gn.attributes.position.count*3),pp=gn.attributes.position;for(let k=0;k<pp.count;k+=3){const v0=0.86+0.2*rnd(),up=pp.getY(k)+pp.getY(k+1)+pp.getY(k+2)>0.2?1.05:1.25;for(let j=0;j<3;j++)for(let q=0;q<3;q++)vc[(k+j)*3+q]=v0*up;}gn.setAttribute('color',new THREE.BufferAttribute(vc,3));
    for(let i=0;i<L.length;i+=90){const n=Math.min(90,L.length-i),im=new THREE.InstancedMesh(gn,stoneMat(),n);for(let j=0;j<n;j++){const q=L[i+j];mm.compose(v.set(q[0],q[1],q[2]),qq.setFromEuler(e2.set(q[4],q[3],q[5])),q[6]);im.setMatrixAt(j,mm);im.setColorAt(j,cs[i+j]);}im.computeBoundingSphere();scene.add(im);}}
  // 路緣石（R.curbs）：上坡側一排粗鑿的石塊
  for(const w of (R.curbs||[])){const s0=kmToS(w.k[0]),s1=kmToS(w.k[1]),L=[],cs=[],c=new THREE.Color();for(let s=s0;s<s1;){const l=0.55+rnd()*0.55,sd=w.side||upSide(s),q=skirtOut(s,sd),a=at(s+l/2,(trailW(s)+0.1)*sd,(w.h||0.2)*0.32);if(rnd()>(w.miss||0.08)){a[3]+=(rnd()-0.5)*0.12;a[4]=(rnd()-0.5)*0.1;a[5]=(rnd()-0.5)*0.12;a[6]=new THREE.Vector3(0.24+rnd()*0.1,(w.h||0.2)*(0.8+rnd()*0.5),l);L.push(a);c.setHex(w.col[Math.floor(rnd()*w.col.length)]).multiplyScalar(0.85+rnd()*0.3);cs.push(c.clone());}s+=l+0.08;}
    if(!L.length)continue;const g=roughBox(0.09);for(let i=0;i<L.length;i+=120){const n=Math.min(120,L.length-i),im=new THREE.InstancedMesh(g,stoneMat(),n);for(let j=0;j<n;j++){const q=L[i+j];mm.compose(v.set(q[0],q[1],q[2]),qq.setFromEuler(e2.set(q[4],q[3],q[5])),q[6]);im.setMatrixAt(j,mm);im.setColorAt(j,cs[i+j]);}im.computeBoundingSphere();scene.add(im);}}
  // 公路（R.roads）：柏油路面、標線、下坡側的護欄
  for(const Q of ROADS){const {P,Y,hw,r}=Q,pos=[],col=[],idx=[],post=[],rail=[],c=new THREE.Color(),X=[-hw-1.8,-hw,-hw+0.22,-hw+0.34,-0.2,-0.07,0.07,0.2,hw-0.34,hw-0.22,hw,hw+1.8],N=X.length;let prev=null;
    P.forEach((q,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,tx=(b[0]-a[0])/l,tn=(b[1]-a[1])/l;
      X.forEach((o,j)=>{const x=q[0]-tn*o,n=q[1]+tx*o;pos.push(x,Y[i]+(j===0||j===N-1?-0.22:0.12),-n);const ln=j===2||j===3||j===8||j===9;c.setHex(j===0||j===N-1?(r.edge||0x77736a):(r.col||0x5f6163)).multiplyScalar(0.92+0.16*snoise(x*0.2,n*0.2));col.push(c.r,c.g,c.b);});
      if(i){const p=(i-1)*N,t=i*N;for(let j=0;j<N-1;j++)idx.push(p+j,p+j+1,t+j,p+j+1,t+j+1,t+j);}
      const e=hw+0.45,hl=H(q[0]-tn*(e+16),q[1]+tx*(e+16)),hr=H(q[0]+tn*(e+16),q[1]-tx*(e+16)),sd=hl<hr?1:-1;if(Math.min(hl,hr)<Y[i]-1.5&&r.rail!==0){const p=[q[0]-tn*e*sd,Y[i]+0.72,-(q[1]+tx*e*sd)];post.push([p[0],p[1]-0.35,p[2],Math.atan2(tx,-tn)]);if(prev&&prev.sd===sd)rail.push(bar(prev.p,p));prev={p,sd};}else prev=null;});
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(idx);g.computeVertexNormals();
    const snowy=(o)=>{const m=new THREE.MeshLambertMaterial(o);m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,WXU);sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nuniform float uSnow,uWet;').replace('#include <color_fragment>','#include <color_fragment>\\ndiffuseColor.rgb=mix(diffuseColor.rgb*(1.-.3*uWet),vec3(.88,.91,.95),clamp(uSnow*1.1-.3,0.,.8));');};m.customProgramCacheKey=()=>'road';return m;};
    scene.add(new THREE.Mesh(g,snowy({vertexColors:true,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2})));
    // 標線：中央雙黃線、兩側白線
    const lp=[],lc=[],li=[];for(const [o,w,hx] of r.plain?[]:[[-0.14,0.1,0xd9a92e],[0.14,0.1,0xd9a92e],[-hw+0.35,0.12,0xd8d8d2],[hw-0.35,0.12,0xd8d8d2]]){const b0=lp.length/3;c.setHex(hx);P.forEach((q,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,tx=(b[0]-a[0])/l,tn=(b[1]-a[1])/l;for(const k of[-1,1]){const oo=o+w/2*k;lp.push(q[0]-tn*oo,Y[i]+0.14,-(q[1]+tx*oo));lc.push(c.r,c.g,c.b);}if(i){const p=b0+(i-1)*2,t=b0+i*2;li.push(p,p+1,t,p+1,t+1,t);}});}
    const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(lp,3));lg.setAttribute('color',new THREE.Float32BufferAttribute(lc,3));lg.setIndex(li);lg.computeVertexNormals();scene.add(new THREE.Mesh(lg,snowy({vertexColors:true,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-6})));
    inst(new THREE.BoxGeometry(0.12,0.8,0.12),0x9da1a3,post);inst(new THREE.BoxGeometry(0.06,0.3,1),0xb9bdbf,rail);}
  // 石砌擋土牆：貼著上坡側""")
rep("function rubbleTex(){","""// 斑駁的水泥：水漬、青苔、剝落
let GRIME=null;function grimeTex(){if(GRIME)return GRIME;const cv=document.createElement('canvas');cv.width=cv.height=128;const x=cv.getContext('2d');x.fillStyle='rgb(200,198,190)';x.fillRect(0,0,128,128);const keep=seed;seed=63;
  for(let i=0;i<260;i++){const v=Math.round(110+rnd()*120),m=rnd()<0.25;x.fillStyle=`rgba(${m?v-20:v},${v},${m?v-40:v-8},${(0.12+rnd()*0.25).toFixed(2)})`;const w=3+rnd()*22,h=2+rnd()*14;x.fillRect(rnd()*128-8,rnd()*128-6,w,h);}
  for(let i=0;i<40;i++){x.fillStyle=`rgba(50,46,38,${(0.12+rnd()*0.25).toFixed(2)})`;x.fillRect(rnd()*128,rnd()*60,1+rnd()*4,20+rnd()*60);}seed=keep;const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;return GRIME=t;}
function rubbleTex(){""")
rep("function buildTrailWorks(){","""// 粗鑿的石塊：邊角不規則的方塊
function roughBox(j){seed=231;const g=new THREE.BoxGeometry(1,1,1,1,1,2),p=g.attributes.position,mp=new Map();for(let k=0;k<p.count;k++){const key=[p.getX(k),p.getY(k),p.getZ(k)].map(v=>v.toFixed(2)).join();if(!mp.has(key))mp.set(key,[0,1,2].map(()=>(rnd()-0.5)*2*j));const q=mp.get(key);p.setXYZ(k,p.getX(k)+q[0]*1.6,p.getY(k)+q[1]*1.6,p.getZ(k)+q[2]);}
  const n=g.toNonIndexed();n.computeVertexNormals();const c=new Float32Array(n.attributes.position.count*3);for(let k=0;k<c.length;k+=9){const v=0.86+rnd()*0.2;for(let q=0;q<9;q++)c[k+q]=v;}n.setAttribute('color',new THREE.BufferAttribute(c,3));return n;}
function buildTrailWorks(){""")
# 3. 地標
rep("    else if(mk.type==='steps'){// 木棧階梯","""    else if(mk.type==='lodge'){// 合歡主峰山頂的房舍：深色石片牆半埋在山頂，屋頂和步道終點一樣高
      const [L,W0,hh]=mk.size||[26,9,3.6],y=trailLevel(TLEN)-hh-0.12+(mk.dy||0),rot=mk.rot==null?Math.atan2(P.d.n,P.d.x):mk.rot;const tx=rubbleTex();tx.repeat.set(L/5,hh/1.2);const sl=new THREE.MeshLambertMaterial({map:tx,color:0x8f877c}),tx2=rubbleTex();tx2.repeat.set(W0/5,hh/1.2);const sl2=new THREE.MeshLambertMaterial({map:tx2,color:0x8f877c}),br=new THREE.MeshLambertMaterial({color:0x6e4a30}),brs=new THREE.MeshLambertMaterial({color:0x7d5638}),top=new THREE.MeshLambertMaterial({color:0x8b8578});
      const box=(w,h,d,m,x,yy,z,ry,rz)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);q.position.set(x,yy,z);if(ry)q.rotation.y=ry;if(rz)q.rotation.z=rz;g.add(q);return q;};
      box(L,hh+3,W0,[sl2,sl2,top,top,sl,sl],0,(hh-3)/2,-W0/2);box(L+0.4,0.28,W0+0.4,sl2,0,hh+0.1,-W0/2);
      // 木格柵和窗
      for(let i=0;i<13;i++){box(3.4,0.1,0.07,brs,L*0.12,0.25+i*0.16,0.06);if(mk.slat!==0)box(6.2,0.12,0.07,brs,L*0.36,0.3+i*0.22,0.06);}const wn=new THREE.MeshBasicMaterial({color:0x54504a});box(3.0,0.75,0.05,wn,L*0.12,2.75,0.05);window._marksWin=(window._marksWin||[]).concat([wn]);
      box(L+0.4,0.45,0.35,sl,0,hh+0.4,-W0-0.02);for(const x of[-L/2,L/2])box(0.35,0.45,W0,sl2,x,hh+0.4,-W0/2);
      g.position.set(P.x,y,-P.n);g.rotation.y=rot;for(let a=-L/2;a<=L/2;a+=5)for(const b of[-W0/2])CLEAR.push({x:P.x+a*Math.cos(rot)+b*Math.sin(rot),n:P.n+a*Math.sin(rot)-b*Math.cos(rot),r:W0*0.62});}
    else if(mk.type==='mast'){// 電塔／氣象塔：三角格架、圓盤天線
      const h=mk.h||12,m=new THREE.MeshLambertMaterial({color:mk.color||0xb9bdc0}),w=mk.w||0.9,A=[0,1,2].map(i=>[Math.cos(i*2.094)*w,Math.sin(i*2.094)*w]),bar=(a,b,r)=>{const d=new THREE.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]),l=d.length(),q=new THREE.Mesh(new THREE.CylinderGeometry(r,r,l,5),m);q.position.set((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2);q.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());g.add(q);};
      for(let i=0;i<3;i++){bar([A[i][0],-1,A[i][1]],[A[i][0]*0.35,h,A[i][1]*0.35],0.05);for(let k=0;k<h-1;k+=1.5){const f=1-0.65*k/h,f2=1-0.65*(k+1.5)/h,j=(i+1)%3;bar([A[i][0]*f,k,A[i][1]*f],[A[j][0]*f2,k+1.5,A[j][1]*f2],0.025);}}
      for(const [y,r,a] of (mk.dish||[[h*0.7,0.8,0.5],[h*0.52,0.6,2.4]])){const d=new THREE.Mesh(new THREE.CylinderGeometry(r,r*0.8,0.35,14),new THREE.MeshLambertMaterial({color:0xe3e4e2}));d.rotation.set(0,a,Math.PI/2,'YXZ');d.position.set(Math.cos(a)*(w*0.6+0.4),y,-Math.sin(a)*(w*0.6+0.4));g.add(d);}bar([0,h-0.5,0],[0,h+2.6,0],0.03);
      g.position.set(P.x,H(P.x,P.n)+(mk.dy||0),-P.n);g.rotation.y=mk.rot||0;CLEAR.push({x:P.x,n:P.n,r:2.5});}
    else if(mk.type==='gate'){// 車道入口的柵門：兩根柱子、黃黑橫桿、輪胎護墩
      const w=mk.w||3.6,y=(s=>typeof trailLevel==='function'?trailLevel(s):H(P.x,P.n))(kmToS(mk.k||0)),pm=new THREE.MeshLambertMaterial({color:0xb7b4aa}),ye=new THREE.MeshLambertMaterial({color:0xd9a92e}),bk=new THREE.MeshLambertMaterial({color:0x2b2a28});
      for(const x of[-w/2,w/2]){const q=new THREE.Mesh(new THREE.BoxGeometry(0.28,1.25,0.28),pm);q.position.set(x,0.55,0);g.add(q);for(let k=0;k<3;k++){const t=new THREE.Mesh(new THREE.TorusGeometry(0.3,0.12,6,14),bk);t.rotation.x=Math.PI/2;t.position.set(x*1.22,0.12+k*0.2,0);g.add(t);}}
      // 橫桿靠一側打開，讓出路
      for(let i=0;i<8;i++){const q=new THREE.Mesh(new THREE.BoxGeometry(0.09,0.12,w/8),i%2?ye:bk);q.position.set(-w/2,0.95,w/16+i*w/8);g.add(q);}
      g.position.set(P.x,y,-P.n);g.rotation.y=Math.atan2(-P.d.x,P.d.n);for(const sd of[-1,1])CLEAR.push({x:P.x-P.d.n*w/2*sd,n:P.n+P.d.x*w/2*sd,r:0.8});}
    else if(mk.type==='liftruin'){// 舊滑雪纜車站遺址：水泥框架、剝落的紅磚牆、斷掉的二樓矮牆和鏽鐵
      const cm=new THREE.MeshLambertMaterial({map:grimeTex(),color:0xb0a898}),dk=new THREE.MeshLambertMaterial({map:grimeTex(),color:0x857d6f}),bk=new THREE.MeshLambertMaterial({map:grimeTex(),color:0x8f6654}),ru=new THREE.MeshLambertMaterial({map:grimeTex(),color:0x7d5646}),[L,W0,hh]=mk.size||[11,7,3];let y=1e9;for(const a of[-L/2,L/2])for(const b of[-W0/2,W0/2])y=Math.min(y,H(P.x+a,P.n+b));y=Math.max(y,H(P.x,P.n)-1.6);seed=91;
      const box=(w,h,d,m,x,yy,z,rx,rz)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);q.position.set(x,yy,z);q.rotation.set(rx||0,0,rz||0);g.add(q);};
      box(L+0.9,0.26,W0+0.9,cm,0.2,hh,0,0,0.012);for(const x of[-L/2,-L/6,L/6,L/2])for(const z of[-W0/2,W0/2])box(0.42,hh+2,0.42,cm,x,hh/2-1,z);
      box(L*0.62,hh+1.6,0.24,cm,-L*0.17,hh/2-0.8,W0/2);box(0.24,hh+1.6,W0,cm,-L/2,hh/2-0.8,0);box(L,hh+1.6,0.24,dk,0,hh/2-0.8,-W0/2);
      for(let i=0;i<30;i++)box(0.3+rnd()*0.9,0.12+rnd()*0.4,0.05,bk,-L*0.46+rnd()*L*0.56,0.25+rnd()*(hh-0.6),W0/2+0.13);for(let i=0;i<7;i++)box(0.05,0.25+rnd()*0.5,0.5+rnd()*1.0,bk,-L/2-0.13,0.3+rnd()*(hh-0.6),(rnd()-0.5)*W0*0.8);
      // 二樓殘牆
      for(let i=0;i<9;i++){const x=-L/2+0.5+i*L*0.066;box(L*0.07,0.75+rnd()*0.45,0.24,i%3?ru:cm,x,hh+0.55,W0/2-0.2);}box(0.7,1.9,0.5,cm,L*0.12,hh+1.0,W0/2-0.2);box(0.5,1.5,0.4,dk,-L*0.36,hh+0.8,-W0/2+0.3);
      for(let i=0;i<6;i++)box(2+rnd()*3,0.08,0.08,ru,-L*0.2+(rnd()-0.3)*L*0.6,hh+0.9+rnd()*0.5,W0/2-0.3-rnd()*2,0,(rnd()-0.6)*0.35);box(0.35,hh+0.6,0.35,cm,L/2-1.6,hh/2-0.2,W0/2+0.1,0,-0.28);
      g.position.set(P.x,y,-P.n);g.rotation.y=mk.rot||0;CLEAR.push({x:P.x,n:P.n,r:Math.max(L,W0)*0.62});}
    else if(mk.type==='steps'){// 木棧階梯""")
# 4. 單棵的樹可以等畫質設定好再做；草原可以設定多陡就不長
rep("const gm=FINE[mk.shape||'juntree'](),t=new THREE.Mesh(gm,LEAFMAT());const k=mk.scale||1.6;t.scale.set(k*(mk.wide||1),k,k*(mk.wide||1));g.add(t);","const k=mk.scale||1.6,mkT=()=>{const t=new THREE.Mesh(FINE[mk.shape||'juntree'](),LEAFMAT());t.scale.set(k*(mk.wide||1),k,k*(mk.wide||1));g.add(t);};if(mk.late)LATE.push(mkT);else mkT();")
rep("function buildEcoExtra(count,X){","const LATE=[];\nfunction buildEcoExtra(count,X){LATE.splice(0).forEach(f=>f());")
rep("if(sl<2.1){","if(sl<(R.turfSlope||2.1)){")
# 5. 上坡側露土的切坡（R.bankStrip）：[{k,w:寬,col}]
rep("function surfAt(x,n){","for(const b of (R.bankStrip||[])){const s0=kmToS(b.k[0]),s1=kmToS(b.k[1]),W=b.w||1.3,HW=(R.trailWidth||0.84)/2,U=new Map();SURF.push({at:(x,n)=>{const nt=nearestTrail(x,n,1);if(nt.i<0||nt.d>HW+W+1.2||nt.d<HW+0.1)return 0;const p=TR[nt.i];if(p.s<s0||p.s>s1)return 0;let u=U.get(nt.i);if(u===undefined)U.set(nt.i,u=upSide(p.s));const d=trailDir(p.s);if(((x-p.x)*-d.n+(n-p.n)*d.x)*u<0)return 0;const v=snoise(p.s*0.06+3,1.7);return (1-sst01(HW+W*(0.35+0.75*v),HW+W*(0.75+0.95*v),nt.d))*sst01(0.18,0.42,v);},col:(x,n,h,o)=>o.setHex(b.col).multiplyScalar(0.72+0.5*snoise(x*0.9,n*0.9))});}\nfunction surfAt(x,n){")
# 6. 大岩塊（R.talus 的 rock:1）：被裂面切過的塊狀岩，不是尖錐
rep("function buildTalus({","function chunkGeo(v){seed=611+v*37;const g=new THREE.IcosahedronGeometry(0.62,2),p=g.attributes.position.array,PL=[];for(let i=0;i<9;i++){const a=rnd()*6.283,u=i<2?0.75+rnd()*0.25:(rnd()*1.3-0.6),h=Math.sqrt(Math.max(0,1-u*u));PL.push([Math.cos(a)*h,u,Math.sin(a)*h,0.3+rnd()*0.2]);}const q=new THREE.Vector3(),col=new Float32Array(p.length);\n  for(let i=0;i<p.length;i+=3){q.set(p[i],p[i+1],p[i+2]);for(const [a,b,c,d] of PL){const e=q.x*a+q.y*b+q.z*c-d;if(e>0){q.x-=a*e;q.y-=b*e;q.z-=c*e;}}const j=0.025*Math.sin(p[i]*17+p[i+1]*23+p[i+2]*19);p[i]=q.x*1.45*(1+j);p[i+1]=q.y*1.15*(1+j);p[i+2]=q.z*1.2*(1+j);}\n  g.computeVertexNormals();for(let i=0;i<p.length;i+=9){const y=(p[i+1]+p[i+4]+p[i+7])/3,k=(0.62+0.42*Math.max(0,Math.min(1,y*1.6+0.45)))*(0.9+rnd()*0.2);for(let j=0;j<9;j++)col[i+j]=k*(j%3===2?0.97:1);}g.setAttribute('color',new THREE.BufferAttribute(col,3));return g;}\nfunction buildTalus({")
rep("return g;})(shardGeo(ti*3+v)),w.far||!rMat?sMat:rMat,(s1-s0)*w.n*qmul/3","return g;})(w.rock?chunkGeo(ti*3+v):shardGeo(ti*3+v)),w.far||!rMat?sMat:rMat,(s1-s0)*w.n*qmul/3")
# 7. 二葉松：中距離的針葉加密，樹冠裡墊深色內核，不再只剩樹幹
rep("if(lv===1){L.tuft(x,y+0.08,z,q*0.95,0.5,44,0.42,0.17,h,0.75);continue;}","if(lv===1){L.core(x,y+0.02,z,q*0.42,0.5,0x35482a);L.tuft(x,y+0.08,z,q*1.0,0.72,62,0.6,0.27,h,0.85);continue;}")
rep("L.tuft(cx,cy+0.05,cz,0.2,0.7,30,0.36,0.036,h,1.25);}}","L.tuft(cx,cy+0.05,cz,0.27,0.75,38,0.4,0.075,h,1.15);}}")
rep("if(lo){if(i%2==0)L.core(x*0.8,y+0.1,z*0.8,q*1.35,0.6,h);continue;}\n      L.branch(0,y-0.5,0,x,y,z,0.06,0x6a5040)","if(lo){if(R.pineFull||i%2==0)L.core(x*0.8,y+0.1,z*0.8,q*1.35,0.6,h);continue;}\n      L.branch(0,y-0.5,0,x,y,z,0.06,0x6a5040)")
# 8. 二葉松樹幹細一點；老圓柏的枝葉加厚，不要像一片片盤子
rep("const t=new THREE.CylinderGeometry(0.1,0.24,8.6,7);t.translate(0,4.3,0);L.solid(t,0x6d6052)","const t=new THREE.CylinderGeometry(0.07,0.18,8.6,7);t.translate(0,4.3,0);L.solid(t,0x6a6054)")
rep("L.core(px,py-0.02,pz,q*0.72,0.36,0x36451f);L.tuft(px,py+0.03,pz,q*0.95,0.42,95,0.2,0.2,h,0.35);}","L.core(px,py-0.05,pz,q*0.56,0.36,0x303e1c);L.tuft(px,py+0.03,pz,q*0.95,0.52,150,0.22,0.15,h,0.55);L.tuft(px*0.92,py+0.16,pz*0.92,q*0.55,0.6,44,0.22,0.13,i%2?0x5d6f36:0x52662f,0.8);}")
# 9. 湖邊碎石灘上不再畫步道（R.shoreFlat）：走到湖邊就是一整片碎石
rep("function trailLevel(s){","if(R.shoreFlat)TR.forEach(p=>{const w=shoreAt(p.x,p.n,3);p.shore=w;if(w>0)p.lv+=(H(p.x,p.n)+0.02-p.lv)*w;});\nfunction trailLevel(s){")
rep("if(i>0){const a=(i-1)*6,b=i*6;for(let q=0;q<5;q++)","if(i>0&&!(p.shore>0.4)){const a=(i-1)*6,b=i*6;for(let q=0;q<5;q++)")
# 10. 路邊植物可以設定多遠就不畫（遠處交給地表顏色）
rep("SG[w.geo]()","(g=>{if(w.far){g.userData.far=w.far;}return g;})(SG[w.geo]())")
# 11. 近處箭竹用更細密的葉子（R.turfFine）
rep("sasa(lo){seed=lo?117:115;const L=leafSet(),N=lo?56:190;","sasa(lo){seed=lo?117:115;const L=leafSet(),FT=lo===2,N=FT?84:lo?56:190;")
rep("ll=lo?0.17+rnd()*0.13:0.085+rnd()*0.11,w=(lo?0.052:0.018)","ll=FT?0.1+rnd()*0.1:lo?0.17+rnd()*0.13:0.085+rnd()*0.11,w=(FT?0.036:lo?0.052:0.018)")
rep("y=lo?0.08+rnd()*0.5:0.04+rnd()*0.86","y=FT?0.06+rnd()*0.66:lo?0.08+rnd()*0.5:0.04+rnd()*0.86")
rep("const geo=FINE.sasa(li>0)","const geo=FINE.sasa(li===1&&R.turfFine&&Q!=='low'?2:li>0)")
rep("function surfAt(x,n){","function shoreAt(x,n,f){let w=0;for(const B of BASINS)if(B.b.gravel&&B.hit(x,n))w=Math.max(w,1-sst01(-1,f,B.sd(x,n)-(B.b.ring==null?2:B.b.ring)));return w;}\nfunction surfAt(x,n){")
rep("function hcut(x,n){","function hcut(x,n){if(!R.shoreFlat)return hcut0(x,n);const w=shoreAt(x,n,10);return w>=1?H0(x,n):hcut0(x,n)*(1-w)+H0(x,n)*w;}\n  function hcut0(x,n){")
open(p,'w',encoding='utf8').write(s);print('part21 ok',len(s))
