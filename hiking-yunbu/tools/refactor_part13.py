# 雲步 part13：登頂紀錄與成就（所有路線共用 localStorage 'yunbu-log-v1'，舊存檔第一次開啟時搬進來）
# 用法：python3 tools/refactor_part13.py index.html（接在 part12c 之後）
import sys
p=sys.argv[1];s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:80];s=s.replace(old,new)

# ---------- CSS ----------
rep("@media(prefers-reduced-motion:reduce)","""#toast{white-space:pre-line}
.grp{margin:14px 0 2px;font-size:13px;font-weight:700;color:var(--moss)}
.lhead{display:flex;justify-content:space-between;align-items:center;gap:8px}
.xbtn{background:#e7e1d3;color:var(--ink);min-height:44px;padding:0 16px;font-weight:600}
#logSum{margin:6px 0 0;font-size:14px}
#logTabs{margin-top:12px}
.rbadge{display:flex;gap:12px;align-items:center;width:100%;margin-top:8px;padding:10px 12px;min-height:60px;background:#e7e1d3;color:var(--ink);text-align:left;border-radius:14px}
.rbadge.cur{outline:3px solid var(--moss)}
.seal{flex:none;width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:16px;background:#d6cfbf;color:#8f8676;border:2px dashed #a99f8b}
.got .seal{background:var(--acc);color:#fff;border:2px solid #fff;box-shadow:0 0 0 2px var(--acc)}
.rt{flex:1}.rt b{font-size:15px}.rt small{display:block;font-weight:400;opacity:.8;font-size:13px}
.recs{margin:2px 4px 6px 58px;font-size:13px}
.recs .rc{padding:7px 0;border-bottom:1px solid rgba(0,0,0,.08)}
.recs .rc small{display:block;opacity:.75}
.recs .big{margin-top:8px;padding:10px 14px}
.ach{display:flex;gap:12px;align-items:center;padding:10px 2px;border-bottom:1px solid rgba(0,0,0,.08)}
.ach .seal{font-size:18px}
.ach:not(.got) .rt{opacity:.8}
.bar{display:block;height:6px;border-radius:3px;background:#d8d0bf;margin:6px 0 2px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--moss)}
@media(prefers-reduced-motion:reduce)""")

# ---------- HTML ----------
rep('<button class="big" id="pickBtn">換一條路線<small id="pickInfo"></small></button>',
    '<button class="big" id="pickBtn">換一條路線<small id="pickInfo"></small></button>\n  <button class="big" id="logBtn">登頂紀錄與成就<small id="logInfo"></small></button>')
rep('<p id="recs" style="margin-top:8px"></p>',
    '<p id="recs" style="margin-top:8px"></p>\n  <button class="big" id="logBtn2">登頂紀錄與成就<small id="logInfo2"></small></button>')
rep('<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>',
'''<div class="panel" id="logp"><div class="card">
  <div class="lhead"><h2>登頂紀錄</h2><button class="xbtn" id="logClose">關閉</button></div>
  <p id="logSum"></p>
  <div class="opts" id="logTabs"></div>
  <div id="logBody"></div>
  <p class="fine">抵達時刻和用時是遊戲裡的時間，日期是你玩的那天。「完整走完」是從登山口出發、中途沒有用「前往地點」。紀錄存在這台裝置的瀏覽器裡。</p>
  <button class="big" id="logBack">返回</button>
</div></div>

<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>''')
rep('沿途收集里程點章。','沿途收集里程點章，登頂紀錄每條路線的時間、天氣和日出，收集登頂章與成就。')

