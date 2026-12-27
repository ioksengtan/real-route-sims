"""雪山照街景改得更像（2026-12-23）：全部是路線可選的新功能，沒設的路線不受影響。
- R.trailCut：步道附近改成 2 m 細網格，路面切平、上坡側切出土坡、下坡側填土坡（不再像墊高的路堤）
- ECO.trees：多種樹分海拔帶（pine 二葉松、tallfir 細高冷杉、hemlock 鐵杉、fir、broad、snag 枯立木）
- ECO.logs 倒木、ECO.boulders 長青苔的大石、ECO.trailStones 路面石塊、ECO.logSteps 木頭階梯
- ECO.thicket 步道兩旁的高箭竹與杜鵑、ECO.shrubShape 'cushion' 墊狀圓柏、ECO.scree 碎石流
- ECO.grassH 可以是海拔函數
用法：python3 refactor_part14.py index.html"""
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:80],s.count(old))
    s=s.replace(old,new)

# --- buildGrid 可跳過格子 ---
rep("function buildGrid(g,skip){","function buildGrid(g,skip,skipSet){")
rep("    const a=j*w+i,b=a+1,c=a+w,d=c+1;idx.push(a,b,d,a,d,c);}",
    "    if(skipSet&&skipSet.has(j*w+i))continue;\n    const a=j*w+i,b=a+1,c=a+w,d=c+1;idx.push(a,b,d,a,d,c);}")

# --- 碎石流顏色（ecoColor） ---
rep("  if(ECO.patch)tmp.lerp(",
    "  if(ECO.scree){const sv=screeAt(x,n,h,slope);if(sv>0)tmp.lerp(eA.setHex(ECO.scree[1]||0x9b9893),sv*0.92);}\n  if(ECO.patch)tmp.lerp(")
rep("// 樹林密度 0..1：",
"""// 碎石流 0..1（ECO.scree：[最低海拔, 顏色, 門檻]）：坡上成條的碎石
function screeAt(x,n,h,slope){const sc=ECO.scree;if(!sc||h<sc[0])return 0;const nz=snoise(x*0.018+11,n*0.045)*0.7+snoise(x*0.07,n*0.07+3)*0.3;
  return Math.max(0,Math.min(1,(nz-(sc[2]||0.6))*5))*Math.min(1,(h-sc[0])/60)*(slope>0.25?1:0.4);}
// 樹林密度 0..1：""")

