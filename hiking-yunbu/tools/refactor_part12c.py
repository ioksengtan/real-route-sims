# 雲步 part12c：試玩修正（登頂只算一次、出發時不跳天氣提示、自動走轉彎變順、天氣標籤變短）
import sys
p=sys.argv[1];s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:70];s=s.replace(old,new)
rep("S.yaw+=d*Math.min(1,dt*1.6)","S.yaw+=Math.max(-dt*2.2,Math.min(dt*2.2,d*Math.min(1,dt*1.6)))")
rep("const top=WPS[WPS.length-1],near=(top.x-S.x)**2+(top.n-S.n)**2<25*25;","const top=WPS[WPS.length-1],d2top=(top.x-S.x)**2+(top.n-S.n)**2,near=wasNearSummit?d2top<60*60:d2top<25*25;")
rep("applyQuality();setAuto(S.auto);$('title').classList.remove('show');paused=false;last=performance.now();save();","WXS.key='';applyQuality();setAuto(S.auto);$('title').classList.remove('show');paused=false;last=performance.now();save();")
rep("$('wxl').textContent=WXNAME[k]+(S.weather==='auto'?'':'（固定）');","$('wxl').textContent=WXNAME[k];")
open(p,'w').write(s);print('part12c ok')
s=open(p).read()
assert s.count("CL,CLKEY,dayPlan,autoKey,step,")==1
s=s.replace("CL,CLKEY,dayPlan,autoKey,step,","CL,CLKEY,dayPlan,autoKey,whereText,step,")
open(p,'w').write(s)
s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:70];s=s.replace(old,new)
# 步道下坡側的填土：落差大時拉寬，坡度接近地形，不再像一道牆
rep("""    for(const k of[-1,1]){const ox=p.x+px*(w+TSK)*k,on=p.n+pn*(w+TSK)*k,oh=H(ox,on)+0.03;
      const sl=Math.abs(oh-p.lv)/TSK;""","""    for(const k of[-1,1]){let sk=TSK,ox=p.x+px*(w+sk)*k,on=p.n+pn*(w+sk)*k,oh=H(ox,on)+0.03;
      for(let it=0;it<2&&p.lv-oh>0.5;it++){sk=Math.min(3.5,Math.max(sk,TSK*(p.lv-oh)/0.5));ox=p.x+px*(w+sk)*k;on=p.n+pn*(w+sk)*k;oh=H(ox,on)+0.03;}
      const sl=Math.abs(oh-p.lv)/sk;""")
rep("p.lv+(oh-p.lv)*(0.22/TSK)","p.lv+(oh-p.lv)*(0.22/sk)")
# 碎石坡大圓柏：依實際大小與高出步道的高度留距離，免得蓋到步道上
rep("const s=(near?0.9:1.3)+rnd()*1.5*(h>3800?0.6:1);if(nearestTrail(x,n,1).d<TW+0.5+s*1.45)return false;",
    "const s=(near?0.9:1.3)+rnd()*1.5*(h>3800?0.6:1);{const nt=nearestTrail(x,n,1);if(nt.d<TW+0.6+s*2.1+(nt.i>=0?Math.max(0,h-TR[nt.i].lv)*0.9:0))return false;}")
# 文字：數字和單位不斷行；英文地名前後留空白
rep("const dist=left>=1000?(left/1000).toFixed(1)+' K':Math.round(left/10)*10+' m';","const dist=left>=1000?(left/1000).toFixed(1)+'\\u00a0K':Math.round(left/10)*10+'\\u00a0m';const sp=/^[A-Za-z]/.test(R.summit.short)?' ':'';")
rep("const climb=up>=dn?`到${R.summit.short}還要爬 ${Math.round(up/10)*10} m`:`到${R.summit.short}還要下降 ${Math.round(dn/10)*10} m`;",
    "const climb=up>=dn?`到${sp}${R.summit.short}${sp}還要爬 ${Math.round(up/10)*10}\\u00a0m`:`到${sp}${R.summit.short}${sp}還要下降 ${Math.round(dn/10)*10}\\u00a0m`;")
rep("msg=`${R.summit.verb||'登上'}${R.summit.name} ${R.summit.elev} m！`","msg=`${R.summit.verb||'登上'}${/^[A-Za-z]/.test(R.summit.name)?' ':''}${R.summit.name} ${R.summit.elev} m！`")
open(p,'w').write(s);print('part12c b ok')