# ---------- JS：紀錄與成就 ----------
rep("function save(){try{localStorage.setItem(CONFIG.saveKey,JSON.stringify(S));}catch(e){}}",
r"""function save(){try{localStorage.setItem(CONFIG.saveKey,JSON.stringify(S));}catch(e){}}

/* ===== 登頂紀錄與成就（所有路線共用，存在 yunbu-log-v1） ===== */
const LOGKEY='yunbu-log-v1',RS=(window.YUNBU_ROUTES&&window.YUNBU_ROUTES.length)?window.YUNBU_ROUTES:[R];
const rKey=r=>r.saveKey||('yunbu-'+r.id+'-v1');
function logLoad(){let L=null;try{L=JSON.parse(localStorage.getItem(LOGKEY)||'null');}catch(e){}
  if(!L||typeof L!=='object'){L={v:1,routes:{},ach:{},climb:0,dist:0};
    // 第一次開新版：把各路線舊存檔的登頂次數、最快紀錄、日出、里程點章搬進來（舊存檔本身不動）
    for(const r of RS){let sv=null;try{sv=JSON.parse(localStorage.getItem(rKey(r))||'null');}catch(e){}if(!sv||typeof sv!=='object')continue;
      const rc=sv.recs||{},e=L.routes[r.id]={n:rc.summit||0,best:rc.fast||null,recs:[]};if(rc.sunrise)e.sun=1;e.st=[Object.keys(sv.stamps||{}).length,null];if(e.n)e.recs.push({old:1,n:e.n});}}
  L.routes=L.routes&&typeof L.routes==='object'?L.routes:{};L.ach=L.ach&&typeof L.ach==='object'?L.ach:{};L.climb=+L.climb||0;L.dist=+L.dist||0;
  for(const id in L.routes){const e=L.routes[id];e.n=+e.n||0;if(!Array.isArray(e.recs))e.recs=[];}
  return L;}
const LOG=logLoad();
function logSave(){try{localStorage.setItem(LOGKEY,JSON.stringify(LOG));}catch(e){}}
function rLog(id){return LOG.routes[id]||(LOG.routes[id]={n:0,best:null,recs:[]});}
function stSync(){rLog(R.id).st=[STAMPS.filter(n=>S.stamps&&S.stamps[n]).length,STAMPS.length];}
// 目前路線的存檔比紀錄多（例如舊版又玩過）就補上
function syncCur(){const e=rLog(R.id),rc=S.recs||{};const extra=(rc.summit||0)-e.n;if(extra>0){e.n+=extra;e.recs.push({old:1,n:extra});}
  if(rc.fast&&(!e.best||rc.fast<e.best))e.best=rc.fast;if(rc.sunrise)e.sun=1;stSync();logSave();}
function logSummit(d,deg){const e=rLog(R.id);const rec={t:Date.now(),clk:Math.round(S.min)%1440,wx:WXS.key||'clear'};
  if((S.snowCover||0)>0.4)rec.snow=1;if(deg<-6)rec.dark=1;
  if(d!=null){rec.dur=Math.round(d);if(e.best&&d<e.best-0.5)rec.pb=1;if(!e.best||d<e.best)e.best=d;}
  e.n=(e.n||0)+1;e.recs.unshift(rec);if(e.recs.length>30)e.recs.length=30;S.curRec=rec.t;logSave();achCheck(true);return rec;}
// 待在終點時：天氣變化、日出、夕陽、天黑都記到這一次的紀錄
function logAtTop(deg,az){const e=LOG.routes[R.id],rec=e&&e.recs[0];if(!rec||rec.old||rec.t!==S.curRec)return;let ch=false;
  const k=WXS.key;if(k&&k!==rec.wx&&!(rec.wx2||[]).includes(k)){(rec.wx2=rec.wx2||[]).push(k);ch=true;}
  if((S.snowCover||0)>0.4&&!rec.snow){rec.snow=1;ch=true;}
  if(deg<-6&&!rec.dark){rec.dark=1;ch=true;}
  if(deg>-0.5&&deg<4){if(az<Math.PI){if(!rec.sunrise){rec.sunrise=1;e.sun=1;ch=true;}}else if(!rec.sunset){rec.sunset=1;ch=true;}}
  if(ch){logSave();achCheck(true);}}
const TWR=RS.filter(r=>/^台灣/.test(r.group||'')),HEH=RS.filter(r=>/^hehuan/.test(r.id));
const done=id=>(LOG.routes[id]&&LOG.routes[id].n||0)>0,cnt=L=>L.filter(r=>done(r.id)).length;
const recsOf=id=>(LOG.routes[id]&&LOG.routes[id].recs||[]).filter(x=>!x.old);
const routeHas=f=>RS.filter(r=>recsOf(r.id).some(x=>f(x,r))).length,anyRec=f=>routeHas(f)?1:0;
const wxs=x=>[x.wx,...(x.wx2||[])],elev=r=>(r.summit&&r.summit.elev)||0;
const stFull=()=>RS.filter(r=>{const st=LOG.routes[r.id]&&LOG.routes[r.id].st;return st&&st[1]&&st[0]>=st[1];}).length;
const GN={'台灣・高山':'台灣高山','台灣・郊山':'城市郊山','台灣・中級山':'中級山行者','國外・經典':'世界經典'};
const GRPS=[...new Set(RS.map(r=>r.group).filter(Boolean))];
const ACH=[
  {k:'first',n:'第一座山',d:'第一次走到任何一條路線的終點',p:()=>[Math.min(1,cnt(RS)),1]},
  ...GRPS.map(g=>{const L=RS.filter(r=>r.group===g);return{k:'grp:'+g,n:GN[g]||g,d:`走到「${g.replace('・',' ')}」${L.length} 條路線的終點`,p:()=>[cnt(L),L.length]};}),
  {k:'hehuan2',n:'合歡雙峰',d:'合歡主峰和合歡東峰都登頂',on:HEH.length===2,p:()=>[cnt(HEH),2]},
  {k:'tw',n:'走遍台灣',d:`台灣 ${TWR.length} 條路線都走到終點`,on:TWR.length>0,p:()=>[cnt(TWR),TWR.length]},
  {k:'all',n:'雲步全制霸',d:`全部 ${RS.length} 條路線都走到終點`,p:()=>[cnt(RS),RS.length]},
  {k:'m3000',n:'三千公尺',d:'走到海拔 3000 m 以上的終點',p:()=>[Math.min(1,cnt(RS.filter(r=>elev(r)>=3000))),1]},
  {k:'m5000',n:'五千公尺',d:'走到海拔 5000 m 以上的終點',on:RS.some(r=>elev(r)>=5000),p:()=>[Math.min(1,cnt(RS.filter(r=>elev(r)>=5000))),1]},
  {k:'walk1',n:'一步一腳印',d:'從登山口完整走到終點，中途沒有用「前往地點」',p:()=>[anyRec(x=>x.dur!=null),1]},
  {k:'walk5',n:'長程健行者',d:'完整走完 5 條不同的路線',p:()=>[Math.min(5,routeHas(x=>x.dur!=null)),5]},
  {k:'pb',n:'超越自己',d:'同一條路線再完整走一次，比上次最快紀錄更快',p:()=>[anyRec(x=>x.pb),1]},
  {k:'rep3',n:'老朋友',d:'同一條路線登頂 3 次',p:()=>[Math.min(3,Math.max(0,...RS.map(r=>LOG.routes[r.id]&&LOG.routes[r.id].n||0))),3]},
  {k:'sun1',n:'山頂日出',d:'在終點看到日出',p:()=>[Math.min(1,RS.filter(r=>LOG.routes[r.id]&&LOG.routes[r.id].sun).length),1]},
  {k:'sunys',n:'玉山日出',d:'在玉山主峰看到日出',on:RS.some(r=>r.id==='yushan'),p:()=>[LOG.routes.yushan&&LOG.routes.yushan.sun?1:0,1]},
  {k:'sun5',n:'追日的人',d:'在 5 條路線的終點看過日出',p:()=>[Math.min(5,RS.filter(r=>LOG.routes[r.id]&&LOG.routes[r.id].sun).length),5]},
  {k:'sunset',n:'山頂夕陽',d:'在終點看到夕陽',p:()=>[anyRec(x=>x.sunset),1]},
  {k:'night',n:'星空下的山頂',d:'天黑後待在終點',p:()=>[anyRec(x=>x.dark),1]},
  {k:'city',n:'台北夜景',d:'天黑後待在象山峰',on:RS.some(r=>r.id==='xiangshan'),p:()=>[recsOf('xiangshan').some(x=>x.dark)?1:0,1]},
  {k:'sea',n:'雲海之上',d:'有雲海的時候待在終點',p:()=>[anyRec(x=>wxs(x).includes('sea')),1]},
  {k:'mist',n:'霧中山頂',d:'起霧的時候待在終點',p:()=>[anyRec(x=>wxs(x).includes('mist')),1]},
  {k:'storm',n:'雷雨中的山頂',d:'下雷陣雨的時候待在終點',p:()=>[anyRec(x=>wxs(x).includes('storm')),1]},
  {k:'snow',n:'雪中登頂',d:'下雪或積雪的時候待在終點',p:()=>[anyRec(x=>wxs(x).includes('snow')||x.snow),1]},
  {k:'allwx',n:'看遍天氣',d:'在晴朗、雲海、起霧、下雨或雷雨、下雪時都待過終點',p:()=>{const set=new Set();for(const r of RS)for(const x of recsOf(r.id)){for(const w of wxs(x))set.add(w==='storm'?'rain':w);if(x.snow)set.add('snow');}return[['clear','sea','mist','rain','snow'].filter(k=>set.has(k)).length,5];}},
  {k:'stamp1',n:'集章達人',d:'集滿一條路線的里程點章',p:()=>[Math.min(1,stFull()),1]},
  {k:'stampAll',n:'里程章收藏家',d:`集滿全部 ${RS.length} 條路線的里程點章`,p:()=>[stFull(),RS.length]},
  {k:'c3952',n:'爬升一座玉山',d:'累積爬升 3952 m',p:()=>[Math.min(3952,Math.floor(LOG.climb)),3952]},
  {k:'c8848',n:'爬升一座聖母峰',d:'累積爬升 8848 m',p:()=>[Math.min(8848,Math.floor(LOG.climb)),8848]},
  {k:'d42',n:'山徑馬拉松',d:'累積走 42.2 km',p:()=>[Math.min(42.2,Math.floor(LOG.dist/100)/10),42.2]},
].filter(a=>a.on!==false);
function achCheck(notify){let ch=false;for(const a of ACH){if(LOG.ach[a.k])continue;const [c,m]=a.p();if(c>=m){LOG.ach[a.k]=Date.now();ch=true;if(notify)toast(`解鎖成就「${a.n}」\n${a.d}`);}}
  if(ch)logSave();return ch;}
achCheck(false);
function fmtNum(v){return v>=1000?Math.floor(v).toLocaleString('en-US'):String(v);}
function fmtDate(t){const d=new Date(t),y=d.getFullYear()!==new Date().getFullYear()?d.getFullYear()+'/':'';return `${y}${d.getMonth()+1}/${d.getDate()}`;}
function logSummary(){return `登頂 ${cnt(RS)} / ${RS.length} 條・成就 ${ACH.filter(a=>LOG.ach[a.k]).length} / ${ACH.length}`;}
let logTab='routes',logOpen=R.id;
function recLine(x){if(x.old)return `<div class="rc">更早的 ${x.n||1} 次登頂<small>舊版存檔，沒有記到時間和天氣</small></div>`;
  const w=wxs(x).map(k=>WXNAME[k]||k).join('→'),tags=[x.sunrise?'看到日出':'',x.sunset?'看到夕陽':'',x.dark?'待到天黑':'',x.snow&&!wxs(x).includes('snow')?'積雪':'',x.pb?'新紀錄':''].filter(Boolean);
  return `<div class="rc">${fmtDate(x.t)}・${fmtClock(x.clk)} 抵達・${w}<small>${x.dur!=null?'完整走完，用時 '+fmtDur(x.dur):'中途有用「前往地點」'}${tags.length?'・'+tags.join('・'):''}</small></div>`;}
function renderLog(){achCheck(true);
  $('logSum').innerHTML=`<b>${logSummary()}</b><br>累積爬升 ${fmtNum(Math.round(LOG.climb))} m・走了 ${(LOG.dist/1000).toFixed(1)} km`;
  opts($('logTabs'),[['routes','登頂章'],['ach','成就']],logTab,k=>{logTab=k;renderLog();});
  let h='';
  if(logTab==='routes'){let grp='';for(const r of RS){if(r.group&&r.group!==grp){grp=r.group;h+=`<div class="grp">${grp}</div>`;}
      const e=LOG.routes[r.id],got=!!(e&&e.n>0),sm=r.summit||{};
      const sub=got?[`登頂 ${e.n} 次`,e.best?`最快 ${fmtDur(e.best)}`:'',e.sun?'看過日出':''].filter(Boolean).join('・'):(e&&e.st&&e.st[0]?`還沒走到終點・收集了 ${e.st[0]} 個里程點章`:'還沒走到終點');
      h+=`<button class="rbadge ${got?'got':''} ${r.id===R.id?'cur':''}" data-id="${r.id}" aria-expanded="${logOpen===r.id}"><span class="seal">${got?'✓':'山'}</span><span class="rt"><b>${r.name}</b>${sm.elev?' '+sm.elev+'\u00a0m':''}<small>${sub}</small></span></button>`;
      if(logOpen===r.id){const L=(e&&e.recs||[]).slice(0,10);h+=`<div class="recs">${L.length?L.map(recLine).join(''):`<div class="rc">還沒有登頂紀錄${r.id===R.id?'':'，換到這條路線就能開始走'}</div>`}${r.id!==R.id?`<button class="big" data-go="${r.id}">換到這條路線<small>${r.blurb||''}</small></button>`:''}</div>`;}}}
  else{for(const a of ACH){const [c,m]=a.p(),got=!!LOG.ach[a.k];
      h+=`<div class="ach ${got?'got':''}"><span class="seal">${got?'★':'☆'}</span><span class="rt"><b>${a.n}</b><small>${a.d}${got?'・'+fmtDate(LOG.ach[a.k])+' 解鎖':''}</small>${!got&&m>1?`<span class="bar"><i style="width:${Math.round(Math.min(1,c/m)*100)}%"></i></span><small>${fmtNum(c)} / ${fmtNum(m)}</small>`:''}</span></div>`;}}
  $('logBody').innerHTML=h;}
function openLog(tab){if(tab)logTab=tab;logOpen=logOpen||R.id;renderLog();$('logp').classList.add('show');}
function closeLog(){$('logp').classList.remove('show');const t=logSummary();$('logInfo').textContent=t;$('logInfo2').textContent=t;}
function goRoute(id,b){let ok=false;try{localStorage.setItem('yunbu-route',id);ok=localStorage.getItem('yunbu-route')===id;}catch(_){}save();logSave();if(b&&b.querySelector('small'))b.querySelector('small').textContent='載入中…';
  if(ok&&!new URLSearchParams(location.search).get('route'))location.reload();else{const u=new URL(location.href);u.searchParams.set('route',id);location.replace(u.toString());}}
$('logBody').onclick=e=>{const g=e.target.closest('[data-go]');if(g){goRoute(g.dataset.go,g);return;}const b=e.target.closest('.rbadge');if(!b)return;logOpen=logOpen===b.dataset.id?null:b.dataset.id;renderLog();};
$('logBtn').onclick=()=>openLog();$('logBtn2').onclick=()=>openLog();$('logClose').onclick=closeLog;$('logBack').onclick=closeLog;""")

