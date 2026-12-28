#!/usr/bin/env python3
# 第 20 次：讓其他路線也能用細葉樹、分區顯示；新增草原短箭竹、湖盆與水面、崩壁裸地、步道分段寬度、山屋／老圓柏／白木地標（嘉明湖用）
# 用法：python3 refactor_part20.py index.html　（接在 part19 之後）
# 全部要在 routes.js 設定才會出現，沒設定的路線畫面不變
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def take(a,b):
    global s
    i=s.index(a);j=s.index(b,i);t=s[i:j];s=s[:i]+s[j:];return t
# 1. 細葉散布：從玉山的函式搬出來共用
body=take("const items=[];let t=0;if(!geo.boundingBox)","}\n    const im=new THREE.InstancedMesh(geo,mt,max);let k=0,t=0;while(k<max&&t<max*30){t++;if(place(k)){m.compose(ps,q,sc);im.setMatrixAt(k,m);im.setColorAt(k,c);k++;}}im.count=k;forest.add(im);return im;}\n  function nearTrail(maxD,minD=1.2){const p=TR[Math.floor(rnd()*TR.length)],d=trailDir(p.s),side=rnd()<0.5?-1:1,r=minD+rnd()*rnd()*(maxD-minD);return{x:p.x-d.n*r*side+(rnd()-0.5)*3,n:p.n+d.x*r*side+(rnd()-0.5)*3,p};}\n  // 樹林")
rep("if(R.fine){}\n    const im=new THREE.InstancedMesh(geo,mt,max);","if(R.fine)return fineScatter({m,q,sc,ps,c,matL},geo,mt,max,place,far0);\n    const im=new THREE.InstancedMesh(geo,mt,max);")
rep("function buildForest(count){","function fineScatter({m,q,sc,ps,c,matL},geo,mt,max,place,far0){"+body+"}\nfunction buildForest(count){")
rep("  function scatter(geo,mt,max,place){max=Math.max(1,Math.round(max));const im=","  CELLS=[];const matL=R.fine?LEAFMAT():null;\n  function scatter(geo,mt,max,place,far0){max=Math.max(1,Math.round(max));if(R.fine)return fineScatter({m,q,sc,ps,c,matL},geo,mt,max,place,far0);const im=")
# 2. 落石設定（R.talus）共用
tal=take("  for(const [ti,w] of (R.talus||[]).entries()){","}\n\n// 闊葉樹：圓團樹冠")
rep("\n}\n\n// 闊葉樹：圓團樹冠","\n  buildTalus({scatter,q,sc,ps,eu,c,qmul},sMat,rMat);\n}\nfunction buildTalus({scatter,q,sc,ps,eu,c,qmul},sMat,rMat){\n"+tal+"}\n\n// 闊葉樹：圓團樹冠")
rep("  buildEcoExtra(count,{scatter,nearTrail,mat,mat2,m,q,sc,ps,eu,c,cc,qmul,lenK,HW});\n}","  buildEcoExtra(count,{scatter,nearTrail,mat,mat2,m,q,sc,ps,eu,c,cc,qmul,lenK,HW});\n  if(R.talus)buildTalus({scatter,q,sc,ps,eu,c,qmul},stoneMat(),null);\n  if(R.turf)buildTurf();\n}")
# 3. 遠處「看起來像森林」的著色上限可設定
rep("float fk=smoothstep(70.,260.,dd)*smoothstep(3590.,3420.,vWP.y)","float fk=smoothstep(70.,260.,dd)*smoothstep(${FTOP[1]}.,${FTOP[0]}.,vWP.y)")
rep("function groundMat(opts,fine,scree,trail,rock){","const FTOP=R.forestTop||[3420,3590];\nfunction groundMat(opts,fine,scree,trail,rock){")
# 礫石著色（R.rubble）：沿用玉山碎石路面的著色，只用在路面和裸露的地面
rep("if(R.crag){rockShader(sh,rock?","if(R.crag||R.rubble){rockShader(sh,rock?")
rep("if(R.crag)m.extensions={derivatives:true};return m;}\n/* 地形顏色 */","if(R.crag||R.rubble)m.extensions={derivatives:true};return m;}\n/* 地形顏色 */")
rep("const c=R.crag,lo=(c.from||3600)","const c=R.crag||R.rubble,lo=(c.from||3600)")
rep("float bare=smoothstep(.0,.05,vColor.r-vColor.g+.012);","float bare=${R.rubble?'smoothstep(.26,.19,(vColor.r-vColor.b)/max(.01,vColor.r))':'smoothstep(.0,.05,vColor.r-vColor.g+.012)'};")
rep("rkA*mix(.35,1.,bare));","rkA*mix(${R.rubble?'.0':'.35'},1.,bare));${R.rubble?'rkA*=bare;':''}${R.turf?'if(bare<1.&&vWP.y>'+[].concat(R.turf)[0].h[0].toFixed(1)+'){float md=smoothstep(900.,90.,dd)*smoothstep(4.,30.,dd)*(1.-bare);float mm=gn(vWP.xz*.83)*.45+gn(vWP.xz*2.1)*.3+gn(vWP.xz*.31)*.25;float px=smoothstep(1.2,.25,rkP);diffuseColor.rgb*=1.-.36*(1.-bare)*smoothstep(48.,10.,dd);diffuseColor.rgb*=mix(1.,.68+.62*smoothstep(.18,.85,mm),md*mix(.45,1.,px));float sh2=smoothstep(.80,.88,gn(vWP.xz*.42+40.)*.7+gn(vWP.xz*1.3)*.3);diffuseColor.rgb*=1.-.45*sh2*md;}':''}")
rep("tone*=mix(1.,.62+.76*sp,f*","tone*=mix(1.,${R.rubble?'.80+.40*sp':'.62+.76*sp'},f*")
rep("if(R.crag)CRAGU.uRQ.value=","if(R.crag||R.rubble)CRAGU.uRQ.value=")
# 路面兩側漸漸變成土和草，礫石只在路中間；礫石帶一點路面本身的顏色
rep("if(rkA>0.){rkT=1.;diffuseColor.rgb=mix(diffuseColor.rgb,rubCol(q,dd,.8)*(.55+.9*lum),rkA*.94);}","${R.rubble?'rkA*=max(smoothstep(.3,.8,vEdge+(gn(q*4.3)-.5)*.7),smoothstep(.26,.19,(vColor.r-vColor.b)/max(.01,vColor.r))*smoothstep(.2,.3,vColor.r));':''}if(rkA>0.){rkT=1.;diffuseColor.rgb=mix(diffuseColor.rgb,rubCol(q,dd,.8)*(.55+.9*lum)${R.rubble?'*mix(vec3(1.),vColor/max(.05,lum),.4)':''},rkA*.94);}")
rep("if(R.crag||R.rubble)m.extensions={derivatives:true};return m;}\n/* 地形顏色 */","if(R.crag||R.rubble)m.extensions={derivatives:true};if(R.rubble&&trail===true){const o=m.onBeforeCompile;m.onBeforeCompile=sh=>{o(sh);sh.vertexShader=sh.vertexShader.replace('varying vec3 vWP;','attribute float edge;varying float vEdge;varying vec3 vWP;').replace('vWP=(modelMatrix','vEdge=edge;vWP=(modelMatrix');sh.fragmentShader=sh.fragmentShader.replace('varying vec3 vWP;','varying float vEdge;varying vec3 vWP;');};}return m;}\n/* 地形顏色 */")
rep("g.setIndex(idx);g.computeVertexNormals();\n  const m=new THREE.Mesh(g,groundMat({vertexColors:true,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,side:THREE.DoubleSide},4,false,true));scene.add(m);}","g.setIndex(idx);g.computeVertexNormals();if(R.rubble){const e=new Float32Array(pos.length/3);for(let i=0;i<e.length;i++)e[i]=[0,0.45,1,1,0.45,0][i%6];g.setAttribute('edge',new THREE.BufferAttribute(e,1));}\n  const m=new THREE.Mesh(g,groundMat({vertexColors:true,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,side:THREE.DoubleSide},4,false,true));scene.add(m);}")
# 4. 地表：湖岸碎石、裸露崩壁、碎石平台
rep("  if(ECO.snow){const sn=ECO.snow,","  if(SURF.length)for(const f of SURF){const w=f.at(x,n,h,slope);if(w>0)tmp.lerp(f.col(x,n,h,eA),w);}\n  if(ECO.snow){const sn=ECO.snow,")
rep("/* 步道切進山坡（R.trailCut）","""/* 湖盆（R.basins）：依湖岸輪廓把地形做成平緩的湖床、碎石灘和低矮的湖緣；裸地（R.bare）、碎石平台（R.pads） */
const SURF=[],BASINS=[];
function polyXN(poly){const o=D.origin,kx=111320*Math.cos(o[1]*Math.PI/180);return poly.map(q=>[(q[1]-o[0])*kx,(q[0]-o[1])*110574]);}
function polySD(P,x,n){let d=1e18,ins=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j],vx=b[0]-a[0],vn=b[1]-a[1],u=Math.max(0,Math.min(1,((x-a[0])*vx+(n-a[1])*vn)/(vx*vx+vn*vn||1)));d=Math.min(d,(a[0]+vx*u-x)**2+(a[1]+vn*u-n)**2);if((a[1]>n)!==(b[1]>n)&&x<(b[0]-a[0])*(n-a[1])/(b[1]-a[1])+a[0])ins=!ins;}return ins?-Math.sqrt(d):Math.sqrt(d);}
const sst01=(a,b,v)=>{const t=Math.max(0,Math.min(1,(v-a)/(b-a)));return t*t*(3-2*t);};
for(const b of (R.basins||[])){const P=polyXN(b.poly),xs=P.map(q=>q[0]),ns=P.map(q=>q[1]),e=b.edge||0,sl=b.slope||0.09,rg=b.ring==null?2:b.ring,b1=b.blend||60,b2=b.far||b1*1.6,wob=b.wob==null?5:b.wob,Hb=H;
  const bx=[Math.min(...xs)-b2,Math.max(...xs)+b2,Math.min(...ns)-b2,Math.max(...ns)+b2],cx=xs.reduce((a,v)=>a+v,0)/xs.length,cn=ns.reduce((a,v)=>a+v,0)/ns.length,L=b.level==null?Hb(cx,cn):b.level;
  const hit=(x,n)=>x>bx[0]&&x<bx[1]&&n>bx[2]&&n<bx[3],sd=(x,n)=>polySD(P,x,n)+(snoise(x*0.07+5,n*0.07)-0.5)*wob;
  H=(x,n)=>{const h0=Hb(x,n);if(!hit(x,n))return h0;const d=sd(x,n);if(d>=b2)return h0;const T=L+(Math.min(d,rg)-e)*sl+Math.max(0,d-rg)*(b.rise||0.12),u=sst01(rg,b1,d),lo=L+(b.rim||2),k=1-sst01(b1*0.75,b2,d),h1=h0<lo?h0+(lo-h0)*k:h0;return T*(1-u)+h1*u;};
  BASINS.push({sd,hit,L,bx,b,e,b2,cx,cn});
  if(b.gravel)SURF.push({at:(x,n)=>{if(!hit(x,n))return 0;const d=sd(x,n);return 1-sst01(rg-0.5,rg+3,d+(snoise(x*0.31,n*0.31)-0.5)*4);},col:(x,n,h,o)=>o.setHex(b.gravel).multiplyScalar(h<L?Math.max(0.45,0.85+(h-L)*0.3):0.9+0.2*snoise(x*0.4,n*0.4))});}
// 整平的空地（R.flats）：山屋和平台坐在上面。off 正的在行進方向左邊
for(const b of (R.flats||[])){const s=kmToS(b.k),p=trailAt(s),d=trailDir(s),cx=p.x-d.n*b.off,cn=p.n+d.x*b.off,bl=b.blend||12,Hb=H,L=Hb(p.x,p.n)+(b.dy||0),sd=(x,n)=>Math.hypot(x-cx,n-cn)-b.r;
  H=(x,n)=>{const q=sd(x,n),h=Hb(x,n);return q>=bl?h:L+(h-L)*sst01(0,bl,q);};const e=b.r+bl;if(b.col)SURF.push({at:(x,n)=>{const q=sd(x,n);return q>4?0:1-sst01(-2,2.5,q+(snoise(x*0.4,n*0.4)-0.5)*3);},col:(x,n,h,o)=>o.setHex(b.col).multiplyScalar(0.88+0.24*snoise(x*0.5,n*0.5))});BASINS.push({flat:1,sd,L,bx:[cx-e,cx+e,cn-e,cn+e],b:{},e:0,b2:bl,hit:()=>false,cx,cn});}
for(const b of (R.bare||[])){const P=polyXN(b.poly);b.f=(x,n)=>{const d=polySD(P,x,n);return d>40?0:1-sst01(-9,5,d+(snoise(x*0.03,n*0.03)-0.5)*20+(snoise(x*0.11,n*0.11)-0.5)*9);};
  SURF.push({at:(x,n,h,sl)=>b.f(x,n)*Math.min(1,0.35+sl*0.9)*(0.8+0.2*snoise(x*0.06,n*0.06)),col:(x,n,h,o)=>{const v=snoise(x*0.045+7,n*0.012+h*0.02)*0.6+snoise(x*0.16,n*0.05)*0.4;return o.setHex(b.col).multiplyScalar(0.74+0.5*v);}});}
const PADS=(R.pads||[]).map(q=>{const p=trailAt(kmToS(q.k)),d=trailDir(kmToS(q.k)),o=q.off||0;return Object.assign({x:p.x-d.n*o,n:p.n+d.x*o},q);});
for(const q of PADS)SURF.push({at:(x,n)=>{const d=Math.hypot(x-q.x,n-q.n);return d>q.r*1.5?0:1-sst01(q.r*0.6,q.r*1.1,d+(snoise(x*0.35,n*0.35)-0.5)*q.r*0.6);},col:(x,n,h,o)=>o.setHex(q.col).multiplyScalar(0.88+0.24*snoise(x*0.5,n*0.5))});
function surfAt(x,n){let w=0;const h=0;for(const f of SURF)w=Math.max(w,f.at(x,n,h,1));return w;}
/* 步道切進山坡（R.trailCut）""")
rep("  const F=g.dx/SUB,vmap=new Map()","  for(const b of BASINS){const i0=Math.floor((b.bx[0]-g.x0)/g.dx),i1=Math.floor((b.bx[1]-g.x0)/g.dx),j0=Math.floor((b.bx[2]-g.n0)/g.dx),j1=Math.floor((b.bx[3]-g.n0)/g.dx);for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){if(i<1||j<1||i>w-3||j>g.h-3)continue;let m=1e9;for(let a=0;a<=2;a++)for(let c=0;c<=2;c++)m=Math.min(m,b.sd(g.x0+(i+a/2)*g.dx,g.n0+(j+c/2)*g.dx));if(m<b.b2)CUTSKIP.add(j*w+i);}}\n  const F=g.dx/SUB,vmap=new Map()")
# 5. 步道分段寬度 R.widths:[[公里,寬],...]
rep("const trailW=s=>TW*(0.85+snoise(s*0.05,3)*0.35);","const TWK=R.widths?R.widths.map(q=>[kmToS(q[0]),q[1]/2]):null,twS=s=>{if(!TWK)return TW;let j=0;while(j<TWK.length-2&&s>TWK[j+1][0])j++;const a=TWK[j],b=TWK[j+1];return a[1]+(b[1]-a[1])*Math.max(0,Math.min(1,(s-a[0])/Math.max(1,b[0]-a[0])));};\nconst trailW=s=>twS(s)*(0.85+snoise(s*0.05,3)*0.35);")
rep("const w=TW*(0.85+snoise(p.s*0.05,3)*0.35);","const w=twS(p.s)*(0.85+snoise(p.s*0.05,3)*0.35);")
rep("p.lv+(oh-p.lv)*(0.22/sk),0.3*v,0.27*v,0.2*v]","p.lv+(oh-p.lv)*(0.22/sk),...(SURF.length||R.rubble?[(TC[0]*v+tc.r)*0.44,(TC[1]*v+tc.g)*0.44,(TC[2]*v+tc.b)*0.42]:[0.3*v,0.27*v,0.2*v])]")
rep("const LVW=Math.round(12/STEP);","const LVW=Math.round((R.rubble?4:12)/STEP);")
rep("能高越嶺古道、翠峰湖環山步道，也有","能高越嶺古道、翠峰湖環山步道、嘉明湖步道，也有")
# 6. 新的植物：老圓柏、白木、短箭竹
rep("  // 芒草：細長彎垂的葉\n","""  // 稜線上的老圓柏：粗短扭曲的樹幹，枝葉一層層往旁邊攤平
  juntree(lo){seed=109;const L=leafSet();let x=0,z=0,y=0;for(let i=0;i<4;i++){const nx=x+(rnd()-0.35)*0.5,nz=z+(rnd()-0.5)*0.5,ny=y+0.62;if(!lo||i%2===0)L.branch(x,y-0.15,z,nx,ny,nz,0.2-i*0.035,0x8b7f70);x=nx;z=nz;y=ny;}
    for(let i=0;i<9;i++){const a=i*2.4+rnd()*0.6,u=i/8,r=(1.75-u*0.9)*(0.6+rnd()*0.5),px=x*0.6+Math.cos(a)*r+0.35,pz=z*0.6+Math.sin(a)*r,py=1.25+u*1.75+rnd()*0.25,q=0.72+rnd()*0.35-u*0.12,h=i%2?0x52632f:0x475a2c;if(lo){L.core(px,py,pz,q*1.2,0.42,h);continue;}
      L.branch(x*0.6,Math.min(y,py-0.5),z*0.6,px,py,pz,0.06,0x8b7f70);L.core(px,py-0.02,pz,q*0.72,0.36,0x36451f);L.tuft(px,py+0.03,pz,q*0.95,0.42,95,0.2,0.2,h,0.35);}
    const g=L.geo(1300);if(!lo){g.userData.lo=FINE.juntree(true);g.userData.hi=26;}return g;},
  // 台灣二葉松（細針葉版）：樹幹灰褐帶苔，枝條平伸，針葉一叢叢
  pine2(lv){lv=lv||0;if(!lv&&S.quality==='low')lv=1;if(lv===2){const g=FINE.pine(true);return g;}seed=71;const L=leafSet();const t=new THREE.CylinderGeometry(0.1,0.24,8.6,7);t.translate(0,4.3,0);L.solid(t,0x6d6052);
    for(let i=0;i<11;i++){const a=i*2.3+rnd(),r=1.0+rnd()*1.7*(1-i/14),y=3.2+i*0.54,x=Math.cos(a)*r,z=Math.sin(a)*r,h=i%2?0x51693a:0x455c31,q=0.72+rnd()*0.3;L.branch(0,y-0.45,0,x,y,z,0.05,0x66564a);
      if(lv===1){L.tuft(x,y+0.08,z,q*0.95,0.5,44,0.42,0.17,h,0.75);continue;}
      for(let k=0;k<5;k++){const b=k*1.26+a,rr=k?q*0.62:0,cx=x+Math.cos(b)*rr,cz=z+Math.sin(b)*rr,cy=y+(rnd()-0.3)*0.2;if(k)L.branch(x*0.8,y-0.06,z*0.8,cx,cy,cz,0.018,0x66564a);L.tuft(cx,cy+0.05,cz,0.2,0.7,30,0.36,0.036,h,1.25);}}
    L.tuft(0,9.1,0,0.6,0.9,lv?30:90,lv?0.5:0.4,lv?0.17:0.05,0x587340,1.0);const g=L.geo(1000);if(!lv||S.quality==='low'&&lv===1){if(!lv)g.userData.mid=[FINE.pine2(1),16];g.userData.lo=FINE.pine2(2);g.userData.cell2=50;g.userData.hi=70;}return g;},
  // 葉子細密的灌叢（杜鵑、小檗、玉山箭竹間的矮灌木）：近看小葉、中距離大片、遠處團塊
  bush(lv){lv=lv||0;if(!lv&&S.quality==='low')lv=1;seed=121;const L=leafSet(),M=8;for(let i=0;i<M;i++){const a=i*2.4+rnd()*0.7,r=i?0.42+rnd()*0.38:0.05,x=Math.cos(a)*r,z=Math.sin(a)*r,q=(i?0.3:0.42)+rnd()*0.12,y=(i?0.3:0.62)+rnd()*0.36*(1-r*0.4),k=0xffffff;
      if(lv===2){if(i%2===0)L.core(x*0.8,y,z*0.8,q*1.45,0.82,0xc4c4c4);continue;}if(lv===1){L.tuft(x,y-0.03,z,q*0.6,0.8,14,0.2,0.2,0x747474,0.1);L.tuft(x,y,z,q,0.85,62,0.14,0.105,k,0.3);continue;}
      L.branch(0,0,0,x,y,z,0.018,0x77675a);L.tuft(x,y-0.03,z,q*0.6,0.8,26,0.15,0.14,0x6c6c6c,0.1);L.tuft(x,y,z,q,0.85,230,0.062,0.042,k,0.4);L.tuft(x,y,z,q*0.82,0.85,50,0.075,0.05,0xb0b0b0,0.3);}
    const g=L.geo(420);if(!lv||S.quality==='low'&&lv===1){if(!lv)g.userData.mid=[FINE.bush(1),4];g.userData.lo=FINE.bush(2);g.userData.hi=34;g.userData.cell=22;g.userData.sink=0.4;g.userData.keep=0.95;}return g;},
  // 白木：風化成銀白色的殘幹
  dead(){seed=113;const L=leafSet();const go=(x,y,z,dx,dy,dz,l,w,d)=>{const ex=x+dx*l,ey=y+dy*l,ez=z+dz*l;L.branch(x,y,z,ex,ey,ez,w,d%2?0xc3bfb6:0xd2cec5);if(d<=0)return;const k=2;for(let i=0;i<k;i++){const v=new THREE.Vector3(dx+(rnd()-0.5)*1.5,dy+(rnd()-0.35)*1.0,dz+(rnd()-0.5)*1.5).normalize();go(ex,ey,ez,v.x,v.y,v.z,l*(0.55+rnd()*0.25),w*0.55,d-1);}};
    go(0,-0.2,0,0.25,0.93,0.1,1.0,0.17,3);go(0.1,-0.1,0.1,0.85,0.42,0.3,0.9,0.11,2);const g=L.geo(500);return g;},
  // 草原上的短箭竹：一叢密密的短葉
  sasa(lo){seed=lo?117:115;const L=leafSet(),N=lo?56:190;for(let i=0;i<N;i++){const a=rnd()*6.283,r=Math.sqrt(rnd())*(lo?0.66:0.56),x=Math.cos(a)*r,z=Math.sin(a)*r,b=rnd()*6.283,ll=lo?0.17+rnd()*0.13:0.085+rnd()*0.11,w=(lo?0.052:0.018)*(0.7+rnd()*0.6),y=lo?0.08+rnd()*0.5:0.04+rnd()*0.86,bx=Math.cos(b),bz=Math.sin(b),qx=-bz*w,qz=bx*w,k0=0.42+0.45*y+rnd()*0.12,k1=k0*(1.32+rnd()*0.3),dry=rnd()<0.22?1.08:1;
      L.tri([x+qx,y,z+qz],[x-qx,y,z-qz],[x+bx*ll,y+ll*(rnd()*1.1-0.12),z+bz*ll],[bx*0.25,1,bz*0.25],[[k0*dry,k0,k0*0.9],[k0*dry,k0,k0*0.9],[k1*dry,k1,k1*0.86]]);}return L.geo(60);},
  // 芒草：細長彎垂的葉
""")
rep("broad:[2,3]};","broad:[2,3],juntree:[0.9,2.4],dead:[0.3,0.7],pine2:[2.4,3.2]};")
rep("if(ib<=0)return false;\n        const nz=","if(ib<=0||(tb.k&&!inK(x,n,tb.k))||(SURF.length&&surfAt(x,n)>0.35))return false;\n        const nz=")
rep("// 雪山等路線：分帶的樹種","function inK(x,n,k){const nt=nearestTrail(x,n,4);if(nt.i<0)return false;const v=officialKm(TR[nt.i].s);return v>=k[0]&&v<=k[1];}\n// 雪山等路線：分帶的樹種")
rep("const im=mk(geo);CELLS.push({im,x:cx,z:cz,near:0,far:lo?hiD:far+cell*0.7});","const im=mk(geo),md=geo.userData.mid;CELLS.push({im,x:cx,z:cz,near:0,far:md?md[1]+cell*0.7:lo?hiD:far+cell*0.7});if(md){const i3=mk(md[0]);i3.instanceMatrix=im.instanceMatrix;i3.instanceColor=im.instanceColor;CELLS.push({im:i3,x:cx,z:cz,near:md[1]+cell*0.7,far:hiD});}")
rep("fern:fernGeo,junmass:junMass};","fern:fernGeo,junmass:junMass,bush:()=>FINE.bush()};")
rep("items,tall?180:(geo.userData.cell||","items,tall?(geo.userData.cell2||180):(geo.userData.cell||")
# 樹種可以只長在某段里程附近（tb.k）
rep("if(rnd()<(tb.near==null?0.7:tb.near)){const a=nearTrail(tb.reach||120,clr);x=a.x;n=a.n;}","if(tb.k&&tb.near!==0){const s=kmToS(tb.k[0])+rnd()*(kmToS(tb.k[1])-kmToS(tb.k[0])),p=trailAt(s),d=trailDir(s),sd=rnd()<0.5?-1:1,r=clr+rnd()*rnd()*((tb.reach||120)-clr);x=p.x-d.n*r*sd;n=p.n+d.x*r*sd;}else if(rnd()<(tb.near==null?0.7:tb.near)){const a=nearTrail(tb.reach||120,clr);x=a.x;n=a.n;}")
rep("/* ===== 地標：里程牌、登山口","""/* 草原（R.turf）：短箭竹只種在身邊幾十公尺，走到哪裡鋪到哪裡；更遠的地方由地表顏色表現 */
let TURF=null;const TURFU={uTC:{value:new THREE.Vector3()},uTT:{value:0}};
function turfMat(R1,R0){const m=LEAFMAT(),old=m.onBeforeCompile;m.onBeforeCompile=sh=>{old(sh);Object.assign(sh.uniforms,TURFU,{uTR:{value:R1},uTN:{value:R0}},WXU);
  sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nuniform vec3 uTC;uniform float uTR,uTN,uTT;varying float vTY;').replace('#include <begin_vertex>','#include <begin_vertex>\\n{vec3 ip=instanceMatrix[3].xyz;float td=distance(ip.xz,uTC.xz);transformed*=smoothstep(uTR,uTR*.72,td)*smoothstep(uTN*.7,uTN,td);transformed.xz+=vec2(sin(uTT*1.7+ip.x*.35+ip.z*.22),cos(uTT*1.3+ip.x*.2))*.045*position.y;vTY=ip.y;}');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nuniform float uSnow,uSnowLine,uWet;varying float vTY;').replace('#include <color_fragment>','#include <color_fragment>\\n{float cv=clamp(uSnow*1.2-.25,0.,.85)*smoothstep(uSnowLine-140.,uSnowLine+60.,vTY);diffuseColor.rgb=mix(diffuseColor.rgb*(1.-.25*uWet),vec3(.88,.91,.95),cv);}');};
  m.customProgramCacheKey=()=>'turf';return m;}
const TW1=R.turf?[].concat(R.turf):[];
// 某一點草有多高（0 表示沒有）
let turfL=1;function turfH(x,n,h){let v=0;for(const w of TW1){const b=inBand(h,w.h,w.fade||40);if(b<=0)continue;const nz=snoise(x*0.05+2,n*0.05)*0.6+snoise(x*0.23,n*0.23+4)*0.4,g=Math.max(0,Math.min(1,(nz-(w.gap||0))*4));const u=b*g*(w.H[0]+(w.H[1]-w.H[0])*nz);if(u>v){v=u;turfL=w.lum||1.35;}}return v;}
function buildTurf(){const Q=S.quality,LV={low:[[2,6,8],[4,16,16],[7,32,13]],mid:[[2,9,14],[3,22,14],[7,52,26]],high:[[2,12,16],[4,32,28],[8,78,42]]}[Q]||[[2,9,14],[3,22,14],[7,52,26]];
  TURF=LV.map(([t,rad,per],li)=>{const geo=FINE.sasa(li>0),n=Math.ceil(3.3*(rad/t+1.6)**2)*per,im=new THREE.InstancedMesh(geo,turfMat(rad,li?LV[li-1][1]*0.72:0.001),n);im.frustumCulled=false;im.instanceColor=new THREE.InstancedBufferAttribute(new Float32Array(n*3),3);const z=new THREE.Matrix4().makeScale(0,0,0);for(let i=0;i<n;i++)im.setMatrixAt(i,z);forest.add(im);
    const free=[];for(let i=n/per-1;i>=0;i--)free.push(i);return{t,rad,per,im,free,on:new Map(),li,cx:NaN};});turfStep(true);}
const TFq=new THREE.Quaternion(),TFq2=new THREE.Quaternion(),TFm=new THREE.Matrix4(),TFv=new THREE.Vector3(),TFs=new THREE.Vector3(),TFn=new THREE.Vector3(),TFy=new THREE.Vector3(0,1,0),TFc=new THREE.Color();
function turfStep(all){if(!TURF)return;const X=S.x,N=S.n;TURFU.uTC.value.set(X,0,-N);
  for(const L of TURF){const cx=Math.floor(X/L.t),cn=Math.floor(N/L.t);if(cx===L.cx&&cn===L.cn)continue;L.cx=cx;L.cn=cn;const R0=L.rad/L.t+0.8,k=Math.ceil(R0),want=new Set();
    for(let j=-k;j<=k;j++)for(let i=-k;i<=k;i++)if(i*i+j*j<=R0*R0)want.add((cx+i)*100003+(cn+j));
    for(const [key,slot] of L.on)if(!want.has(key)){L.on.delete(key);L.free.push(slot);TFm.makeScale(0,0,0);for(let i=0;i<L.per;i++)L.im.setMatrixAt(slot*L.per+i,TFm);}
    for(const key of want){if(L.on.has(key)||!L.free.length)continue;const slot=L.free.pop();L.on.set(key,slot);const j=((key%100003)+100003)%100003,jj=j>50001?j-100003:j,ii=Math.round((key-jj)/100003);
      for(let i=0;i<L.per;i++){const id=slot*L.per+i,a=ii*7.13+i*1.37+L.li*50,b=jj*3.71+i*2.11,x=(ii+vnoise(a,b))*L.t,n=(jj+vnoise(b+9,a+4))*L.t;let ok=0;const h=H(x,n);let g=turfH(x,n,h);
        if(g>0.05){const r=0.5*(L.li?1.5:1.05)*(0.8+vnoise(a+3,b+7)*0.5),nt=nearestTrail(x,n,1),hw=nt.i>=0?trailW(TR[nt.i].s):TW;
          // 靠路邊的先縮小，不蓋住路面
          let sz=r*2;if(nt.d<hw+0.12+r*0.8)sz=(nt.d-hw-0.05)*2/0.8*0.62;
          if(sz>0.3&&!cleared(x,n)&&(!SURF.length||surfAt(x,n)<0.3)){const e=0.8,gx=(H(x+e,n)-H(x-e,n))/(2*e),gn=(H(x,n+e)-H(x,n-e))/(2*e),sl=Math.hypot(gx,gn);
            if(sl<2.1){g*=Math.min(1,0.55+(nt.d-hw)*0.35);TFn.set(-gx,1,gn).normalize();TFq.setFromUnitVectors(TFy,TFn);TFq2.setFromAxisAngle(TFy,vnoise(a+1,b+1)*6.283);TFq.multiply(TFq2);TFs.set(sz*0.95,g/0.75*(0.8+vnoise(b,a)*0.45),sz*0.95);TFm.compose(TFv.set(x,h-0.03,-n),TFq,TFs);
              TFc.copy(terrainColor(h,sl,x,n));const v=turfL*(0.78+vnoise(a+2,b+5)*0.24+snoise(x*0.45,n*0.45)*0.24),o=vnoise(a+6,b+2);L.im.instanceColor.setXYZ(id,TFc.r*v*(0.97+o*0.08),TFc.g*v,TFc.b*v*(1.03-o*0.1));ok=1;}}}
        if(!ok)TFm.makeScale(0,0,0);L.im.setMatrixAt(id,TFm);}}
    L.im.instanceMatrix.needsUpdate=true;L.im.instanceColor.needsUpdate=true;}}

/* ===== 地標：里程牌、登山口""")
rep("const moving=S.auto||Math.hypot(mx,my)>0.12;if(CELLS.length)cullCells();","const moving=S.auto||Math.hypot(mx,my)>0.12;if(CELLS.length)cullCells();if(TURF){turfStep();TURFU.uTT.value+=dt;}")
# 7. 地標
rep("    else if(mk.type==='ruin'){","""    else if(mk.type==='hut'){// 山屋：斜屋頂，可加門廊、太陽能板；size:[長,寬,牆高]，屋脊沿長邊
      if((mk.at!=null||mk.k!=null)&&mk.rot==null)mk.rot=Math.atan2(P.d.n,P.d.x);const [L,W0,hw]=mk.size||[14,7,3],rs=mk.rise||W0*0.26,ov=mk.over||0.7,wm=new THREE.MeshLambertMaterial({color:mk.wall||0xe4e2da}),rm=new THREE.MeshLambertMaterial({color:mk.roof||0xa8322c,side:THREE.DoubleSide}),dk=new THREE.MeshLambertMaterial({color:mk.trim||0x5a5148}),bm=new THREE.MeshLambertMaterial({color:mk.base||0x8d8a83});
      let y=-1e9;for(const a of[-L/2,L/2])for(const b of[-W0/2,W0/2]){const r=mk.rot||0;y=Math.max(y,H(P.x+a*Math.cos(r)+b*Math.sin(r),P.n+a*Math.sin(r)-b*Math.cos(r)));}y=Math.min(y,groundMin(P.x,P.n,W0/2)+2.2);
      const add=(gm,m,x,yy,z,ry)=>{const q=new THREE.Mesh(gm,m);q.position.set(x,yy,z);if(ry)q.rotation.y=ry;g.add(q);return q;};
      add(new THREE.BoxGeometry(L,hw,W0),wm,0,hw/2,0);add(new THREE.BoxGeometry(L+0.3,5,W0+0.3),bm,0,-2.42,0);
      // 屋頂兩片斜面＋兩端三角山牆
      const roof=(l,w,h0,r1,cx,cz,ry)=>{const o=ov,sl=r1/(w/2),e=w/2+o,pos=[-l/2-o,h0-o*sl,e,l/2+o,h0-o*sl,e,l/2+o,h0+r1,0,-l/2-o,h0+r1,0,l/2+o,h0-o*sl,-e,-l/2-o,h0-o*sl,-e],t=0.16;
          const gq=new THREE.BufferGeometry(),v=[];for(const [a,b,c,d] of[[0,1,2,3],[3,2,4,5]]){const V=i=>[pos[i*3],pos[i*3+1]+t,pos[i*3+2]],U=i=>[pos[i*3],pos[i*3+1],pos[i*3+2]];for(const f of[V,U])v.push(...f(a),...f(b),...f(c),...f(a),...f(c),...f(d));for(const [p1,p2] of[[a,b],[b,c],[d,a]])v.push(...U(p1),...U(p2),...V(p2),...U(p1),...V(p2),...V(p1));}
          gq.setAttribute('position',new THREE.Float32BufferAttribute(v,3));gq.computeVertexNormals();add(gq,rm,cx,0,cz,ry);
          const tg=new THREE.BufferGeometry();tg.setAttribute('position',new THREE.Float32BufferAttribute([l/2,h0,w/2,l/2,h0,-w/2,l/2,h0+r1,0,-l/2,h0,-w/2,-l/2,h0,w/2,-l/2,h0+r1,0],3));tg.computeVertexNormals();add(tg,new THREE.MeshLambertMaterial({color:mk.wall||0xe4e2da,side:THREE.DoubleSide}),cx,0,cz,ry);};
      roof(L,W0,hw,rs,0,0,0);
      const win=new THREE.MeshBasicMaterial({color:0x8a7a62});
      for(let i=-L/2+1.6;i<L/2-1;i+=2.4)for(const z of[1,-1]){add(new THREE.BoxGeometry(1.35,0.95,0.08),dk,i,hw*0.56,(W0/2+0.02)*z);add(new THREE.PlaneGeometry(1.15,0.75),win,i,hw*0.56,(W0/2+0.07)*z,z<0?Math.PI:0);}
      // 牆面的橫向木板線
      for(let k=1;k<Math.floor(hw/0.42);k++)for(const z of[1,-1])add(new THREE.BoxGeometry(L,0.025,0.02),dk,0,k*0.42,(W0/2+0.005)*z);
      if(mk.porch){const pw=W0*0.62,pd=2.6,px=-L/2-pd/2;roof(pd,pw,hw*0.86,rs*0.72,px,0,0);for(const z of[-1,1])add(new THREE.BoxGeometry(0.16,hw*0.86,0.16),wm,px-pd/2+0.1,hw*0.43,z*(pw/2-0.1));add(new THREE.BoxGeometry(pd,0.2,pw),bm,px,-0.02,0);
        add(new THREE.BoxGeometry(0.1,2.1,1.7),dk,-L/2-0.03,1.05,0);if(mk.text)add(new THREE.PlaneGeometry(pw*0.62,0.55),new THREE.MeshLambertMaterial({map:signTex(mk.text,mk.bg||'#f1efe6',mk.fg||'#2c2620',384,72)}),px-pd/2-0.02,hw*0.86+rs*0.24,0,-Math.PI/2);}
      else if(mk.text)add(new THREE.PlaneGeometry(Math.min(L*0.4,3.4),0.6),new THREE.MeshLambertMaterial({map:signTex(mk.text,mk.bg||'#5b4634',mk.fg||'#f4ead2',320,64)}),0,hw*0.93,W0/2+0.09);
      if(mk.solar)for(let i=0;i<mk.solar;i++){const q=add(new THREE.BoxGeometry(1.5,0.05,1.0),new THREE.MeshLambertMaterial({color:0x223148}),-L*0.2+i*1.65,hw+rs*0.62+0.24,W0*0.19);q.rotation.x=Math.atan2(rs,W0/2);}
      g.position.set(P.x,y,-P.n);g.rotation.y=(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:Math.max(L,W0)*0.62+(mk.clear||1.5)});window._marksWin=(window._marksWin||[]).concat([win]);}
    else if(mk.type==='tree'){// 單棵有名的樹：shape 用細葉樹的名字
      const gm=FINE[mk.shape||'juntree'](),t=new THREE.Mesh(gm,LEAFMAT());const k=mk.scale||1.6;t.scale.set(k*(mk.wide||1),k,k*(mk.wide||1));g.add(t);g.position.set(P.x,H(P.x,P.n)-0.15,-P.n);g.rotation.y=mk.rot||0;CLEAR.push({x:P.x,n:P.n,r:mk.clear||k*1.2});}
    else if(mk.type==='ruin'){""")
