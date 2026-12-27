import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:80]; s=s.replace(old,new)
rep("function ecoColor(h,slope,x,n){\n","const eA=new THREE.Color(),eB=new THREE.Color();\nfunction ecoColor(h,slope,x,n){\n")
a=s.index('function ecoColor'); b=s.index('// 樹林密度')
s=s[:a]+s[a:b].replace('cB.setHex','eB.setHex').replace('cA.setHex','eA.setHex')+s[b:]
rep("render:()=>renderer.render(scene,camera),placeAt}; // 除錯用","render:()=>renderer.render(scene,camera),placeAt,start,camera,setAuto}; // 除錯用")
rep("  const p=llXN(mk.ll[0],mk.ll[1]);return{x:p.x,n:p.n,d:{x:1,n:0}};}","  if(!mk.ll)return{x:0,n:0,d:{x:1,n:0}};const p=llXN(mk.ll[0],mk.ll[1]);return{x:p.x,n:p.n,d:{x:1,n:0}};}")
open(p,'w').write(s); print('ok part6')
