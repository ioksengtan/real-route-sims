import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:90]; s=s.replace(old,new)
rep("const im=new THREE.InstancedMesh(pl,wood2,n1),","const im=new THREE.InstancedMesh(pl,mk.color?new THREE.MeshLambertMaterial({color:mk.color}):wood2,n1),")
rep("const posts=new THREE.InstancedMesh(new THREE.CylinderGeometry(0.04,0.05,1,5),wood,Math.ceil((s1-s0)/4)*2);","const posts=new THREE.InstancedMesh(new THREE.CylinderGeometry(0.04,0.05,1,5),mk.post?new THREE.MeshLambertMaterial({color:mk.post}):wood,Math.ceil((s1-s0)/4)*2);")
rep("new THREE.LineBasicMaterial({color:0xd8cfae})));}\n      continue;}","new THREE.LineBasicMaterial({color:mk.rope||0xd8cfae})));}\n      continue;}")
rep("    scene.add(g);}\n}\n\n/* ===== 天空、星星、雲海 ===== */","""    else if(mk.type==='city'){// 城市：低處平地散布方塊樓房（R.marks 的 max：海拔上限）
      const geo=new THREE.BoxGeometry(1,1,1);geo.translate(0,0.5,0);const cm=new THREE.MeshLambertMaterial({vertexColors:false});
      const N=mk.n||2500,im=new THREE.InstancedMesh(geo,new THREE.MeshLambertMaterial(),N),mm=new THREE.Matrix4(),q2=new THREE.Quaternion(),cc=new THREE.Color();let k=0,t=0;
      const G=[DET,FAR];while(k<N&&t<N*20){t++;const g2=rnd()<0.6?DET:FAR;const x=g2.x0+rnd()*(g2.w-1)*g2.dx,n=g2.n0+rnd()*(g2.h-1)*g2.dx;if(g2===FAR&&x>DET.x0&&x<detX1&&n>DET.n0&&n<detN1)continue;
        const far=Math.hypot(x-TR[0].x,n-TR[0].n);if(far>(mk.r||9000))continue;const h=H(x,n);if(h>(mk.max||30)||slopeAt(x,n)>0.12||nearestTrail(x,n,2).d<60)continue;
        const bw=14+rnd()*28,bd=14+rnd()*28,bh=(8+rnd()*rnd()*70)*(far>3000?1.3:1);q2.setFromAxisAngle(new THREE.Vector3(0,1,0),(mk.rot||0)+(rnd()<0.5?0:Math.PI/2)+(rnd()-0.5)*0.1);
        mm.compose(new THREE.Vector3(x,h-1,-n),q2,new THREE.Vector3(bw,bh,bd));im.setMatrixAt(k,mm);const v=0.55+rnd()*0.35;cc.setRGB(v,v*0.98,v*0.94);im.setColorAt(k,cc);k++;}
      im.count=k;scene.add(im);
      {const lp=[],v3=new THREE.Vector3(),sc3=new THREE.Vector3(),q3=new THREE.Quaternion();for(let i=0;i<k;i++){im.getMatrixAt(i,mm);mm.decompose(v3,q3,sc3);const m2=Math.ceil(sc3.y/12);
        for(let j=0;j<m2*2;j++){const sx=(rnd()-0.5)*sc3.x,sz=(rnd()-0.5)*sc3.z;lp.push(v3.x+sx,v3.y+2+rnd()*sc3.y,v3.z+sz);}}
        const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(lp,3));
        const pts=new THREE.Points(lg,new THREE.PointsMaterial({color:0xffd9a0,size:2,sizeAttenuation:false,transparent:true,opacity:0,depthWrite:false}));scene.add(pts);(window._nightPts=window._nightPts||[]).push(pts);}
      continue;}
    else if(mk.type==='tower'){// 摩天塔：疊起來的節（原創造型，比例參考真實高度 mk.h）
      const hh=mk.h||500,y=H(P.x,P.n),gm=new THREE.MeshLambertMaterial({color:0x6f8f8a}),dm=new THREE.MeshLambertMaterial({color:0x4d6662});
      const base=new THREE.Mesh(new THREE.BoxGeometry(hh*0.16,hh*0.2,hh*0.16),dm);base.position.y=hh*0.1;g.add(base);
      for(let i=0;i<8;i++){const seg=new THREE.Mesh(new THREE.CylinderGeometry(hh*0.075,hh*0.055,hh*0.08,4),gm);seg.rotation.y=Math.PI/4;seg.position.y=hh*(0.24+i*0.08);g.add(seg);}
      const top=new THREE.Mesh(new THREE.BoxGeometry(hh*0.05,hh*0.08,hh*0.05),dm);top.position.y=hh*0.9;g.add(top);
      const sp=new THREE.Mesh(new THREE.CylinderGeometry(hh*0.004,hh*0.008,hh*0.12,6),new THREE.MeshLambertMaterial({color:0xc8d0d0}));sp.position.y=hh*0.99;g.add(sp);
      {const lp=[];for(let i=0;i<900;i++){const yy=hh*(0.05+rnd()*0.86),r=yy<hh*0.2?hh*0.08:hh*0.07*(1.05-((yy-hh*0.24)%(hh*0.08))/(hh*0.08)*0.3),a=rnd()*6.283;lp.push(Math.cos(a)*r,yy,Math.sin(a)*r);}
        const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(lp,3));const pts=new THREE.Points(lg,new THREE.PointsMaterial({color:0xfff0c8,size:1.6,sizeAttenuation:false,transparent:true,opacity:0,depthWrite:false}));g.add(pts);(window._nightPts=window._nightPts||[]).push(pts);}
      g.position.set(P.x,y,-P.n);}
    else if(mk.type==='boulders'){// 巨石群
      const y0=H(P.x,P.n);for(let i=0;i<(mk.n||6);i++){const r=(mk.size||4)*(0.7+rnd()*0.6);const b=new THREE.Mesh(blob(r,0.8+rnd()*0.5,1,0.35),new THREE.MeshLambertMaterial({color:mk.color||0x8a8378}));
        const a=i/(mk.n||6)*6.28+rnd(),d=(mk.spread||9)*(0.4+rnd()*0.6);const x=P.x+Math.cos(a)*d,n=P.n+Math.sin(a)*d;if(nearestTrail(x,n,1).d<r+0.6)continue;b.position.set(x-P.x,H(x,n)-y0+r*0.4,-(n-P.n));g.add(b);CLEAR.push({x,n,r:r+1});}
      g.position.set(P.x,y0,-P.n);}
    scene.add(g);}
}

/* ===== 天空、星星、雲海 ===== */""")
rep("if(window._marksWin)for(const m of window._marksWin)m.color.setHex(deg<2?0xffd27a:0x8a7a62);","if(window._marksWin)for(const m of window._marksWin)m.color.setHex(deg<2?0xffd27a:0x8a7a62);if(window._nightPts)for(const p of window._nightPts)p.material.opacity=Math.max(0,Math.min(1,(3-deg)/7));")
open(p,'w').write(s); print('ok part7')