rep("if(!mk.ll)return{x:0,n:0,d:{x:1,n:0}};","if(mk.k!=null){const s=kmToS(mk.k),p=trailAt(s),d=trailDir(s);return{x:p.x-d.n*(mk.lr||0),n:p.n+d.x*(mk.lr||0),d};}if(!mk.ll)return{x:0,n:0,d:{x:1,n:0}};")
# 8. 湖水
rep("const CLIMATES=","""/* 湖水（R.basins 有 water 的）：遠看反射天空和山坡，近看透出淺灘；水邊由地形決定 */
for(const B of BASINS){const w=B.b.water;if(!w)continue;const st=w.step||3,x0=B.bx[0]+B.b2-6,x1=B.bx[1]-B.b2+6,n0=B.bx[2]+B.b2-6,n1=B.bx[3]-B.b2+6,nx=Math.ceil((x1-x0)/st),nn=Math.ceil((n1-n0)/st),pos=[],dep=[],idx=[],id=new Map();
  const v=(i,j)=>{const k=i*4096+j;let q=id.get(k);if(q===undefined){q=dep.length;const x=x0+i*st,n=n0+j*st;pos.push(x,B.L,-n);dep.push(B.L-H(x,n));id.set(k,q);}return q;};
  for(let i=0;i<nx;i++)for(let j=0;j<nn;j++){if(B.sd(x0+(i+.5)*st,n0+(j+.5)*st)>B.e+st+3)continue;const a=v(i,j),b=v(i+1,j),c=v(i,j+1),d=v(i+1,j+1);idx.push(a,b,d,a,d,c);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('dep',new THREE.Float32BufferAttribute(dep,1));g.setIndex(idx);
  const hx=h=>{const k=new THREE.Color(h);return new THREE.Vector3(k.r,k.g,k.b);};
  const m=new THREE.ShaderMaterial({transparent:true,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2,uniforms:{amb:{value:1},sunDir:skyU.sunDir,zen:skyU.zen,hor:skyU.hor,glow:skyU.glow,t:cloudU.time,cov:cloudU.cov,fogC:{value:scene.fog.color},fogD:{value:0},deep:{value:hx(w.deep||0x2f5f62)},shal:{value:hx(w.shallow||0x7b8468)},hill:{value:hx(w.hill||0x6f7046)},ht:{value:w.hillTop||0.22},rip:{value:w.ripple==null?1:w.ripple}},
    vertexShader:'attribute float dep;varying float vD;varying vec3 vP;void main(){vD=dep;vP=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',
    fragmentShader:`precision highp float;varying float vD;varying vec3 vP;uniform vec3 sunDir,zen,hor,glow,fogC,deep,shal,hill;uniform float t,cov,fogD,ht,rip,amb;
float h2(vec2 p){p=mod(p,997.);vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
void main(){if(vD<0.)discard;vec3 V=vP-cameraPosition;float dd=length(V);V/=dd;vec2 p=vP.xz;
 float g=n2(p*.045+t*.02),a=rip*mix(.35,1.,smoothstep(.35,.7,g))*smoothstep(260.,20.,dd);
 vec2 q=p*1.1+vec2(t*.35,t*.22),q2=p*3.7-vec2(t*.5,-t*.3);
 vec2 s=(vec2(n2(q),n2(q+31.))-.5)*.085+(vec2(n2(q2),n2(q2+17.))-.5)*.07*smoothstep(60.,6.,dd);
 vec3 N=normalize(vec3(s.x*a,1.,s.y*a));vec3 R=reflect(V,N);R.y=abs(R.y);
 float day=amb;
 vec3 sky=mix(hor,zen,smoothstep(.02,.6,R.y));float cl=n2(R.xz/(R.y+.18)*1.3+t*.01)*.6+n2(R.xz/(R.y+.18)*3.1)*.4;sky=mix(sky,mix(hor,vec3(day),.6),smoothstep(.52,.78,cl)*.55);
 float hz=ht*(.75+.5*n2(vec2(atan(R.x,R.z)*2.5,3.)));vec3 rf=mix(hill*day*(.62+.3*n2(vec2(atan(R.x,R.z)*9.,R.y*20.))),sky,smoothstep(hz-.025,hz+.035,R.y));
 float F=.04+.96*pow(1.-clamp(dot(-V,N),0.,1.),4.2);
 vec3 bodyC=mix(shal,deep,smoothstep(.05,1.5,vD))*day*(.92+.16*g);
 vec3 c=mix(bodyC,rf,clamp(F*1.05,0.,.94));
 float sp=pow(max(dot(R,sunDir),0.),380.)*step(0.,sunDir.y)*(1.-smoothstep(.35,.8,cov)*.7);c+=glow*sp*1.6;
 float al=mix(.35,1.,smoothstep(0.,.55,vD));al=max(al,clamp(F*1.2,0.,1.));al*=smoothstep(0.,.05,vD);
 float f=1.-exp(-fogD*fogD*dd*dd);gl_FragColor=vec4(mix(c,fogC,f),al);}`});
  const ms=new THREE.Mesh(g,m);ms.name='water';ms.onBeforeRender=()=>{m.uniforms.fogD.value=scene.fog.density;m.uniforms.amb.value=Math.min(1,hemi.intensity/1.86*0.7+sun.intensity/2.8*0.3);};scene.add(ms);}
const CLIMATES=""")
open(p,'w',encoding='utf8').write(s);print('part20 ok',len(s))