# --- 步道切進山坡 ---
rep("const detMesh=buildGrid(DET,false);scene.add(detMesh);",
r"""/* 步道切進山坡（R.trailCut）：步道附近換成細網格，路面切平，上坡側是切出的土坡、下坡側是填土坡 */
let CUTSKIP=null;
if(R.trailCut){const CT=R.trailCut===true?{}:R.trailCut,H0=H,A=CT.flat||((R.trailWidth||0.84)/2+0.6),B=CT.bank||3,SUB=CT.sub||6,g=DET,w=g.w;
  const RM=A+B+g.dx*0.75+1.5;
  const cl=TR.map(p=>H0(p.x,p.n)),LW=Math.round(8/STEP),lvc=new Float64Array(TR.length);
  {const cs=new Float64Array(cl.length+1);for(let i=0;i<cl.length;i++)cs[i+1]=cs[i]+cl[i];for(let i=0;i<cl.length;i++){const a=Math.max(0,i-LW),b=Math.min(cl.length,i+LW+1);lvc[i]=(cs[b]-cs[a])/(b-a);}}
  function segNear(x,n){const nt=nearestTrail(x,n,1);if(nt.i<0)return null;let bd=nt.d,blv=lvc[nt.i];
    for(const j of[nt.i-1,nt.i]){if(j<0||j>=TR.length-1)continue;const a=TR[j],b=TR[j+1],vx=b.x-a.x,vn=b.n-a.n,L2=vx*vx+vn*vn||1;let u=((x-a.x)*vx+(n-a.n)*vn)/L2;u=Math.max(0,Math.min(1,u));
      const d=Math.hypot(a.x+vx*u-x,a.n+vn*u-n);if(d<bd){bd=d;blv=lvc[j]+(lvc[j+1]-lvc[j])*u;}}
    return{d:bd,lv:blv};}
  function hcut(x,n){const h=H0(x,n),q=segNear(x,n);if(!q||q.d>=A+B)return h;if(q.d<=A)return q.lv;const t=(q.d-A)/B,u=t*t*(3-2*t);return q.lv+(h-q.lv)*u;}
  const cand=new Set();
  for(let i=0;i<TR.length;i++){const p=TR[i];const i0=Math.floor((p.x-RM-g.x0)/g.dx),i1=Math.floor((p.x+RM-g.x0)/g.dx),j0=Math.floor((p.n-RM-g.n0)/g.dx),j1=Math.floor((p.n+RM-g.n0)/g.dx);
    for(let jj=j0;jj<=j1;jj++)for(let ii=i0;ii<=i1;ii++)if(ii>=1&&jj>=1&&ii<w-2&&jj<g.h-2)cand.add(jj*w+ii);}
  CUTSKIP=new Set();
  for(const k of cand){const ii=k%w,jj=(k-ii)/w;let md=1e9;for(let a=0;a<=2;a++)for(let b=0;b<=2;b++){const nt=nearestTrail(g.x0+(ii+a/2)*g.dx,g.n0+(jj+b/2)*g.dx,1);if(nt.i>=0)md=Math.min(md,nt.d);}
    if(md<A+B+g.dx*0.75)CUTSKIP.add(k);}
  const F=g.dx/SUB,vmap=new Map(),pos=[],idx=[],cut=[];
  const vid=(I,J)=>{const key=I*65536+J;let v=vmap.get(key);if(v===undefined){v=pos.length/3;const x=g.x0+I*F,n=g.n0+J*F,h0=H0(x,n),h=hcut(x,n);pos.push(x,h,-n);cut.push(h-h0);vmap.set(key,v);}return v;};
  for(const k of CUTSKIP){const ii=k%w,jj=(k-ii)/w;for(let b=0;b<SUB;b++)for(let a=0;a<SUB;a++){const I=ii*SUB+a,J=jj*SUB+b;const p00=vid(I,J),p10=vid(I+1,J),p01=vid(I,J+1),p11=vid(I+1,J+1);idx.push(p00,p10,p11,p00,p11,p01);}}
  const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));geo.setIndex(new THREE.Uint32BufferAttribute(idx,1));geo.computeVertexNormals();
  const nr=geo.attributes.normal.array,col=new Float32Array(pos.length),bank=new THREE.Color(CT.bankColor||0x6e5d48);
  for(let v=0;v<pos.length/3;v++){const ny=Math.max(0.05,nr[v*3+1]),slope=Math.sqrt(1-ny*ny)/ny;const c=terrainColor(pos[v*3+1],slope,pos[v*3],-pos[v*3+2]);
    const k=Math.min(1,Math.abs(cut[v])/0.6)*0.75;c.lerp(bank,k);col[v*3]=c.r;col[v*3+1]=c.g;col[v*3+2]=c.b;}
  geo.setAttribute('color',new THREE.BufferAttribute(col,3));
  scene.add(new THREE.Mesh(geo,groundMat({vertexColors:true},1,R.biome==='yushan')));
  H=function(x,n){const ii=Math.floor((x-g.x0)/g.dx),jj=Math.floor((n-g.n0)/g.dx);if(ii>=0&&jj>=0&&ii<w&&jj<g.h&&CUTSKIP.has(jj*w+ii))return hcut(x,n);return H0(x,n);};
  TR.forEach(p=>{p.h=H(p.x,p.n);});}
const detMesh=buildGrid(DET,false,CUTSKIP);scene.add(detMesh);""")

