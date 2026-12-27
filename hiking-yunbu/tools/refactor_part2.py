import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit(f'COUNT {n} != {count} for: {old[:90]}')
    s=s.replace(old,new)
# ---- forest dispatch ----
rep('function buildForest(count){\n  forest.clear();seed=11;','function buildForest(count){if(R.biome==="yushan")return buildForestYushan(count);return buildForestEco(count);}\nfunction buildForestYushan(count){\n  forest.clear();seed=11;')
rep('/* ===== 地標：里程牌、登山口、白木林觀景台、排雲山莊、主峰石台 ===== */','''// 闊葉樹：圓團樹冠（低海拔路線）
function broadGeo(){const t=new THREE.CylinderGeometry(0.18,0.32,3.2,5);t.translate(0,1.6,0);const a=blob(2.6,0.8,1,0.35);a.translate(0,4.4,0);const b=blob(1.8,0.8,0,0.3);b.translate(1.2,5,0.6);const c=blob(1.7,0.8,0,0.3);c.translate(-1.1,4.9,-0.7);
  return mergeGeos([[t,C(0x5a4636)],[a,C(0xffffff)],[b,C(0xeeeeee)],[c,C(0xe4e4e4)]]);}
// 其他路線的植被：依 ECO 的海拔帶散布
function buildForestEco(count){
  forest.clear();seed=11;
  const mat=new THREE.MeshLambertMaterial({vertexColors:true}),mat2=new THREE.MeshLambertMaterial({vertexColors:true});
  const m=new THREE.Matrix4(),q=new THREE.Quaternion(),sc=new THREE.Vector3(),ps=new THREE.Vector3(),eu=new THREE.Euler(),c=new THREE.Color(),cc=new THREE.Color();
  const qmul=count/CONFIG.treeCount.mid,lenK=Math.max(0.35,Math.min(1.6,TLEN/4000));
  function scatter(geo,mt,max,place){max=Math.max(1,Math.round(max));const im=new THREE.InstancedMesh(geo,mt,max);let k=0,t=0;while(k<max&&t<max*30){t++;if(place(k)){m.compose(ps,q,sc);im.setMatrixAt(k,m);im.setColorAt(k,c);k++;}}im.count=k;forest.add(im);return im;}
  function nearTrail(maxD,minD=1.2){const p=TR[Math.floor(rnd()*TR.length)],d=trailDir(p.s),side=rnd()<0.5?-1:1,r=minD+rnd()*rnd()*(maxD-minD);return{x:p.x-d.n*r*side+(rnd()-0.5)*3,n:p.n+d.x*r*side+(rnd()-0.5)*3,p};}
  const E=ECO;
  if(E.tree){const broad=E.treeShape==='broad',ts=E.treeScale||1;
    scatter(broad?broadGeo():firGeo(),mat,count*(E.treeMul||1),()=>{let x,n;if(rnd()<0.55){const a=nearTrail(160,E.trailClear||5);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)],r=10+rnd()*700,a=rnd()*6.283;x=p.x+Math.cos(a)*r;n=p.n+Math.sin(a)*r;}
      const h=H(x,n),dn=treeDens(x,n,h);if(dn<=0||rnd()>dn*1.3)return false;if(nearestTrail(x,n,1).d<(E.trailClear||4.5)||cleared(x,n)||slopeAt(x,n)>1.3)return false;
      const s=ts*(0.65+rnd()*0.6)*(h>E.tree[1]-150?0.75:1);sc.set(s*(0.9+rnd()*0.3),s*(0.85+rnd()*0.4),s*(0.9+rnd()*0.3));ps.set(x,h-0.3,-n);q.setFromEuler(eu.set(0,rnd()*6.28,0));
      c.setHex(E.treeTint||(broad?0x3f6a34:0x34573a));const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}
  if(E.grass){const [gmax,gmul,gcol]=E.grass;cc.setHex(gcol||0x9fae5c);
    scatter(grassGeo(),mat2,15000*qmul*(gmul||1)*lenK,()=>{const a=nearTrail(7,0.5),h=H(a.x,a.n);if(h>gmax||cleared(a.x,a.n))return false;
      const s=(0.6+rnd()*1.1)*(E.grassH||1);sc.set(s*(0.8+rnd()*0.5),s,s*(0.8+rnd()*0.5));ps.set(a.x,h,-a.n);q.setFromEuler(eu.set(0,rnd()*6.28,0));
      const y=rnd();c.copy(cc);c.r*=0.85+y*0.3;c.g*=0.9+y*0.2;c.b*=0.9+y*0.2;return true;});
    // 遠一點的草叢，讓草坡不只沿著步道
    scatter(grassGeo(),mat2,6000*qmul*(gmul||1)*lenK,()=>{const a=nearTrail(40,6),h=H(a.x,a.n);if(h>gmax||cleared(a.x,a.n)||treeDens(a.x,a.n,h)>0.4)return false;
      const s=(0.9+rnd()*1.2)*(E.grassH||1);sc.set(s*1.2,s,s*1.2);ps.set(a.x,h,-a.n);q.setFromEuler(eu.set(0,rnd()*6.28,0));const y=rnd();c.copy(cc);c.r*=0.8+y*0.3;c.g*=0.85+y*0.2;return true;});}
  if(E.fern)scatter(fernGeo(),mat2,2600*qmul*lenK,()=>{const a=nearTrail(5,0.5),h=H(a.x,a.n);if(h>E.fern||cleared(a.x,a.n))return false;const s=0.7+rnd()*0.7;sc.set(s,s,s);ps.set(a.x,h,-a.n);q.setFromEuler(eu.set(0,rnd()*6.28,0));c.setRGB(0.3+rnd()*0.08,0.5+rnd()*0.1,0.25);return true;});
  if(E.shrub){const [s0,s1,smul,scol,flower]=E.shrub;
    scatter(juniperGeo(),mat,3000*qmul*(smul||1)*lenK,()=>{let x,n;if(rnd()<0.6){const a=nearTrail(50,1.6);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)];x=p.x+(rnd()-0.5)*400;n=p.n+(rnd()-0.5)*400;}
      const h=H(x,n);if(h<s0||h>s1||nearestTrail(x,n,1).d<1.4||cleared(x,n)||slopeAt(x,n)>1.6)return false;if(snoise(x*0.02,n*0.02+5)<0.3)return false;
      const s=0.6+rnd()*1.3;sc.set(s*(0.9+rnd()*0.4),s*(0.7+rnd()*0.5),s*(0.9+rnd()*0.4));ps.set(x,h-0.15,-n);q.setFromEuler(eu.set(0,rnd()*6.28,0));
      c.setHex(flower&&rnd()<flower[1]?flower[0]:(scol||0x435f26));const v=0.85+rnd()*0.3;c.r*=v;c.g*=v;c.b*=v;return true;});}
  if(E.rocks){const [r0,rmul,rcol]=E.rocks;cc.setHex(rcol||0x575049);
    scatter(slateGeo(),mat,2400*qmul*(rmul||1)*lenK,()=>{let x,n;if(rnd()<0.45){const a=nearTrail(5,0.3);x=a.x;n=a.n;}else{const p=TR[Math.floor(rnd()*TR.length)];x=p.x+(rnd()-0.5)*220;n=p.n+(rnd()-0.5)*220;}
      const h=H(x,n);if(h<r0||cleared(x,n))return false;const big=nearestTrail(x,n,1).d<1.0?0.35:1;const s=(0.25+rnd()*rnd()*1.8)*big;sc.set(s,s,s);ps.set(x,h-0.06*s,-n);
      q.setFromEuler(eu.set((rnd()-0.5)*0.6,rnd()*6.28,(rnd()-0.5)*0.6));const v=0.85+rnd()*0.3;c.copy(cc);c.r*=v;c.g*=v;c.b*=v;return true;});}
}

/* ===== 地標：里程牌、登山口、白木林觀景台、排雲山莊、主峰石台 ===== */''')
# ---- signs ----
rep("  const left=10.9-wp.km;\n  const lines=[wp.name,`距登山口 ${wp.km.toFixed(1)}K`,`距主峰 ${Math.max(0,left).toFixed(1)}K`];",
    "  const left=TOTALK-wp.km;\n  const lines=[wp.name,`距登山口 ${wp.km.toFixed(1)}K`,`距${R.summit.short} ${Math.max(0,left).toFixed(1)}K`];")