# 里程點章：同步到紀錄
rep("S.stamps[w.name]=fmtClock(S.min);toast(`收集到「${w.name}」的章`);save();",
    "S.stamps[w.name]=fmtClock(S.min);toast(`收集到「${w.name}」的章`);save();stSync();logSave();achCheck(true);")
# 登頂：每次記一筆
rep("""  if(near&&!wasNearSummit){S.recs.summit=(S.recs.summit||0)+1;let msg=`${R.summit.verb||'登上'}${/^[A-Za-z]/.test(R.summit.name)?' ':''}${R.summit.name} ${R.summit.elev} m！`;
    if(S.runStart!=null){let d=S.min-S.runStart;if(d<0)d+=1440;if(!S.recs.fast||d<S.recs.fast)S.recs.fast=d;msg+=` 用時 ${fmtDur(d)}`;S.runStart=null;}toast(msg);save();}""",
"""  if(near&&!wasNearSummit){S.recs.summit=(S.recs.summit||0)+1;let msg=`${R.summit.verb||'登上'}${/^[A-Za-z]/.test(R.summit.name)?' ':''}${R.summit.name} ${R.summit.elev} m！`,d=null;
    if(S.runStart!=null){d=S.min-S.runStart;if(d<0)d+=1440;if(!S.recs.fast||d<S.recs.fast)S.recs.fast=d;msg+=`\\n用時 ${fmtDur(d)}`;S.runStart=null;}
    const e0=rLog(R.id);if(d!=null&&e0.best&&d<e0.best-0.5)msg+='，新紀錄！';if(!e0.n)msg+=`\\n拿到「${R.name}」登頂章`;
    toast(msg);logSummit(d,deg);save();}""")
