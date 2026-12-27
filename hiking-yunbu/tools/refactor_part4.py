import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit(f'COUNT {n} != {count} for: {old[:90]}')
    s=s.replace(old,new)
rep("    scene.add(g);}\n}\n\n/* ===== 天空、星星、雲海 ===== */","""    else if(mk.type==='rail'){// 步道下坡側的黑色木樁＋鋼索欄杆（s0..s1）
      const s0=mk.s0||0,s1=Math.min(TLEN,mk.s1||TLEN),HW=(R.trailWidth||0.84)/2+0.25,pm=new THREE.MeshLambertMaterial({color:mk.color||0x2b2724});
      const posts=new THREE.InstancedMesh(new THREE.BoxGeometry(0.14,1.1,0.14),pm,Math.ceil((s1-s0)/2.5)+1),mm=new THREE.Matrix4();let k=0;const pts=[[],[]];
      for(let s=s0;s<=s1;s+=2.5){const p=trailAt(s),d=trailDir(s);const l=H(p.x-d.n*3,p.n+d.x*3),r=H(p.x+d.n*3,p.n-d.x*3);const sg=l<r?1:-1;const x=p.x-d.n*HW*sg,n=p.n+d.x*HW*sg,y=H(x,n);
        mm.makeTranslation(x,y+0.5,-n);posts.setMatrixAt(k++,mm);for(const [i,yy] of[[0,0.95],[1,0.55]])pts[i].push(new THREE.Vector3(x,y+yy,-n));}
      posts.count=k;scene.add(posts);for(const pp of pts)if(pp.length>1)scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pp),new THREE.LineBasicMaterial({color:0xb8b8b0})));continue;}
    else if(mk.type==='post'){// 高木柱（山頂標柱）
      const hh=mk.h||2.6;const col=new THREE.Mesh(new THREE.BoxGeometry(0.32,hh,0.32),new THREE.MeshLambertMaterial({color:mk.color||0x7a6650}));col.position.y=hh/2-0.2;g.add(col);
      for(const r of[0,Math.PI]){const pl=new THREE.Mesh(new THREE.PlaneGeometry(0.28,hh*0.78),new THREE.MeshLambertMaterial({map:signTex(mk.text,mk.bg||'#8a7559',mk.fg||'#2a1d12',72,360)}));pl.rotation.y=r;pl.position.set(0,hh*0.5,r?-0.165:0.165);g.add(pl);}
      g.position.set(P.x,H(P.x,P.n),-P.n);g.rotation.y=face+(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:2.5});}
    else if(mk.type==='steam'){// 噴氣孔：淡黃白地面＋白色霧團
      const y=H(P.x,P.n);const pm=new THREE.MeshBasicMaterial({color:0xf4f4f0,transparent:true,opacity:0.12,depthWrite:false});
      for(let i=0;i<26;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(1.2+rnd()*2.4,8,6),pm);const up=rnd();b.position.set((rnd()-0.5)*(10+up*12),1+up*18,(rnd()-0.5)*(10+up*12));b.scale.y=1.4;g.add(b);}
      const pad=new THREE.Mesh(new THREE.CircleGeometry(mk.r||16,20).rotateX(-Math.PI/2),new THREE.MeshLambertMaterial({color:0xcdbf86,polygonOffset:true,polygonOffsetFactor:-1}));pad.position.y=0.6;g.add(pad);
      g.position.set(P.x,y,-P.n);CLEAR.push({x:P.x,n:P.n,r:(mk.r||16)});}
    scene.add(g);}
}

/* ===== 天空、星星、雲海 ===== */""")
open(p,'w').write(s); print('ok part4')