# --- 新樹形 ---
rep("// 其他路線的植被：依 ECO 的海拔帶散布",
r"""// 台灣二葉松：細高的紅褐樹幹，上方幾團不規則、略扁的樹冠
function pineGeo(){seed=41;const list=[];const t=new THREE.CylinderGeometry(0.12,0.26,8.5,5);t.translate(0,4.25,0);list.push([t,C(0x8a5a3c)]);
  for(let i=0;i<6;i++){const a=rnd()*6.28,r=0.6+rnd()*1.5,y=5.2+i*0.75+rnd()*0.5,sz=0.8+rnd()*0.6;const g=blob(sz,0.55,0,0.45);g.translate(Math.cos(a)*r,y,Math.sin(a)*r);list.push([g,C(i%2?0xffffff:0xe2e2e2)]);
    const br=new THREE.CylinderGeometry(0.04,0.07,r+0.2,3);br.rotateZ(Math.PI/2);br.rotateY(-a);br.translate(Math.cos(a)*r/2,y-0.2,Math.sin(a)*r/2);list.push([br,C(0x6a4632)]);}
  return mergeGeos(list);}
// 台灣冷杉（黑森林）：又高又直的灰褐樹幹，樹冠窄、一層層往上收
function tallFirGeo(){seed=43;const list=[];const t=new THREE.CylinderGeometry(0.1,0.34,17,6);t.translate(0,8.5,0);list.push([t,C(0x7a7268)]);
  for(let i=0;i<8;i++){const y=6.5+i*1.35,r=Math.max(0.35,1.7-i*0.17);const g=new THREE.ConeGeometry(r,1.7,6);const pp=g.attributes.position;for(let q=0;q<pp.count;q++)pp.setXYZ(q,pp.getX(q)*(0.85+rnd()*0.3),pp.getY(q),pp.getZ(q)*(0.85+rnd()*0.3));
    g.translate((rnd()-0.5)*0.3,y,(rnd()-0.5)*0.3);list.push([g,C(i%2?0xffffff:0xe6e6e6)]);}
  const top=new THREE.ConeGeometry(0.3,1.4,5);top.translate(0,17.4,0);list.push([top,C(0xffffff)]);return mergeGeos(list);}
// 台灣鐵杉：樹冠寬、平頂、一層層橫向展開
function hemlockGeo(){seed=47;const list=[];const t=new THREE.CylinderGeometry(0.16,0.36,9,5);t.translate(0,4.5,0);list.push([t,C(0x6b5444)]);
  for(let i=0;i<5;i++){const y=4.5+i*1.2,r=2.6-i*0.35;for(let k=0;k<3;k++){const a=rnd()*6.28,g=blob(r*0.55,0.38,0,0.4);g.translate(Math.cos(a)*r*0.45,y+rnd()*0.3,Math.sin(a)*r*0.45);list.push([g,C(k?0xeeeeee:0xffffff)]);}}
  return mergeGeos(list);}
// 杜鵑灌叢：比人高的深綠團塊
function rhodoGeo(){seed=53;const list=[];for(let i=0;i<5;i++){const a=rnd()*6.28,r=i?0.5+rnd()*0.5:0,sz=0.6+rnd()*0.4;const g=blob(sz,0.9,0,0.35);g.translate(Math.cos(a)*r,0.7+rnd()*0.9,Math.sin(a)*r);list.push([g,C(i%2?0xffffff:0xe4e4e4)]);}
  const tw=new THREE.CylinderGeometry(0.04,0.07,1,4);tw.translate(0,0.5,0);list.push([tw,C(0x6a5848)]);return mergeGeos(list);}
// 倒木：橫躺的樹幹，斷口淺色
function logGeo(){const t=new THREE.CylinderGeometry(0.32,0.38,1,7,1);t.rotateZ(Math.PI/2);const e=new THREE.CircleGeometry(0.32,7);e.rotateY(Math.PI/2);e.translate(0.501,0,0);return mergeGeos([[t,C(0xffffff)],[e,C(0xd8c2a0)]]);}
// 其他路線的植被：依 ECO 的海拔帶散布""")

# --- grassH 可為函數 ---
rep("const s=(0.6+rnd()*1.1)*(E.grassH||1);","const s=(0.6+rnd()*1.1)*(typeof E.grassH==='function'?E.grassH(h):(E.grassH||1));")
rep("const s=(0.9+rnd()*1.2)*(E.grassH||1);","const s=(0.9+rnd()*1.2)*(typeof E.grassH==='function'?E.grassH(h):(E.grassH||1));")

# --- 預設樹在有 ECO.trees 時不撒 ---
rep("  if(E.tree){const broad=E.treeShape==='broad',ts=E.treeScale||1;","  if(E.tree&&!E.trees){const broad=E.treeShape==='broad',ts=E.treeScale||1;")

# --- 灌叢形狀 ---
rep("    scatter(juniperGeo(),mat,3000*qmul*(smul||1)*lenK,()=>{","    scatter(E.shrubShape==='cushion'?juniperBigGeo():juniperGeo(),mat,3000*qmul*(smul||1)*lenK,()=>{")

