import sys
p=sys.argv[1]; s=open(p).read()
for o,n in [("`距${R.summit.short} ${Math.max(0,left).toFixed(1)}K`];","`距${R.endShort||R.summit.short} ${Math.max(0,left).toFixed(1)}K`];"),
 ("WPS.forEach((w,i)=>{if(i>0&&i<WPS.length-1&&!/叉路口|登山口$/.test(w.name))addSign(w);});","WPS.forEach((w,i)=>{const own=(R.marks||[]).some(m=>m.at===i||m.at===w.name||(m.at<0&&WPS.length+m.at===i));if(i>0&&i<WPS.length-1&&!own&&!/叉路口|登山口$/.test(w.name))addSign(w);});"),
 ("g.position.set(P.x,H(P.x,P.n),-P.n);g.rotation.y=face+(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:2.5});}\n    else if(mk.type==='steam')","g.position.set(P.x,H(P.x,P.n),-P.n);g.rotation.y=face+(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:mk.clear||2.5});}\n    else if(mk.type==='steam')"),
 ("scatter(grassGeo(),mat2,15000*qmul*(gmul||1)*lenK,()=>{const a=nearTrail(7+HW,HW+0.25),","scatter(grassGeo(),mat2,15000*qmul*(gmul||1)*lenK,()=>{const a=nearTrail(7+HW,HW+0.45),")]:
    assert s.count(o)==1,o; s=s.replace(o,n)
open(p,'w').write(s); print('ok part5')
