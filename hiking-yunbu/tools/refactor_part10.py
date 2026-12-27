import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:90]; s=s.replace(old,new)
rep("    else if(mk.type==='city'){","""    else if(mk.type==='lake'){// 湖面：依多邊形（經緯度）畫在 mk.level 的水面
      const sh=new THREE.Shape();mk.poly.forEach((q,i)=>{const p=llXN(q[0],q[1]);i?sh.lineTo(p.x,p.n):sh.moveTo(p.x,p.n);});
      const geo=new THREE.ShapeGeometry(sh);geo.rotateX(-Math.PI/2);
      const wm=new THREE.MeshLambertMaterial({color:mk.color||0x3f6f73,transparent:true,opacity:0.92,polygonOffset:true,polygonOffsetFactor:-1});
      const lk=new THREE.Mesh(geo,wm);lk.position.y=mk.level;scene.add(lk);(window._lakes=window._lakes||[]).push(lk);
      mk.poly.forEach((q,i)=>{if(i%2)return;const p=llXN(q[0],q[1]);CLEAR.push({x:p.x,n:p.n,r:mk.clear||32});});continue;}
    else if(mk.type==='deck'){// 木造觀景平台＋欄杆
      const y0=H(P.x,P.n)+0.3,dk=new THREE.Mesh(new THREE.BoxGeometry(5,0.18,3.4),wood2);g.add(dk);
      const legs=new THREE.BoxGeometry(0.16,4,0.16);for(const [lx,lz] of[[-2.4,-1.6],[2.4,-1.6],[-2.4,1.6],[2.4,1.6]]){const l=new THREE.Mesh(legs,wood);l.position.set(lx,-2,lz);g.add(l);}
      for(const yy of[0.55,1.0]){const r=new THREE.Mesh(new THREE.BoxGeometry(5,0.08,0.08),wood);r.position.set(0,yy,1.65);g.add(r);for(const sx of[-1,1]){const r2=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.08,3.3),wood);r2.position.set(sx*2.45,yy,0);g.add(r2);}}
      for(const px_ of[-2.45,0,2.45]){const pp=new THREE.Mesh(new THREE.BoxGeometry(0.12,1.1,0.12),wood);pp.position.set(px_,0.55,1.65);g.add(pp);}
      g.position.set(P.x,y0,-P.n);const si=P.si;g.rotation.y=si?Math.atan2(si.px,-si.pn)+Math.PI:(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:5});
      if(mk.view){const t=llXN(mk.view[0],mk.view[1]),L=Math.hypot(t.x-P.x,t.n-P.n);for(let d=0;d<L;d+=8){const u=d/L;CLEAR.push({x:P.x+(t.x-P.x)*u,n:P.n+(t.n-P.n)*u,r:6+d*0.25});}}}
    else if(mk.type==='city'){""")
open(p,'w').write(s); print('ok part10')