rep("WPS.forEach(w=>{if(!/叉路口|主峰$|登山口$/.test(w.name))addSign(w);});","WPS.forEach((w,i)=>{if(i>0&&i<WPS.length-1&&!/叉路口|登山口$/.test(w.name))addSign(w);});")
# wrap yushan landmarks
rep("{// 登山口：石柱與斜放的木牌\n","if(R.biome==='yushan'){\n{// 登山口：石柱與斜放的木牌\n")
rep("  g.position.set(x,h,-n);g.rotation.y=0.3;scene.add(g);}\n","  g.position.set(x,h,-n);g.rotation.y=0.3;scene.add(g);}\n} else buildLandmarks();\n")
rep('/* ===== 天空、星星、雲海 ===== */','''/* ===== 其他路線的地標（R.marks） ===== */
function llXN(lat,lon){const o=D.origin,kx=111320*Math.cos(o[1]*Math.PI/180);return{x:(lon-o[0])*kx,n:(lat-o[1])*110574};}
function markPos(mk){if(mk.at!=null){const w=typeof mk.at==='number'?WPS[mk.at<0?WPS.length+mk.at:mk.at]:WPS.find(w=>w.name===mk.at);const si=sideInfo(w,mk.off||1.5);return{x:si.x,n:si.n,d:si.d,si};}
  const p=llXN(mk.ll[0],mk.ll[1]);return{x:p.x,n:p.n,d:{x:1,n:0}};}
function groundMin(x,n,r){let h=1e9;for(const a of[-r,0,r])for(const b of[-r,0,r])h=Math.min(h,H(x+a,n+b));return h;}
function buildLandmarks(){
  for(const mk of (R.marks||[])){const P=markPos(mk),g=new THREE.Group();const face=Math.atan2(-P.d.x,P.d.n);
    if(mk.type==='pillar'){// 登山口石柱（可指定顏色）
      const st=new THREE.MeshLambertMaterial({color:mk.color||0x8d8a83});const col=new THREE.Mesh(new THREE.BoxGeometry(0.4,mk.h||1.8,0.4),st);col.position.y=(mk.h||1.8)/2;g.add(col);
      const pl=new THREE.Mesh(new THREE.PlaneGeometry(0.32,(mk.h||1.8)*0.8),new THREE.MeshLambertMaterial({map:signTex(mk.text,mk.bg||'#cfd8c8',mk.fg||'#1f3a2a',96,300)}));pl.position.set(0,(mk.h||1.8)*0.52,0.205);g.add(pl);
      g.position.set(P.x,H(P.x,P.n),-P.n);g.rotation.y=face+(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:1.5});}
    else if(mk.type==='board'){// 山頂木框標示牌（矮、寬）
      const fr=new THREE.Mesh(new THREE.BoxGeometry(1.7,0.95,0.12),wood);fr.position.y=0.85;fr.rotation.x=-0.25;g.add(fr);
      const f=new THREE.Mesh(new THREE.PlaneGeometry(1.5,0.8),new THREE.MeshLambertMaterial({map:signTex(mk.text,mk.bg||'#f4f1e8',mk.fg||'#2a2a2a',256,136)}));f.position.set(0,0.86+0.015,0.07);f.rotation.x=-0.25;g.add(f);
      for(const lx of[-0.7,0.7]){const l=new THREE.Mesh(new THREE.BoxGeometry(0.12,0.9,0.12),wood);l.position.set(lx,0.4,-0.05);g.add(l);}
      g.position.set(P.x,H(P.x,P.n),-P.n);g.rotation.y=face+(mk.rot||Math.PI/2);CLEAR.push({x:P.x,n:P.n,r:3});}
    else if(mk.type==='building'){// 簡單的房子：w×d×h、牆色、屋頂色
      const [bw,bd,bh]=mk.size||[16,10,9];const y=groundMin(P.x,P.n,Math.max(bw,bd)/2)-0.4;
      const body=new THREE.Mesh(new THREE.BoxGeometry(bw,bh+6,bd),new THREE.MeshLambertMaterial({color:mk.wall||0xd8d4c8}));body.position.y=(bh-6)/2;g.add(body);
      const roof=new THREE.Mesh(new THREE.BoxGeometry(bw+0.8,0.6,bd+0.8),new THREE.MeshLambertMaterial({color:mk.roof||0x4a4e52}));roof.position.y=bh;g.add(roof);
      const win=new THREE.MeshBasicMaterial({color:0x8a7a62});const rows=Math.max(1,Math.floor(bh/3.2));
      for(let r=0;r<rows;r++)for(let i=-bw/2+2;i<bw/2-1;i+=3){for(const z of[1,-1]){const wv=new THREE.Mesh(new THREE.PlaneGeometry(1.2,1.1),win);wv.position.set(i,1.8+r*3.2,(bd/2+0.02)*z);if(z<0)wv.rotation.y=Math.PI;g.add(wv);}}
      if(mk.text){const sg=new THREE.Mesh(new THREE.PlaneGeometry(Math.min(bw*0.5,6),1.2),new THREE.MeshLambertMaterial({map:signTex(mk.text,'#3b3e42','#f6e6c8',320,80)}));sg.position.set(0,bh-1.2,bd/2+0.05);g.add(sg);}
      g.position.set(P.x,y,-P.n);g.rotation.y=(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:Math.max(bw,bd)*0.8});window._marksWin=(window._marksWin||[]).concat([win]);}
    else if(mk.type==='ruin'){// 廢棄水泥建物（例如舊纜車站）
      const cm=new THREE.MeshLambertMaterial({color:mk.color||0x9a968e});const [bw,bd,bh]=mk.size||[6,5,4];const y=groundMin(P.x,P.n,3)-0.3;
      const back=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,0.4),cm);back.position.set(0,bh/2,-bd/2);g.add(back);
      for(const sx of[-1,1]){const wl=new THREE.Mesh(new THREE.BoxGeometry(0.4,bh,bd),cm);wl.position.set(sx*bw/2,bh/2,0);g.add(wl);}
      const rf=new THREE.Mesh(new THREE.BoxGeometry(bw+0.4,0.35,bd+0.4),cm);rf.position.y=bh;g.add(rf);
      const beam=new THREE.Mesh(new THREE.BoxGeometry(0.3,0.3,bd*1.6),new THREE.MeshLambertMaterial({color:0x6e5a48}));beam.position.set(0,bh-0.8,bd*0.3);g.add(beam);
      g.position.set(P.x,y,-P.n);g.rotation.y=(mk.rot||0);CLEAR.push({x:P.x,n:P.n,r:Math.max(bw,bd)});}
    else if(mk.type==='steps'){// 木棧階梯：沿步道一段（s0..s1 公尺）鋪木板＋繩索欄杆
      const s0=mk.s0||0,s1=Math.min(TLEN,mk.s1||TLEN);const pl=new THREE.BoxGeometry(1.0,0.08,0.28);const n1=Math.floor((s1-s0)/0.9);
      const im=new THREE.InstancedMesh(pl,wood2,n1),mm=new THREE.Matrix4(),qq=new THREE.Quaternion(),e2=new THREE.Euler();
      for(let i=0;i<n1;i++){const s=s0+i*0.9,p=trailAt(s),d=trailDir(s);qq.setFromEuler(e2.set(0,Math.atan2(-d.x,d.n),0));mm.compose(new THREE.Vector3(p.x,H(p.x,p.n)+0.12,-p.n),qq,new THREE.Vector3(1,1,1));im.setMatrixAt(i,mm);}
      scene.add(im);
      const posts=new THREE.InstancedMesh(new THREE.CylinderGeometry(0.04,0.05,1,5),wood,Math.ceil((s1-s0)/4)*2);let k=0;
      for(let s=s0;s<s1;s+=4){const p=trailAt(s),d=trailDir(s);for(const sg of[-1,1]){const x=p.x-d.n*0.75*sg,n=p.n+d.x*0.75*sg;mm.makeTranslation(x,H(x,n)+0.5,-n);posts.setMatrixAt(k++,mm);}}
      posts.count=k;scene.add(posts);continue;}
    scene.add(g);}
}

/* ===== 天空、星星、雲海 ===== */''')
# ---- sun ----
rep("const LAT=23.47*Math.PI/180,LON=120.95;","const LAT=(R.lat||23.47)*Math.PI/180,LON=R.lon||120.95,TZ=(R.tz==null?8:R.tz);")
rep("const tst=min+eq+4*LON-480,","const tst=min+eq+4*LON-TZ*60,")
# ---- stamps / start ----
rep("const STAMPS=['塔塔加登山口','前峰登山口','白木林','排雲山莊','風口','玉山主峰'];","const STAMPS=R.stamps||WPS.map(w=>w.name);")
rep("  const lo=2550,hi=4000;pctx.clearRect","  const lo=PLO,hi=PHI;pctx.clearRect")
rep("y=h-(H(S.x,S.n)-2550)/1450*h;","y=h-(H(S.x,S.n)-PLO)/(PHI-PLO)*h;")
rep("if(S.recs.sunrise)r.push('看過主峰日出');if(S.recs.fast)r.push(`最快登山口到主峰：","if(S.recs.sunrise)r.push(`看過${R.summit.short}日出`);if(S.recs.fast)r.push(`最快登山口到${R.summit.short}：")
rep("const MB={x0:WPS[0].x-400,x1:WPS[WPS.length-1].x+500,n0:0,n1:0};{const ns=TR.map(p=>p.n);const c=(Math.min(...ns)+Math.max(...ns))/2,span=(MB.x1-MB.x0)*380/600;MB.n0=c-span/2;MB.n1=c+span/2;}",
    "const MB={x0:0,x1:0,n0:0,n1:0};{const xs=TR.map(p=>p.x),ns=TR.map(p=>p.n);let x0=Math.min(...xs),x1=Math.max(...xs),n0=Math.min(...ns),n1=Math.max(...ns);const mg=Math.max(250,(x1-x0+n1-n0)*0.12);x0-=mg;x1+=mg;n0-=mg;n1+=mg;\n  const cx=(x0+x1)/2,cn=(n0+n1)/2;let wx=x1-x0,wn=n1-n0;if(wx/wn<600/380)wx=wn*600/380;else wn=wx*380/600;MB.x0=cx-wx/2;MB.x1=cx+wx/2;MB.n0=cn-wn/2;MB.n1=cn+wn/2;}")
