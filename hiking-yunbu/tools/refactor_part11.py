import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:90]; s=s.replace(old,new)
# 高度範圍大的地形（聖母峰一帶）用不同精度
rep("<<8)/10-off;g.a=a;return g;}","<<8)/(g.sc||10)-off;g.a=a;return g;}")
# 雪：ECO.snow=[起始海拔, 顏色, 坡度上限]，陡坡留岩石
rep("""  if(slope>(ECO.rockSlope||0.9))tmp.lerp(eA.setHex(ECO.rockColor||0x5f5a53),Math.min(1,(slope-(ECO.rockSlope||0.9))*1.2));
  const k=0.9+nz2*0.2;""","""  if(slope>(ECO.rockSlope||0.9))tmp.lerp(eA.setHex(ECO.rockColor||0x5f5a53),Math.min(1,(slope-(ECO.rockSlope||0.9))*1.2));
  if(ECO.snow){const sn=ECO.snow,t=Math.max(0,Math.min(1,(h-sn[0])/180+(nz-0.5)*0.8))*Math.max(0,Math.min(1,((sn[2]||0.8)-slope)*2.5));if(t>0)tmp.lerp(eA.setHex(sn[1]||0xeef1f4),t);}
  const k=0.9+nz2*0.2;""")
rep("    else if(mk.type==='city'){","""    else if(mk.type==='tents'){// 營地帳篷：圓頂帳散在步道旁
      const cols=mk.colors||[0xd8642a,0xe0b43a,0x3f6fa8,0xb8352e,0x5a8a3a],y0=H(P.x,P.n);let k=0;
      for(let i=0;i<(mk.n||8)*4&&k<(mk.n||8);i++){const a=rnd()*6.283,d=(mk.spread||14)*Math.sqrt(rnd());const x=P.x+Math.cos(a)*d,n=P.n+Math.sin(a)*d;if(nearestTrail(x,n,1).d<2.2||slopeAt(x,n)>0.5)continue;
        const r=1.1+rnd()*0.6,tg=new THREE.Mesh(new THREE.SphereGeometry(r,10,5,0,Math.PI*2,0,Math.PI/2),new THREE.MeshLambertMaterial({color:cols[k%cols.length]}));tg.scale.set(1.25,0.8,1);
        tg.position.set(x-P.x,H(x,n)-y0,-(n-P.n));tg.rotation.y=rnd()*3;g.add(tg);CLEAR.push({x,n,r:r+1.5});k++;}
      g.position.set(P.x,y0,-P.n);}
    else if(mk.type==='flags'){// 石堆上拉起的一串五色小旗
      const y0=H(P.x,P.n),L=mk.len||9,pm=new THREE.MeshLambertMaterial({color:0x6b5a48});
      const cm=new THREE.MeshLambertMaterial({color:0x7d776e});for(let i=0;i<7;i++){const st=new THREE.Mesh(blob(0.5+rnd()*0.5,0.8,1,0.3),cm);st.position.set((rnd()-0.5)*1.6,0.3+i*0.18,(rnd()-0.5)*1.6);g.add(st);}
      const ends=[[0,2.6,0],[L,1.4,0]];const pole=new THREE.Mesh(new THREE.CylinderGeometry(0.05,0.06,2.8,5),pm);pole.position.set(0,1.4,0);g.add(pole);
      const pole2=new THREE.Mesh(new THREE.CylinderGeometry(0.05,0.06,1.6,5),pm);pole2.position.set(L,0.8,0);g.add(pole2);
      const fc=[0x3a6fc4,0xf2f2ee,0xc8362e,0x3d8a4a,0xe8c23a];const fl=new THREE.PlaneGeometry(0.34,0.42);
      for(let i=0;i<=Math.floor(L/0.45);i++){const u=i*0.45/L,x=u*L,yy=ends[0][1]+(ends[1][1]-ends[0][1])*u-Math.sin(u*Math.PI)*0.7;
        const f=new THREE.Mesh(fl,new THREE.MeshLambertMaterial({color:fc[i%5],side:THREE.DoubleSide}));f.position.set(x,yy-0.2,0);f.rotation.y=Math.PI/2*0.15;g.add(f);}
      g.position.set(P.x,y0,-P.n);g.rotation.y=face+(mk.rot||0.6);CLEAR.push({x:P.x,n:P.n,r:L});}
    else if(mk.type==='city'){""")
rep("let msg=`登上${R.summit.name} ${R.summit.elev} m！`;","let msg=`${R.summit.verb||'登上'}${R.summit.name} ${R.summit.elev} m！`;")
open(p,'w').write(s); print('ok part11')