# --- 新的散布（接在岩石之後、buildForestEco 結尾前） ---
rep("""      q.setFromEuler(eu.set((rnd()-0.5)*0.6,rnd()*6.28,(rnd()-0.5)*0.6));const v=0.85+rnd()*0.3;c.copy(cc);c.r*=v;c.g*=v;c.b*=v;return true;});}
}""",
r"""      q.setFromEuler(eu.set((rnd()-0.5)*0.6,rnd()*6.28,(rnd()-0.5)*0.6));const v=0.85+rnd()*0.3;c.copy(cc);c.r*=v;c.g*=v;c.b*=v;return true;});}
  buildEcoExtra(count,{scatter,nearTrail,mat,mat2,m,q,sc,ps,eu,c,cc,qmul,lenK,HW});
}
// 雪山等路線：分帶的樹種、倒木、青苔大石、路面石塊、木階梯、高箭竹、碎石流（全部要在 routes.js 設定才會出現）
function inBand(h,b,fade){if(h<b[0]||h>b[1])return 0;return Math.min(1,(h-b[0])/fade,(b[1]-h)/fade);}
function buildEcoExtra(count,X){const E=ECO,{scatter,nearTrail,mat,mat2,q,sc,ps,eu,c,cc,qmul,lenK,HW}=X;
  if(E.trees){const GEO={pine:pineGeo,tallfir:tallFirGeo,hemlock:hemlockGeo,fir:firGeo,broad:broadGeo,snag:snagGeo};
    for(const tb of E.trees){const geo=(GEO[tb.shape]||firGeo)(),ts=tb.scale||1,clr=tb.clear||E.trailClear||4;
      scatter(geo,mat,count*(tb.mul||0.3),()=>{let x,n;if(rnd()<(tb.near==null?0.7:tb.near)){const a=nearTrail(tb.reach||120,clr);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)],r=10+rnd()*600,a=rnd()*6.283;x=p.x+Math.cos(a)*r;n=p.n+Math.sin(a)*r;}
        const h=H(x,n),ib=inBand(h,tb.h,tb.fade||60);if(ib<=0)return false;
        const nz=snoise(x*0.008+3,n*0.008)*0.65+snoise(x*0.03,n*0.03+7)*0.35,dn=Math.max(0,Math.min(1,(nz-(tb.gap||0))*3))*ib;if(rnd()>dn*1.3)return false;
        if(nearestTrail(x,n,1).d<clr||cleared(x,n)||slopeAt(x,n)>(tb.maxSlope||1.3))return false;
        const s=ts*(0.7+rnd()*0.5);sc.set(s*(0.85+rnd()*0.3),s*(0.8+rnd()*0.45),s*(0.85+rnd()*0.3));ps.set(x,h-0.3,-n);q.setFromEuler(eu.set((rnd()-0.5)*0.05,rnd()*6.28,(rnd()-0.5)*0.05));
        c.setHex(tb.tint||0x34573a);const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}}
  if(E.logs){const [l0,l1,lmul,lcol]=E.logs;
    scatter(logGeo(),mat,600*(lmul||1)*lenK*qmul,()=>{const a=nearTrail(28,HW+1.2),h=H(a.x,a.n);if(h<l0||h>l1||cleared(a.x,a.n)||nearestTrail(a.x,a.n,1).d<HW+1)return false;
      const len=4+rnd()*9,r=0.7+rnd()*0.6;sc.set(len,r,r);ps.set(a.x,h+0.15,-a.n);q.setFromEuler(eu.set(0,rnd()*6.28,(rnd()-0.5)*0.25));
      c.setHex(rnd()<0.45?(lcol||0x7d7462):0x6f7a4c);const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}
  if(E.boulders){const [b0,b1,bmul,bcol,moss]=E.boulders;
    scatter(boulderGeo(),mat,700*(bmul||1)*lenK*qmul,()=>{const a=nearTrail(18,HW+0.9),h=H(a.x,a.n);if(h<b0||h>b1||cleared(a.x,a.n))return false;
      const s=0.6+rnd()*rnd()*2.2;sc.set(s*(1+rnd()*0.6),s*(0.6+rnd()*0.5),s*(0.9+rnd()*0.5));ps.set(a.x,h-0.12*s,-a.n);q.setFromEuler(eu.set((rnd()-0.5)*0.3,rnd()*6.28,(rnd()-0.5)*0.3));
      c.setHex(bcol||0x8a8780);if(moss&&rnd()<moss)c.lerp(eA.setHex(0x5e7a3a),0.35+rnd()*0.35);const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}
  if(E.trailStones){for(const [t0,t1,tmul,tcol] of E.trailStones){
    scatter(slateGeo(),mat,2600*(tmul||1)*lenK*qmul,()=>{const s0=rnd()*TLEN,p=trailAt(s0),d=trailDir(s0),lv=trailLevel(s0);if(lv<t0||lv>t1)return false;
      const off=(rnd()-0.5)*2*(HW+0.15);const x=p.x-d.n*off,n=p.n+d.x*off;const s=0.18+rnd()*rnd()*0.5;sc.set(s*(1+rnd()),s*0.5,s*(0.8+rnd()*0.6));ps.set(x,lv+0.02,-n);
      q.setFromEuler(eu.set((rnd()-0.5)*0.25,rnd()*6.28,(rnd()-0.5)*0.25));c.setHex(tcol||0x8d8a84);const v=0.8+rnd()*0.4;c.r*=v;c.g*=v;c.b*=v;return true;});}}
  if(E.logSteps){const box=new THREE.BoxGeometry(1,0.14,0.16);const list=[];
    for(const [k0,k1,sp,minG] of E.logSteps){for(let s0=0;s0<TLEN;s0+=sp||3.5){const k=officialKm(s0);if(k<k0||k>k1)continue;const g=Math.abs(trailLevel(s0+2)-trailLevel(s0-2))/4;if(g<(minG||0.1))continue;list.push(s0);}}
    if(list.length){const im=new THREE.InstancedMesh(box,new THREE.MeshLambertMaterial({color:0x5e4632}),list.length),mm=new THREE.Matrix4(),qq=new THREE.Quaternion(),e2=new THREE.Euler();
      list.forEach((s0,i)=>{const p=trailAt(s0),d=trailDir(s0);qq.setFromEuler(e2.set(0,Math.atan2(-d.x,d.n)+Math.PI/2,0));mm.compose(new THREE.Vector3(p.x,trailLevel(s0)+0.05,-p.n),qq,new THREE.Vector3(HW*2+0.15,1,1));im.setMatrixAt(i,mm);});
      forest.add(im);}}
  if(E.thicket){const [t0,t1,tmul,th,tcol]=E.thicket;cc.setHex(tcol||0x8e9a4e);
    scatter(grassGeo(),mat2,9000*(tmul||1)*lenK*qmul,()=>{const a=nearTrail(6+HW,HW+0.35),h=H(a.x,a.n);if(h<t0||h>t1||cleared(a.x,a.n))return false;
      const s=(th||2)*(0.75+rnd()*0.5);sc.set(s*(0.5+rnd()*0.3),s,s*(0.5+rnd()*0.3));ps.set(a.x,h,-a.n);q.setFromEuler(eu.set(0,rnd()*6.28,0));const y=rnd();c.copy(cc);c.r*=0.85+y*0.3;c.g*=0.9+y*0.2;c.b*=0.9+y*0.2;return true;});
    scatter(rhodoGeo(),mat,2400*(tmul||1)*lenK*qmul,()=>{const a=nearTrail(9+HW,HW+0.9),h=H(a.x,a.n);if(h<t0||h>t1||cleared(a.x,a.n))return false;
      const s=(th||2)*0.55*(0.8+rnd()*0.5);sc.set(s,s*(0.9+rnd()*0.3),s);ps.set(a.x,h-0.1,-a.n);q.setFromEuler(eu.set(0,rnd()*6.28,0));c.setHex(0x2f4a2a);const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}
  if(E.scree){const [s0,scol]=E.scree;
    scatter(slateGeo(),mat,5000*qmul*lenK*(E.scree[3]||1),()=>{let x,n;if(rnd()<0.6){const a=nearTrail(60,HW+0.5);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)];x=p.x+(rnd()-0.5)*300;n=p.n+(rnd()-0.5)*300;}
      const h=H(x,n);if(h<s0||cleared(x,n))return false;const sl=slopeAt(x,n),sv=screeAt(x,n,h,sl);if(sv<0.25||rnd()>sv)return false;if(nearestTrail(x,n,1).d<HW+0.3)return false;
      const s=0.25+rnd()*rnd()*1.1;sc.set(s*(1+rnd()*0.5),s*0.6,s);ps.set(x,h-0.05*s,-n);q.setFromEuler(eu.set((rnd()-0.5)*0.5,rnd()*6.28,(rnd()-0.5)*0.5));c.setHex(scol||0x9b9893);const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}
}""")
open(p,'w',encoding='utf8').write(s);print('ok part14')