rep("const sh=Math.max(0,Math.min(1,0.62+(-hx+hn)*0.03));const t=(h-2400)/1550;","const sh=Math.max(0,Math.min(1,0.62+(-hx+hn)*0.03));const t=Math.max(0,Math.min(1,(h-PLO+150)/(PHI-PLO+300)));")
rep("if(Math.abs((h%100))<6&&h>2500)","const ci=(PHI-PLO)>600?100:(PHI-PLO)>200?50:20;if(Math.abs((h%ci))<ci*0.06)")
rep("""function start(mode){const sv=load();if(sv){S.stamps=sv.stamps||{};S.recs=sv.recs||{};S.quality=sv.quality||S.quality;S.weather=sv.weather||S.weather;}
  if(mode==='cont'&&sv){Object.assign(S,sv);}
  else if(mode==='dawn'){placeAt(WPS.find(w=>w.name==='排雲山莊').s+2,210);S.weather='sea';}
  else{placeAt(0,480);}
  S.runStart=mode==='day'?S.min:(mode==='cont'?S.runStart:null);
  applyQuality();setAuto(S.auto);$('title').classList.remove('show');paused=false;last=performance.now();save();
  toast(mode==='dawn'?'凌晨 3:30，從排雲山莊出發':'早安，從塔塔加登山口出發');}
$('startDay').onclick=()=>start('day');$('startDawn').onclick=()=>start('dawn');$('contBtn').onclick=()=>start('cont');""",
"""function start(mode){const sv=load();if(sv){S.stamps=sv.stamps||{};S.recs=sv.recs||{};S.quality=sv.quality||S.quality;S.weather=sv.weather||S.weather;}
  let st=null;
  if(mode==='cont'&&sv){Object.assign(S,sv);}
  else{st=R.starts[+mode]||R.starts[0];const w=st.wp==null?WPS[0]:(typeof st.wp==='number'?WPS[st.wp]:WPS.find(w=>w.name===st.wp));placeAt(w.s+(st.off||0),st.min);if(st.weather)S.weather=st.weather;}
  S.runStart=(st&&!st.wp&&!st.off)?S.min:(mode==='cont'?S.runStart:null);
  applyQuality();setAuto(S.auto);$('title').classList.remove('show');paused=false;last=performance.now();save();
  toast(st?st.toast:'繼續上次的位置');}
$('contBtn').onclick=()=>start('cont');
$('sub').textContent=R.sub;document.title='雲步・'+R.name;$('fineSrc').textContent=R.credit;
$('starts').innerHTML=R.starts.map((st,i)=>`<button class="big ${i?'':'pri'}" data-i="${i}">${st.label}<small>${st.desc}</small></button>`).join('');
$('starts').onclick=e=>{const b=e.target.closest('button');if(b)start(b.dataset.i);};
$('pickInfo').textContent=`現在：${R.name}・共 ${window.YUNBU_ROUTES.length} 條`;
$('pickBtn').onclick=()=>{const RS=window.YUNBU_ROUTES;let html='',grp='';RS.forEach(r=>{if(r.group!==grp){grp=r.group;html+=`<div class="grp">${grp}</div>`;}
  html+=`<button class="big ${r.id===R.id?'cur':''}" data-id="${r.id}">${r.name}<small>${r.blurb}</small></button>`;});$('routeList').innerHTML=html;$('routes').classList.add('show');};
$('routesBack').onclick=()=>$('routes').classList.remove('show');
$('routeList').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.id===R.id){$('routes').classList.remove('show');return;}
  let ok=false;try{localStorage.setItem('yunbu-route',b.dataset.id);ok=localStorage.getItem('yunbu-route')===b.dataset.id;}catch(_){}save();b.querySelector('small').textContent='載入中…';
  if(ok&&!new URLSearchParams(location.search).get('route'))location.reload();else{const u=new URL(location.href);u.searchParams.set('route',b.dataset.id);location.replace(u.toString());}};""")
rep("""return next?`${nm(prev.name)} → ${nm(next.name)}・還有 ${Math.max(0,(next.s-s)).toFixed(0)} m（地圖距離）`:'玉山主峰';}""",
    """return next?`${nm(prev.name)} → ${nm(next.name)}・還有 ${Math.max(0,(next.s-s)).toFixed(0)} m（地圖距離）`:WPS[WPS.length-1].name;}""")
rep("let msg='登上玉山主峰 3952 m！';","let msg=`登上${R.summit.name} ${R.summit.elev} m！`;")
rep("toast('在主峰看到日出了');","toast(`在${R.summit.short}看到日出了`);")
rep("placeAt(WPS[0].s,480);S.yaw+=0.4;","placeAt(WPS[0].s,R.starts[0].min);S.yaw+=0.4;")
rep("if(window._cabinWin)window._cabinWin.color.setHex(deg<2?0xffd27a:0x8a7a62);","if(window._cabinWin)window._cabinWin.color.setHex(deg<2?0xffd27a:0x8a7a62);if(window._marksWin)for(const m of window._marksWin)m.color.setHex(deg<2?0xffd27a:0x8a7a62);")
open(p,'w').write(s); print('ok part2')
