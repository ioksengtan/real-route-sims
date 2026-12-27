import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit(f'COUNT {n} != {count} for: {old[:90]}')
    s=s.replace(old,new)
if "const TW=0.42,TSK=0.9;" in s:  # 玉山 thread 的水平步道版本
    rep("const TW=0.42,TSK=0.9;","const TW=(R.trailWidth||0.84)/2,TSK=0.9,TCOL=R.trailColor||[0.5,0.48,0.44];")
    rep("[p.x+px*w*k,p.n+pn*w*k,p.lv,0.5*v*warm,0.48*v*warm,0.44*v]","[p.x+px*w*k,p.n+pn*w*k,p.lv,TCOL[0]*v*warm,TCOL[1]*v*warm,TCOL[2]*v]")
else:
    rep("{const pos=[],col=[],idx=[],wd=0.42;","{const pos=[],col=[],idx=[],wd=(R.trailWidth||0.84)/2,tc=R.trailColor||[0.5,0.48,0.44];")
    rep("col.push(0.5*v*warm,0.48*v*warm,0.44*v);","col.push(tc[0]*v*warm,tc[1]*v*warm,tc[2]*v);")
rep("const qmul=count/CONFIG.treeCount.mid,lenK=Math.max(0.35,Math.min(1.6,TLEN/4000));","const qmul=count/CONFIG.treeCount.mid,lenK=Math.max(0.35,Math.min(1.6,TLEN/4000)),HW=(R.trailWidth||0.84)/2;")
rep("scatter(grassGeo(),mat2,15000*qmul*(gmul||1)*lenK,()=>{const a=nearTrail(7,0.5),","scatter(grassGeo(),mat2,15000*qmul*(gmul||1)*lenK,()=>{const a=nearTrail(7+HW,HW+0.25),")
rep("if(E.fern)scatter(fernGeo(),mat2,2600*qmul*lenK,()=>{const a=nearTrail(5,0.5),","if(E.fern)scatter(fernGeo(),mat2,2600*qmul*lenK,()=>{const a=nearTrail(5+HW,HW+0.3),")
rep("if(rnd()<0.45){const a=nearTrail(5,0.3);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)];x=p.x+(rnd()-0.5)*220;n=p.n+(rnd()-0.5)*220;}\n      const h=H(x,n);if(h<r0","if(rnd()<0.45){const a=nearTrail(5+HW,0.3);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)];x=p.x+(rnd()-0.5)*220;n=p.n+(rnd()-0.5)*220;}\n      const h=H(x,n);if(h<r0")
rep("const big=nearestTrail(x,n,1).d<1.0?0.35:1;const s=(0.25+rnd()*rnd()*1.8)*big;","const big=nearestTrail(x,n,1).d<HW+0.6?0.35:1;const s=(0.25+rnd()*rnd()*1.8)*big;")
# steps: contiguous boards + rope
rep("const s0=mk.s0||0,s1=Math.min(TLEN,mk.s1||TLEN);const pl=new THREE.BoxGeometry(1.0,0.08,0.28);const n1=Math.floor((s1-s0)/0.9);",
    "const s0=mk.s0||0,s1=Math.min(TLEN,mk.s1||TLEN);const pl=new THREE.BoxGeometry(1.05,0.22,0.62);const n1=Math.floor((s1-s0)/0.6);")
rep("for(let i=0;i<n1;i++){const s=s0+i*0.9,p=trailAt(s),d=trailDir(s);qq.setFromEuler(e2.set(0,Math.atan2(-d.x,d.n),0));mm.compose(new THREE.Vector3(p.x,H(p.x,p.n)+0.12,-p.n),qq,new THREE.Vector3(1,1,1));im.setMatrixAt(i,mm);}",
    "for(let i=0;i<n1;i++){const s=s0+i*0.6,p=trailAt(s),d=trailDir(s);qq.setFromEuler(e2.set(0,Math.atan2(-d.x,d.n),0));mm.compose(new THREE.Vector3(p.x,(typeof trailLevel==='function'?trailLevel(s):Math.max(H(p.x,p.n),H(p.x+d.x*0.3,p.n+d.n*0.3)))+0.02,-p.n),qq,new THREE.Vector3(1,1,1));im.setMatrixAt(i,mm);}")
rep("posts.count=k;scene.add(posts);continue;}","posts.count=k;scene.add(posts);\n      for(const sg of[-1,1]){const pts=[];for(let s=s0;s<=s1;s+=2){const p=trailAt(s),d=trailDir(s),x=p.x-d.n*0.75*sg,n=p.n+d.x*0.75*sg;pts.push(new THREE.Vector3(x,H(x,n)+0.85,-n));}\n        if(pts.length>1)scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),new THREE.LineBasicMaterial({color:0xd8cfae})));}\n      continue;}")
open(p,'w').write(s); print('ok part3')
