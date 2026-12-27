import re,sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit(f'COUNT {n} != {count} for: {old[:80]}')
    s=s.replace(old,new)
# ---------- HTML ----------
rep('<title>雲步・玉山主峰線</title>','<title>雲步</title>')
rep('''  <div class="sub">玉山主峰線・塔塔加登山口 → 主峰 3952 m</div>
  <button class="big" id="contBtn" style="display:none">繼續上次的位置<small id="contInfo"></small></button>
  <button class="big pri" id="startDay">從塔塔加登山口出發<small>早上 08:00，一路走到排雲山莊與主峰</small></button>
  <button class="big" id="startDawn">排雲山莊凌晨攻頂<small>03:30 出發，趕在日出前登頂看雲海</small></button>
  <div id="load">地形載入中…</div>''','''  <div class="sub" id="sub"></div>
  <button class="big" id="contBtn" style="display:none">繼續上次的位置<small id="contInfo"></small></button>
  <div id="starts"></div>
  <button class="big" id="pickBtn">換一條路線<small id="pickInfo"></small></button>
  <div id="load">地形載入中…</div>''')
rep('''<div class="panel" id="menu">''','''<div class="panel" id="routes"><div class="card">
  <h2>選路線</h2>
  <p style="opacity:.75;font-size:13px">每條都是真實地形。換路線會重新載入。</p>
  <div id="routeList"></div>
  <button class="big" id="routesBack">返回</button>
</div></div>

<div class="panel" id="menu">''')
rep('''  <button class="big" id="toTitle">回到標題畫面</button>
  <p class="fine">原創作品。地形來自 AWS Open Data Terrain Tiles（SRTM 等公開高程資料），里程點位置取自玉山國家公園步道通訊點彙整表。步道在里程點之間依地形推算，實際路線請以國家公園資訊為準。</p>''','''  <button class="big" id="toTitle">回到標題畫面（換路線）</button>
  <p class="fine" id="fineSrc"></p>''')
rep('#routeList .big','#routeList .big')if False else None
rep('#load{font-size:13px;opacity:.85;margin-top:8px}','#load{font-size:13px;opacity:.85;margin-top:8px}\n#routeList .grp{margin:14px 0 2px;font-size:13px;font-weight:700;color:var(--moss)}\n#routeList .big.cur{outline:3px solid var(--moss)}')
# ---------- bootstrap ----------
rep('''<script src="data.js"></script>
<script>
{''','''<script src="routes.js"></script>
<script>
/* ===== 路線選擇與載入 ===== */
(function(){
  const RS=window.YUNBU_ROUTES;let id=null;
  try{id=new URLSearchParams(location.search).get('route')||localStorage.getItem('yunbu-route');}catch(e){}
  const R=RS.find(r=>r.id===id)||RS[0];
  const el=document.createElement('script');el.src=R.file;
  el.onload=()=>{const D=R.global?window[R.global]:(window.YUNBU_DATA||{})[R.data];YUNBU_MAIN(R,D);};
  el.onerror=()=>{document.getElementById('load').textContent='載入失敗，請重新整理頁面。';};
  document.head.appendChild(el);
})();
function YUNBU_MAIN(R,D){
{''')
rep('''window.__yunbu={S,H,TR,WPS,step,officialKm,sunPos,scene,render:()=>renderer.render(scene,camera)}; // 除錯用
}
</script>''','''window.__yunbu={R,S,H,TR,WPS,step,officialKm,sunPos,scene,render:()=>renderer.render(scene,camera),placeAt}; // 除錯用
}
}
</script>''')
# ---------- config ----------
rep("  cloudHeight:2500,     // 雲海高度（公尺）","  cloudHeight:R.cloud||2500, // 雲海高度（公尺，各路線不同）")
rep("  saveKey:'yunbu-yushan-v1'","  saveKey:R.saveKey||('yunbu-'+R.id+'-v1')")
rep('''const D=window.YUSHAN_DATA;
if(!D||!window.THREE)''','''if(!D||!window.THREE)''')
rep("function decode(g){const bin=atob(g.b64),a=new Float32Array(g.w*g.h);for(let i=0;i<a.length;i++)a[i]=(bin.charCodeAt(2*i)|bin.charCodeAt(2*i+1)<<8)/10;g.a=a;return g;}",
    "function decode(g){const bin=atob(g.b64),a=new Float32Array(g.w*g.h),off=g.off||0;for(let i=0;i<a.length;i++)a[i]=(bin.charCodeAt(2*i)|bin.charCodeAt(2*i+1)<<8)/10-off;g.a=a;return g;}")
