import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:90]; s=s.replace(old,new)
# 樹色可混入秋色（ECO.treeTints:[[顏色,比例],...]）
rep("c.setHex(E.treeTint||(broad?0x3f6a34:0x34573a));const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}",
    "c.setHex(E.treeTint||(broad?0x3f6a34:0x34573a));if(E.treeTints){let r=rnd();for(const [tc,pr] of E.treeTints){if(r<pr){c.setHex(tc);break;}r-=pr;}}const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}")
# 伐木台車鐵軌
rep("    else if(mk.type==='city'){","""    else if(mk.type==='rails'){// 舊伐木台車鐵軌：枕木＋兩條鐵軌，沿步道 s0..s1
      const s0=mk.s0||0,s1=Math.min(TLEN,mk.s1||TLEN),n1=Math.floor((s1-s0)/0.7),gy=s=>{const p=trailAt(s);return typeof trailLevel==='function'?trailLevel(s):H(p.x,p.n);};
      const sl=new THREE.InstancedMesh(new THREE.BoxGeometry(1.3,0.1,0.22),new THREE.MeshLambertMaterial({color:0x4e3d2e}),n1),mm=new THREE.Matrix4(),qq=new THREE.Quaternion(),e2=new THREE.Euler();
      for(let i=0;i<n1;i++){const s=s0+i*0.7,p=trailAt(s),d=trailDir(s);qq.setFromEuler(e2.set(0,Math.atan2(-d.x,d.n),0));mm.compose(new THREE.Vector3(p.x,gy(s)+0.03,-p.n),qq,new THREE.Vector3(1,1,1));sl.setMatrixAt(i,mm);}
      scene.add(sl);for(const sg of[-1,1]){const pts=[];for(let s=s0;s<=s1;s+=1.5){const p=trailAt(s),d=trailDir(s),x=p.x-d.n*0.38*sg,n=p.n+d.x*0.38*sg;pts.push(new THREE.Vector3(x,gy(s)+0.13,-n));}
        scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),new THREE.LineBasicMaterial({color:0x6a5444})));}
      continue;}
    else if(mk.type==='city'){""")
open(p,'w').write(s); print('ok part9')
