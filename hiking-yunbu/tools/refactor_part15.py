"""part15：玉山主峰線照街景改版。用法：python3 -I refactor_part15.py index.html（接在 part14b 之後）
新功能都是路線可選設定（routes.js）：沒設的路線畫面不變。"""
import sys
f=sys.argv[1];s=open(f,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 1. 描線資料可以是 2 m 一點；轉彎急的地方讓自動走路看近一點
rep("const STEP=ZZ?2:4;TR.forEach((p,i)=>{p.s=i*STEP;p.h=H(p.x,p.n);p.zz=ZZ?ZZ.amp[i]:0;});",
"""const STEP=ZZ?2:(TD.step||4);TR.forEach((p,i)=>{p.s=i*STEP;p.h=H(p.x,p.n);p.zz=ZZ?ZZ.amp[i]:0;});
if(TD.step){const w=Math.round(16/STEP);TR.forEach((p,i)=>{const a=TR[Math.max(0,i-w)],b=TR[Math.min(TR.length-1,i+w)],L=(Math.min(TR.length-1,i+w)-Math.max(0,i-w))*STEP;if(L>20&&Math.hypot(b.x-a.x,b.n-a.n)<L*0.72)p.hp=1;});
  TR.forEach((p,i)=>{for(let j=Math.max(0,i-w);j<=Math.min(TR.length-1,i+w);j+=2)if(TR[j].hp){p.zz=1;break;}});}""")
rep("{trail:D.trail,waypoints:D.waypoints};","{trail:D.trail,waypoints:D.waypoints,step:D.trailStep};")
rep("LW=Math.round(8/STEP),lvc","LW=Math.round((CT.smooth||8)/STEP),lvc")
rep("  function segNear(x,n)","""  // 切坡深度有上限：太深會變成壕溝
  if(CT.maxCut){const t=lvc.map((v,i)=>Math.max(cl[i]-CT.maxCut,Math.min(cl[i]+CT.maxCut*0.8,v))),w=Math.round(5/STEP);for(let i=0;i<t.length;i++){let a=0,k=0;for(let j=Math.max(0,i-w);j<=Math.min(t.length-1,i+w);j++){a+=t[j];k++;}lvc[i]=a/k;}}
  function segNear(x,n)""")
rep("scene.add(new THREE.Mesh(geo,groundMat({vertexColors:true},1,R.biome==='yushan')));","{const cm=new THREE.Mesh(geo,groundMat({vertexColors:true},1,R.biome==='yushan'));cm.name='cut';scene.add(cm);}")
# 2. 依海拔的顏色帶：路面、邊坡
rep("/* 步道切進山坡（R.trailCut）","""// 依海拔內插的顏色：b=[[海拔,0xRRGGBB],...]
const bA=new THREE.Color(),bB=new THREE.Color();
function bandColor(b,h){let i=0;while(i<b.length-2&&h>b[i+1][0])i++;const p=b[i],q=b[i+1],u=Math.max(0,Math.min(1,(h-p[0])/(q[0]-p[0])));return bA.setHex(p[1]).lerp(bB.setHex(q[1]),u);}
/* 步道切進山坡（R.trailCut）""")
rep("const k=Math.min(1,Math.abs(cut[v])/0.6)*0.75;c.lerp(bank,k);","const k=Math.min(1,Math.abs(cut[v])/0.6)*0.75;c.lerp(CT.bankBands?bandColor(CT.bankBands,pos[v*3+1]):bank,k);")
rep("const v=0.86+snoise(p.s*0.09,1)*0.26,warm=p.h>3500?0.96:1;","const v=0.86+snoise(p.s*0.09,1)*0.26,warm=p.h>3500?0.96:1;const TC=R.trailBands?bandColor(R.trailBands,p.h).toArray():TCOL;")
rep("[p.x+px*w*k,p.n+pn*w*k,p.lv,TCOL[0]*v*warm,TCOL[1]*v*warm,TCOL[2]*v]","[p.x+px*w*k,p.n+pn*w*k,p.lv,TC[0]*v*warm,TC[1]*v*warm,TC[2]*v]")
# 3. 大峭壁：上坡側隆起的光滑岩面（在步道切坡之後疊上去，腳下高度一致）
rep("const detMesh=buildGrid(DET,false,CUTSKIP);scene.add(detMesh);","""const detMesh=buildGrid(DET,false,CUTSKIP);scene.add(detMesh);
const SLABS=[];
function kmToS(k){let lo=0,hi=TLEN;for(let i=0;i<40;i++){const m=(lo+hi)/2;if(officialKm(m)<k)lo=m;else hi=m;}return lo;}
function upSide(s){const p=trailAt(s),d=trailDir(s),px=-d.n,pn=d.x;return H(p.x+px*7,p.n+pn*7)>=H(p.x-px*7,p.n-pn*7)?1:-1;}
for(const sb of (R.slabs||[])){const s0=kmToS(sb.k0),s1=kmToS(sb.k1),sm=(s0+s1)/2,sd=upSide(sm),L=sb.len||36,B=sb.bump||13,R0=sb.r0||2.2;
  const c=trailAt(sm),dA=trailAt(s0),dB=trailAt(s1),tl=Math.hypot(dB.x-dA.x,dB.n-dA.n)||1,tx=(dB.x-dA.x)/tl,tn=(dB.n-dA.n)/tl,ux=-tn*sd,un=tx*sd;
  // 以兩端連線為底邊的長方形岩面：a 沿步道、r 往上坡；步道彎進來的地方從路邊開始
  const sst=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};
  const amt=(x,n)=>{const a=((x-dA.x)*tx+(n-dA.n)*tn),r=((x-dA.x)*ux+(n-dA.n)*un);if(a<-2||a>tl+2||r>L*1.7||r<-25)return 0;const nt=nearestTrail(x,n,1),d=nt.i>=0?nt.d:99;if(d<R0||(r<0&&d>8))return 0;
    return sst(R0,R0+L*0.8,Math.min(d,Math.max(r,d*0.5)))*(1-sst(L,L*1.7,r))*sst(-2,tl*0.16,a)*(1-sst(tl*0.84,tl+2,a));};
  const Hs=H;H=(x,n)=>Hs(x,n)+amt(x,n)*B;SLABS.push({in:(x,n)=>{const a=((x-dA.x)*tx+(n-dA.n)*tn),r=((x-dA.x)*ux+(n-dA.n)*un);return a>tl*0.04&&a<tl*0.96&&r>-20&&r<L*1.08&&amt(x,n)>0.0;}});
  const st=1,na=Math.ceil((tl+4)/st),nr=Math.ceil((L*1.7+22)/st),pos=[],col=[],idx=[],id=new Map(),cc=new THREE.Color(),c2=new THREE.Color();
  const vid=(i,j)=>{const k=i*1000+j;let v=id.get(k);if(v!==undefined)return v;const a=-2+i*st,r=-22+j*st,x=dA.x+tx*a+ux*r,n=dA.n+tn*a+un*r,m=amt(x,n);
    if(m<=0.002){id.set(k,-1);return-1;}v=pos.length/3;const h=H(x,n)+0.06+(snoise(x*0.45,n*0.45)-0.5)*0.5*Math.min(1,m*4);pos.push(x,h,-n);
    // 灰褐岩面：直向水痕、赭色苔線、上緣接草坡
    const w=snoise(a*0.32+snoise(r*0.08,3)*2.2,r*0.03),w2=snoise(a*0.9+7,r*0.07),big=snoise(a*0.06+3,r*0.06);
    cc.setHex(0x77716a).lerp(c2.setHex(0x9a958e),Math.max(0,big-0.45)*1.3).lerp(c2.setHex(0x4b4641),Math.max(0,w-0.55)*1.5);
    if(w2>0.74)cc.lerp(c2.setHex(0x8a6a38),(w2-0.74)*3);const top=sst(L*0.95,L*1.35,r);if(top>0)cc.lerp(c2.setHex(0x4c5a34),top);
    col.push(cc.r,cc.g,cc.b);id.set(k,v);return v;};
  for(let i=0;i<na;i++)for(let j=0;j<nr;j++){const a=vid(i,j),b=vid(i+1,j),d=vid(i,j+1),e=vid(i+1,j+1);if(a<0||b<0||d<0||e<0)continue;idx.push(a,b,e,a,e,d);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(idx);g.computeVertexNormals();
  scene.add(new THREE.Mesh(g,groundMat({vertexColors:true,side:THREE.DoubleSide},2)));}
function onSlab(x,n){for(const b of SLABS)if(b.in(x,n))return true;return false;}""")
rep("function cleared(x,n){for","function cleared(x,n){if(SLABS.length&&onSlab(x,n))return true;for")
# 4. 玉山植被：有 ECO.trees 就用分帶樹種，原本單一樹種的樹林不畫；高處石塊帶赭色
rep("  scatter(firGeo(),mat,count,()=>{let x,n;if(rnd()<0.55){const a=nearTrail(160,6);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)],r=10+rnd()*700,a=rnd()*6.283;x=p.x+Math.cos(a)*r;n=p.n+Math.sin(a)*r;}\n    const h=H(x,n);if(h<2450",
"  if(!ECO.trees)scatter(firGeo(),mat,count,()=>{let x,n;if(rnd()<0.55){const a=nearTrail(160,6);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)],r=10+rnd()*700,a=rnd()*6.283;x=p.x+Math.cos(a)*r;n=p.n+Math.sin(a)*r;}\n    const h=H(x,n);if(h<2450")
rep("const jcol=()=>{const y=rnd();c.setRGB(0.27+y*0.1,0.35+y*0.09,0.15+y*0.04);};","const och=()=>{if(ECO.ochre&&rnd()<ECO.ochre){const k=0.5+rnd()*0.5;c.r*=1+0.2*k;c.g*=1-0.06*k;c.b*=1-0.3*k;}};const jcol=()=>{const y=rnd();if(ECO.juniper)c.setHex(ECO.juniper).multiplyScalar(0.8+y*0.45);else c.setRGB(0.27+y*0.1,0.35+y*0.09,0.15+y*0.04);};")
rep("const v=0.46+rnd()*0.16,w=rnd()*0.05;c.setRGB(v+w,v+w*0.5,v-0.03);return true;});","const v=0.46+rnd()*0.16,w=rnd()*0.05;c.setRGB(v+w,v+w*0.5,v-0.03);och();return true;});")
rep("const v=0.58+rnd()*0.22;c.setRGB(v+0.02,v+0.01,v-0.03);return true;});","const v=0.58+rnd()*0.22;c.setRGB(v+0.02,v+0.01,v-0.03);och();return true;});")
a="    q.setFromEuler(eu.set(0.9+(rnd()-0.5)*0.5,0.6+(rnd()-0.5)*0.6,(rnd()-0.5)*0.5));const v=0.3+rnd()*0.14;c.setRGB(v+0.04,v+0.02,v-0.02);return true;});\n}"
rep(a,a[:-1]+"  if(ECO.trees)buildEcoExtra(count,{scatter,nearTrail,mat,mat2,m,q,sc,ps,eu,c,cc:new THREE.Color(),qmul,lenK:Math.min(1.6,TLEN/4000),HW:TW});\n}")
rep("const x=p.x-d.n*off,n=p.n+d.x*off;const s=0.18+rnd()*rnd()*0.5;","if(onBridge(s0))return false;const x=p.x-d.n*off,n=p.n+d.x*off;const s=0.18+rnd()*rnd()*0.5;")
rep("function buildEcoExtra(count,X){const E=ECO,","function onBridge(s){for(const b of BRIDGES)if(s>b.s0-0.4&&s<b.s1+0.4)return b;return null;}\nfunction buildEcoExtra(count,X){buildTrailside(X);const E=ECO,")
# 5. 路邊的牆（芒草、箭竹、灌叢、圓柏）、岩壁、石板階、木棧橋、立柱鐵鍊、石砌擋土牆
rep("// 雪山等路線：分帶的樹種","""// 箭竹：一叢細桿，葉子從腰部往上長、往外垂
function bambooGeo(){const pos=[],col=[];seed=61;for(let i=0;i<7;i++){const a=rnd()*6.28,ox=(rnd()-0.5)*0.5,oz=(rnd()-0.5)*0.5,L=0.75+rnd()*0.35,ln=0.1+rnd()*0.22,dx=Math.cos(a),dz=Math.sin(a),px=-dz*0.012,pz=dx*0.012;
    pos.push(ox+px,0,oz+pz,ox-px,0,oz-pz,ox+dx*ln,L,oz+dz*ln);col.push(0.62,0.55,0.36,0.62,0.55,0.36,0.85,0.85,0.55);
    for(let k=0;k<6;k++){const t=0.28+rnd()*0.7,y=t*L,b=rnd()*6.28,ll=0.2+rnd()*0.16,w=0.022+rnd()*0.014,bx=Math.cos(b),bz=Math.sin(b),qx=-bz*w,qz=bx*w,cx=ox+dx*ln*t,cz=oz+dz*ln*t,g=0.55+t*0.5;
      pos.push(cx+qx,y+0.02,cz+qz,cx-qx,y+0.02,cz-qz,cx+bx*ll,y-0.02+rnd()*0.1,cz+bz*ll);col.push(0.8*g,0.86*g,0.6*g,0.8*g,0.86*g,0.6*g,g,g,0.75*g);}}
  return upGeo(pos,col);}
// 層狀岩壁：幾片錯開的厚岩板疊在一起
function ledgeGeo(){seed=67;const list=[];let y=0;for(let i=0;i<4;i++){const h=0.2+rnd()*0.16,g=new THREE.BoxGeometry(1.1-i*0.1+rnd()*0.15,h,0.8-i*0.08,2,1,1),p=g.attributes.position,mm=new Map();
    for(let k=0;k<p.count;k++){const key=[p.getX(k),p.getY(k),p.getZ(k)].map(v=>v.toFixed(2)).join();if(!mm.has(key))mm.set(key,[(rnd()-0.5)*0.14,(rnd()-0.5)*0.07,(rnd()-0.5)*0.14]);const j=mm.get(key);p.setXYZ(k,p.getX(k)+j[0],p.getY(k)+j[1],p.getZ(k)+j[2]);}
    g.translate((rnd()-0.5)*0.16,y+h/2,(rnd()-0.5)*0.12-i*0.05);y+=h*0.92;list.push([g,C([0xffffff,0xdcd6cc,0xf2ece2,0xcfc8be][i])]);}
  return mergeGeos(list);}
function buildTrailside(X){const {scatter,mat,mat2,q,sc,ps,eu,c,cc,qmul,HW}=X,SG={grass:grassGeo,bamboo:bambooGeo,rhodo:rhodoGeo,juniper:juniperBigGeo,ledge:ledgeGeo,fern:fernGeo};
  // R.trailside：[{k:[起,迄], geo, n:每公尺幾叢, h:[最矮,最高], up:上坡側比例, off:[離路邊最近,最遠], col:[顏色...], wide}]
  for(const w of (R.trailside||[])){const s0=kmToS(w.k[0]),s1=kmToS(w.k[1]),leaf=w.geo==='grass'||w.geo==='bamboo'||w.geo==='fern',[o0,o1]=w.off||[0.2,2.5],[h0,h1]=w.h||[1,1.5],wd=w.wide||1;
    scatter(SG[w.geo](),leaf?mat2:mat,(s1-s0)*w.n*qmul,()=>{const s=s0+rnd()*(s1-s0),p=trailAt(s),d=trailDir(s),u=upSide(s),isUp=rnd()<(w.up==null?0.6:w.up),sd=isUp?u:-u,r=HW+o0+Math.pow(rnd(),1.4)*(o1-o0);
      const x=p.x-d.n*r*sd,n=p.n+d.x*r*sd,nt=nearestTrail(x,n,1);const f=isUp?1:(w.down||0.6),hh=(h0+rnd()*(h1-h0))*f,ww=hh*(0.75+rnd()*0.4)*wd;
      if(cleared(x,n)||nt.d<HW+o0*0.8+ww*(leaf?0.32:(w.fat||0.45)))return false;const h=H(x,n);if(w.max&&h>w.max)return false;
      const br=onBridge(s);if(br&&!isUp&&r<HW+1.2)return false;
      sc.set(ww,hh,ww);ps.set(x,h-(leaf?0:hh*0.08),-n);if(w.geo==='ledge')q.setFromEuler(eu.set((rnd()-0.5)*0.12,Math.atan2(d.n,d.x)+(rnd()-0.5)*0.5,0.08+(rnd()-0.5)*0.12));else q.setFromEuler(eu.set(0,rnd()*6.28,0));
      c.setHex(w.col[Math.floor(rnd()*w.col.length)]);const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}
}
const BRIDGES=(R.bridges||[]).map(b=>{const s0=kmToS(b.k);return Object.assign({s0,s1:s0+b.len},b);});
function buildTrailWorks(){const mm=new THREE.Matrix4(),qq=new THREE.Quaternion(),e2=new THREE.Euler(0,0,0,'YXZ'),v=new THREE.Vector3(),one=new THREE.Vector3(1,1,1),HW=TW;
  const inst=(geo,color,list)=>{if(!list.length)return;const im=new THREE.InstancedMesh(geo,new THREE.MeshLambertMaterial({color}),list.length);list.forEach((L,i)=>{mm.compose(v.set(L[0],L[1],L[2]),qq.setFromEuler(e2.set(L[4]||0,L[3],L[5]||0)),L[6]||one);im.setMatrixAt(i,mm);});im.computeBoundingSphere&&im.computeBoundingSphere();scene.add(im);};
  const at=(s,o,dy)=>{const p=trailAt(s),d=trailDir(s);return[p.x-d.n*o,trailLevel(s)+dy,-(p.n+d.x*o),Math.atan2(-d.x,d.n)];},pitch=(s,L)=>Math.atan2(trailLevel(s+L/2)-trailLevel(s-L/2),L);
  // 兩點之間的桿子：沿 z 軸長 1 的盒子拉長
  const bar=(a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],l=Math.hypot(dx,dy,dz);return[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,Math.atan2(dx,dz),-Math.asin(dy/l),0,new THREE.Vector3(1,1,l+0.04)];};
  for(const b of BRIDGES){const pl=[],cb=[],post=[],rl=[],wB=HW+0.22;
    for(let s=b.s0;s<=b.s1;s+=0.3){const a=at(s,0,0.07);a[4]=pitch(s,2);a[5]=0;pl.push(a);}
    for(const sd of[-1,1]){const rail=b.rail==='both'||(b.rail==='down'&&sd!==upSide((b.s0+b.s1)/2));
      for(let s=b.s0;s<b.s1-0.1;s+=2){const e=Math.min(b.s1,s+2);cb.push(bar(at(s,wB*sd,0.16),at(e,wB*sd,0.16)));if(rail)for(const y of[0.62,1.05])rl.push(bar(at(s,(wB+0.03)*sd,y),at(e,(wB+0.03)*sd,y)));}
      if(rail)for(let s=b.s0;s<=b.s1+0.01;s+=2){post.push(at(s,(wB+0.03)*sd,0.5));}}
    inst(new THREE.BoxGeometry(HW*2+0.5,0.07,0.26),b.plank||0x9a8f80,pl);inst(new THREE.BoxGeometry(0.13,0.14,1),b.curb||0x6b5d4c,cb);inst(new THREE.BoxGeometry(0.14,1.3,0.14),b.color||0x3a332c,post);inst(new THREE.BoxGeometry(0.1,0.1,1),b.color||0x3a332c,rl);}
  // 立柱與鐵鍊
  for(const ch of (R.chains||[])){const s0=kmToS(ch.k[0]),s1=Math.min(TLEN-(ch.end||0),kmToS(ch.k[1])),gap=ch.gap||4,post=[],lk=[];const sides=ch.side==='both'?[1,-1]:[ch.side==='up'?1:-1];
    for(const f of sides){let prev=null;for(let s=s0;s<=s1;s+=gap){const o=(HW+0.62)*upSide(s)*f,b=at(s,o,0);const y0=Math.min(b[1],H(b[0],-b[2]));const top=[b[0],b[1]+1.0,b[2]];
        post.push([b[0],(y0-0.3+top[1]+0.06)/2,b[2],b[3],(rnd()-0.5)*0.08,(rnd()-0.5)*0.1,new THREE.Vector3(1,top[1]+0.06-(y0-0.3),1)]);
        if(prev&&Math.hypot(top[0]-prev[0],top[2]-prev[2])<gap*1.4){const N=Math.round(gap/0.1);for(const dy of (ch.two?[0,-0.42]:[0])){let a=null;for(let i=0;i<=N;i++){const u=i/N,q1=[prev[0]+(top[0]-prev[0])*u,prev[1]+dy+(top[1]-prev[1])*u-Math.sin(u*Math.PI)*0.28,prev[2]+(top[2]-prev[2])*u];if(a){const L=bar(a,q1);L[5]=i%2?1.57:0;lk.push(L);}a=q1;}}}
        prev=top;}}
    inst(new THREE.CylinderGeometry(0.05,0.06,1,6),ch.color||0x9a9b97,post);inst(new THREE.BoxGeometry(0.012,0.038,0.86),0x73757a,lk);}
  // 石板階
  for(const [k0,k1,sp] of (R.stoneSteps||[])){const L=[];for(let s=kmToS(k0);s<kmToS(k1);s+=sp){if(onBridge(s))continue;const a=at(s,(rnd()-0.5)*0.12,0.03);a[3]+=(rnd()-0.5)*0.2;a[6]=new THREE.Vector3(0.9+rnd()*0.25,1,0.8+rnd()*0.5);L.push(a);}
    inst(new THREE.BoxGeometry(HW*2+0.15,0.16,0.5),0x6f6d69,L);}
  // 石砌擋土牆：貼著上坡側
  for(const w of (R.stoneWalls||[])){const s0=kmToS(w.k[0]),s1=kmToS(w.k[1]),pos=[],uv=[],idx=[],o=HW+0.55;let i=0;
    for(let s=s0;s<=s1;s+=1){const sd=w.side||upSide(s),f=Math.min(1,(s-s0)/3,(s1-s)/3),hh=(w.h||2.2)*(0.35+0.65*f),a=at(s,o*sd,0),b=at(s,(o+0.12)*sd,0),t=at(s,(o+0.7)*sd,0);
      pos.push(a[0],a[1]-0.6,a[2],b[0],b[1]+hh,b[2],t[0],b[1]+hh,t[2]);const u=(s-s0)/2.6;uv.push(u,-0.25,u,hh/2.4,u,hh/2.4+0.3);if(i>0){const p=(i-1)*3,q=i*3;for(let k=0;k<2;k++)idx.push(p+k,q+k,q+k+1,p+k,q+k+1,p+k+1);}i++;}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();
    scene.add(new THREE.Mesh(g,new THREE.MeshLambertMaterial({map:stoneTex(118),side:THREE.DoubleSide})));}
}
// 雪山等路線：分帶的樹種""")
rep("/* ===== 其他路線的地標（R.marks） ===== */","buildTrailWorks();\n\n/* ===== 其他路線的地標（R.marks） ===== */")
# 6. 主峰石台避開步道
rep("const off=3.2,x=SUMMIT.x-off,n=SUMMIT.n+1.5;","let x=SUMMIT.x-3.2,n=SUMMIT.n+1.5;if(TD.step){const d=trailDir(TLEN-4);x=SUMMIT.x+d.x*4.6;n=SUMMIT.n+d.n*4.6;}")
# 7. 換了步道走向（R.trailV）：舊存檔的位置移到新步道上最近的點，紀錄不動
rep("function resnap(){const nt=nearestTrail(S.x,S.n,6);if(nt.i>=0)S.s=TR[nt.i].s;}","""function resnap(){const nt=nearestTrail(S.x,S.n,6);if(nt.i>=0)S.s=TR[nt.i].s;
  if(R.trailV&&S.trv!==R.trailV){const p=trailAt(S.s);if(nt.i>=0&&nt.d<140){S.x=p.x;S.n=p.n;}S.trv=R.trailV;}}""")
rep("Object.assign(S,hd);if(!hd.wxv)","delete S.trv;Object.assign(S,hd);if(!hd.wxv)")
rep("if(mode==='cont'&&sv){Object.assign(S,sv);","if(mode==='cont'&&sv){delete S.trv;Object.assign(S,sv);")
rep("const STAMPS=R.stamps||","if(R.trailV)S.trv=R.trailV;\nconst STAMPS=R.stamps||")
open(f,'w',encoding='utf8').write(s);print('ok',len(s))