rep("if(near&&deg>-0.5&&deg<4&&!S.recs.sunrise&&sp.az<Math.PI){S.recs.sunrise=fmtClock(S.min);toast(`在${R.summit.short}看到日出了`);save();}",
    "if(near&&deg>-0.5&&deg<4&&!S.recs.sunrise&&sp.az<Math.PI){S.recs.sunrise=fmtClock(S.min);toast(`在${R.summit.short}看到日出了`);save();}\n  if(near)logAtTop(deg,sp.az);")
rep("let last=performance.now(),saveT=0,hudT=0,wasNearSummit=false;",
    "let last=performance.now(),saveT=0,hudT=0,wasNearSummit=false;const TRK={h:null};\nfunction syncTop(){const top=WPS[WPS.length-1];wasNearSummit=(top.x-S.x)**2+(top.n-S.n)**2<60*60;}")
# 累積爬升與距離（傳送不算）
rep("function step(dt){\n  // 時間","function step(dt){const px0=S.x,pn0=S.n;\n  // 時間")
rep("camera.position.set(S.x,h+CONFIG.eye+bob,-S.n);",
    "camera.position.set(S.x,h+CONFIG.eye+bob,-S.n);\n  {const dd=Math.hypot(S.x-px0,S.n-pn0);if(dd>0.001&&dd<spd*dt*1.6+0.3){LOG.dist+=dd;const dh=TRK.h==null?0:h-TRK.h;if(dh>0&&dh<2)LOG.climb+=dh;}TRK.h=h;}")
