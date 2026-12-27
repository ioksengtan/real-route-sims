# 雲步 part12a：之字坡（依官方里程把陡坡改成之字形）、舊存檔位置重新對到步道
# 用法：python3 refactor_part12a.py index.html zigzag.js
import sys
p=sys.argv[1];s=open(p).read();zz=open(sys.argv[2]).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:70];s=s.replace(old,new)
rep("""const TD=D.trails?D.trails[R.trail]:{trail:D.trail,waypoints:D.waypoints};
const TR=TD.trail.map(p=>({x:p[0],n:p[1]}));
const STEP=4;TR.forEach((p,i)=>{p.s=i*STEP;p.h=H(p.x,p.n);});
const TLEN=(TR.length-1)*STEP;
const WPS=TD.waypoints;
""","""const TD=D.trails?D.trails[R.trail]:{trail:D.trail,waypoints:D.waypoints};
const WPS=TD.waypoints;
"""+zz+"""const ZZ=R.zigzag===false?null:makeSwitchbacks(TD.trail,WPS,Object.assign({avoid:(R.marks||[]).filter(m=>m.ll).map(m=>{const o=D.origin;return{x:(m.ll[1]-o[0])*111320*Math.cos(o[1]*Math.PI/180),n:(m.ll[0]-o[1])*110574,r:30};})},R.zigzag||{}));
const TR=(ZZ?ZZ.pts:TD.trail).map(p=>({x:p[0],n:p[1]}));
const STEP=ZZ?2:4;TR.forEach((p,i)=>{p.s=i*STEP;p.h=H(p.x,p.n);p.zz=ZZ?ZZ.amp[i]:0;});
const TLEN=(TR.length-1)*STEP;
""")
rep("TR.forEach((p,i)=>{let a=0,c=0;for(let j=i-3;j<=i+3;j++)","const LVW=Math.round(12/STEP);TR.forEach((p,i)=>{let a=0,c=0;for(let j=i-LVW;j<=i+LVW;j++)")
rep("if(performance.now()-input.lastLook>2500){const a=trailAt(S.s+S.dir*22);","if(performance.now()-input.lastLook>2500){const zl=TR[Math.min(TR.length-1,Math.round(S.s/STEP))].zz>0?8:22;const a=trailAt(S.s+S.dir*zl);")
rep("  if(mode==='cont'&&sv){Object.assign(S,sv);}","  if(mode==='cont'&&sv){Object.assign(S,sv);resnap();}")
rep("function placeAt(s,min){","function resnap(){const nt=nearestTrail(S.x,S.n,6);if(nt.i>=0)S.s=TR[nt.i].s;}\nfunction placeAt(s,min){")
rep("$('contInfo').textContent=`${fmtClock(sv.min)}・距登山口約 ${officialKm(sv.s||0).toFixed(1)}K`;","const nt=nearestTrail(sv.x,sv.n,6);$('contInfo').textContent=`${fmtClock(sv.min)}・距登山口約 ${officialKm(nt.i>=0?TR[nt.i].s:0).toFixed(1)}K`;")
rep("function boot(hd){if(hd&&hd.x){Object.assign(S,hd);","function boot(hd){if(hd&&hd.x){Object.assign(S,hd);resnap();")
open(p,'w').write(s);print('part12a ok')