rep('''const TR=D.trail.map(p=>({x:p[0],n:p[1]}));''','''const TD=D.trails?D.trails[R.trail]:{trail:D.trail,waypoints:D.waypoints};
const TR=TD.trail.map(p=>({x:p[0],n:p[1]}));''')
rep("const WPS=D.waypoints;","const WPS=TD.waypoints;\nconst TOTALK=R.totalKm||WPS[WPS.length-1].km;\nlet TLO=1e9,THI=-1e9;TR.forEach(p=>{TLO=Math.min(TLO,p.h);THI=Math.max(THI,p.h);});\nconst PLO=Math.floor((TLO-80)/50)*50,PHI=Math.ceil((THI+60)/50)*50;\nconst ECO=R.eco||{};")
# ---------- terrain color ----------
rep('''function terrainColor(h,slope,x,n){''','''function terrainColor(h,slope,x,n){if(R.biome!=='yushan')return ecoColor(h,slope,x,n);''')
rep('''function buildGrid(g,skip){''','''// 其他路線：依海拔帶的地表顏色（ECO.ground：[[海拔, 顏色],...]），樹林帶再疊深綠
function ecoColor(h,slope,x,n){
  const nz=snoise(x*0.012,n*0.012),nz2=snoise(x*0.05+9,n*0.05),G=ECO.ground;
  let i=0;while(i<G.length-2&&h>G[i+1][0])i++;const a=G[i],b=G[i+1],u=Math.max(0,Math.min(1,(h-a[0])/(b[0]-a[0])));
  tmp.setHex(a[1]).lerp(cB.setHex(b[1]),u);
  if(ECO.tree&&h>ECO.tree[0]&&h<ECO.tree[1]){const dens=treeDens(x,n,h);if(dens>0)tmp.lerp(cA.setHex(ECO.treeColor||0x37553a),Math.min(1,dens*1.2)*(slope<1.1?1:0.5));}
  if(ECO.patch)tmp.lerp(cA.setHex(ECO.patch[0]),Math.max(0,(nz2-ECO.patch[1])*2.5)*0.6);
  if(slope>(ECO.rockSlope||0.9))tmp.lerp(cA.setHex(ECO.rockColor||0x5f5a53),Math.min(1,(slope-(ECO.rockSlope||0.9))*1.2));
  const k=0.9+nz2*0.2;tmp.r*=k;tmp.g*=k;tmp.b*=k;return tmp;}
// 樹林密度 0..1：雜訊決定成片的樹林與草坡（ECO.treeGap 越大草坡越多）
function treeDens(x,n,h){if(!ECO.tree)return 0;const [t0,t1]=ECO.tree;if(h<t0||h>t1)return 0;
  const edge=Math.min(1,(h-t0)/60,(t1-h)/(ECO.treeFade||120));const nz=snoise(x*0.008+3,n*0.008)*0.65+snoise(x*0.03,n*0.03+7)*0.35;
  const gap=typeof ECO.treeGap==='function'?ECO.treeGap(h):(ECO.treeGap||0.3);return Math.max(0,Math.min(1,(nz-gap)*3))*edge;}
function buildGrid(g,skip){''')
open(p,'w').write(s); print('ok part1')