rep("if(!paused&&(saveT+=dt)>5){saveT=0;save();}}","if(!paused&&(saveT+=dt)>5){saveT=0;save();logSave();achCheck(true);}}")
rep("document.addEventListener('visibilitychange',()=>{if(document.hidden)save();});","document.addEventListener('visibilitychange',()=>{if(document.hidden){save();logSave();}});")
# 提示排隊，避免成就提示蓋掉登頂提示
rep("let toastT=0;function toast(t){const el=$('toast');el.textContent=t;el.style.opacity=1;clearTimeout(toastT);toastT=setTimeout(()=>el.style.opacity=0,2600);}",
"""let toastT=0,toastQ=[],toastOn=false;
function toast(t,now){if(now){toastQ.length=0;}else if(toastOn){if(toastQ.length<5)toastQ.push(t);return;}showToast(t);}
function showToast(t){const el=$('toast');el.textContent=t;el.style.opacity=1;toastOn=true;clearTimeout(toastT);
  toastT=setTimeout(()=>{el.style.opacity=0;toastT=setTimeout(()=>{toastOn=false;if(toastQ.length)showToast(toastQ.shift());},450);},2600+Math.min(1400,t.length*25));}""")
# 開始／繼續／傳送
rep("toast(st?st.toast:'繼續上次的位置');}","syncCur();syncTop();achCheck(false);toast(st?st.toast:'繼續上次的位置',true);}")
rep("placeAt(w.s,null);S.runStart=null;closeMenu();toast(`來到 ${w.name}`);","placeAt(w.s,null);S.runStart=null;syncTop();closeMenu();toast(`來到 ${w.name}`,true);")
rep("function boot(hd){if(hd&&hd.x){Object.assign(S,hd);if(!hd.wxv){S.weather='auto';S.wxv=2;}resnap();",
    "function boot(hd){if(hd&&hd.x){Object.assign(S,hd);if(!hd.wxv){S.weather='auto';S.wxv=2;}resnap();syncCur();syncTop();")
# 標題與選單顯示摘要
rep("function showTitle(){paused=true;$('title').classList.add('show');const sv=load();",
    "function showTitle(){paused=true;$('title').classList.add('show');$('logInfo').textContent=logSummary();const sv=load();")
rep("$('recs').textContent=r.join('・')||'還沒有登頂紀錄。';drawMap();}",
    "$('recs').textContent=r.join('・')||'還沒有登頂紀錄。';$('logInfo2').textContent=logSummary();drawMap();}")
rep("officialKm,sunPos,scene,","officialKm,sunPos,scene,LOG,ACH,achCheck,renderLog,openLog,logSave,")
open(p,'w').write(s);print('part13 ok')
# 修舊問題：開頁面時預先跑的一步會在登山口收章並存檔，把舊存檔蓋掉。暫停時不收章、不記登頂。
rep("  for(const w of WPS){if(!STAMPS.includes(w.name)||S.stamps[w.name])continue;","  if(!paused){\n  for(const w of WPS){if(!STAMPS.includes(w.name)||S.stamps[w.name])continue;")
rep("  if(near)logAtTop(deg,sp.az);\n  wasNearSummit=near;","  if(near)logAtTop(deg,sp.az);\n  wasNearSummit=near;}")
open(p,'w').write(s);print('part13 guard ok')
s=open(p).read()
rep("function fmtDur(m){return `${Math.floor(m/60)} 小時 ${Math.round(m%60)} 分`;}","function fmtDur(m){m=Math.round(m);return m<60?`${m} 分`:`${Math.floor(m/60)} 小時 ${m%60} 分`;}")
open(p,'w').write(s);print('part13 fmtDur ok')
