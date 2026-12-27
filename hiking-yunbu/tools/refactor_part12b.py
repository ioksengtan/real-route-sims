# 雲步 part12b：海拔剖面加強、里程小地圖、天氣（雷陣雨、下雨、下雪、自動天氣）
import sys
p=sys.argv[1];s=open(p).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:80],s.count(old))
    s=s.replace(old,new)
# ---------- CSS / HTML ----------
rep("#prof{width:100%;height:44px;","#prof{width:100%;height:52px;")
rep("#where{margin-top:4px;font-size:13px;opacity:.92}",
"#where{margin-top:4px;font-size:13px;opacity:.92;flex:1}\n#hrow{display:flex;gap:8px;align-items:flex-start}\n#mini{flex:none;width:108px;height:108px;margin-top:6px;border-radius:50%;pointer-events:auto;cursor:pointer;background:rgba(10,20,30,.35);box-shadow:0 0 0 2px rgba(255,255,255,.55)}\n#wxl{font-weight:400;font-size:13px;opacity:.9;align-self:center}")
rep('<span><b id="clock">--:--</b></span></div>','<span><b id="clock">--:--</b></span><span id="wxl"></span></div>')
rep('<span><b id="km">0.0</b><small> K</small></span>','<span><b id="km">0.0</b><small id="kmt"> K</small></span>')
rep("$('sub').textContent=R.sub;","$('kmt').textContent=` / ${TOTALK.toFixed(1)} K`;$('sub').textContent=R.sub;")
rep('  <canvas id="prof"></canvas>\n  <div id="where"></div>','  <canvas id="prof"></canvas>\n  <div id="hrow"><div id="where"></div><canvas id="mini" aria-label="小地圖，點一下打開大地圖"></canvas></div>')
# ---------- groundMat：雪與濕地 ----------
rep("function groundMat(opts,fine,scree){const m=new THREE.MeshLambertMaterial(opts);\n  m.onBeforeCompile=sh=>{sh.uniforms.uFine={value:fine};sh.uniforms.uScree={value:scree?1:0};",
"""const WXU={uSnow:{value:0},uWet:{value:0},uSnowLine:{value:9000}}; // 天氣共用：積雪量、地面濕、雪線
function groundMat(opts,fine,scree,trail){const m=new THREE.MeshLambertMaterial(opts);
  m.onBeforeCompile=sh=>{sh.uniforms.uFine={value:fine};sh.uniforms.uScree={value:scree?1:0};sh.uniforms.uTrod={value:trail?0.5:1};Object.assign(sh.uniforms,WXU);""")
rep("sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vWP;').replace('#include <fog_vertex>','#include <fog_vertex>\\nvWP=(modelMatrix*vec4(transformed,1.)).xyz;');",
"sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vWP;varying vec3 vWN;').replace('#include <fog_vertex>','#include <fog_vertex>\\nvWP=(modelMatrix*vec4(transformed,1.)).xyz;vWN=normalize(mat3(modelMatrix)*objectNormal);');")
rep("varying vec3 vWP;uniform float uFine,uScree;","varying vec3 vWP;varying vec3 vWN;uniform float uFine,uScree,uSnow,uWet,uSnowLine,uTrod;")
rep("diffuseColor.rgb*=vec3(1.+0.12*(c-.5),1.+0.05*(b-.5),1.-0.1*(c-.5));}`);};",
"""diffuseColor.rgb*=vec3(1.+0.12*(c-.5),1.+0.05*(b-.5),1.-0.1*(c-.5));
float cov=0.;if(uSnow>0.){float up=smoothstep(0.45,0.8,abs(vWN.y));float alt=smoothstep(uSnowLine-140.,uSnowLine+60.,vWP.y);float nn=gn(p*0.35)*0.55+gn(p*1.9)*0.45;
cov=clamp(uSnow*1.35-0.3+(nn-0.5)*0.8,0.,1.)*up*alt*uTrod;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(0.9,0.93,0.97)*(0.92+0.1*a),cov);}
diffuseColor.rgb*=1.-0.3*uWet*(1.-cov);}`);};""")
# 步道帶用 trail 參數（積雪被踩過比較少）
rep("groundMat({vertexColors:true,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,side:THREE.DoubleSide},4)","groundMat({vertexColors:true,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,side:THREE.DoubleSide},4,false,true)")
# ---------- 天氣系統 ----------
rep("/* ===== 太陽位置（台灣時間） ===== */","""/* ===== 天氣：雨、雪、閃電、依季節與時段的自動天氣 ===== */
// 各路線氣候（每月機率，索引 0 = 1 月）。R.climate 可指定；沒指定就依路線推算
const MON=x=>typeof x==='number'?Array(12).fill(x):x;
const CLIMATES={
  'tw-high':{sea:0.55,fog:0.5,storm:[.03,.04,.08,.18,.42,.52,.58,.58,.42,.14,.06,.04],snow:[.22,.2,.12,.02,0,0,0,0,0,0,.04,.16],rain:[.06,.08,.1,.12,.1,.08,.04,.04,.06,.04,.05,.05],snowLine:[2900,2950,3150,3500,9e3,9e3,9e3,9e3,9e3,3600,3300,3000]},
  'tw-mid':{sea:0.45,fog:0.55,storm:[.02,.03,.06,.15,.38,.48,.52,.52,.36,.1,.04,.02],snow:[.06,.05,.02,0,0,0,0,0,0,0,0,.04],rain:[.1,.12,.14,.15,.12,.1,.05,.05,.08,.08,.08,.08],snowLine:[2400,2450,2700,9e3,9e3,9e3,9e3,9e3,9e3,9e3,2900,2500]},
  'tw-north':{sea:0.3,fog:0.4,storm:[.01,.02,.05,.12,.3,.4,.45,.45,.3,.06,.02,.01],snow:[.02,.01,0,0,0,0,0,0,0,0,0,.01],rain:[.4,.38,.3,.2,.12,.08,.04,.04,.12,.3,.38,.42],snowLine:[1000,1050,9e3,9e3,9e3,9e3,9e3,9e3,9e3,9e3,9e3,1050]},
  'himalaya':{sea:0.4,fog:[.2,.2,.3,.4,.5,.7,.8,.8,.6,.3,.2,.2],storm:[0,0,.02,.05,.1,.3,.45,.45,.25,.03,0,0],snow:[.12,.15,.15,.12,.1,.3,.4,.4,.3,.08,.06,.1],rain:0,snowLine:[3800,3800,4000,4300,4700,5200,5400,5400,5100,4500,4100,3900]},
  'kili':{sea:0.75,fog:[.4,.4,.6,.7,.6,.4,.35,.35,.35,.45,.6,.55],storm:[.05,.05,.12,.2,.1,.02,.02,.02,.02,.05,.12,.1],snow:[.08,.08,.15,.22,.15,.06,.05,.05,.05,.08,.15,.12],rain:0,snowLine:4900},
  'caucasus':{sea:0.4,fog:0.35,storm:[0,0,0,.02,.1,.25,.3,.3,.15,.02,0,0],snow:[.42,.42,.4,.35,.25,.12,.1,.1,.15,.3,.4,.42],rain:0,snowLine:[1500,1500,1800,2400,3000,3600,4000,4000,3500,2800,2000,1600]},
  'andes':{sea:0.1,fog:0.15,storm:[.12,.12,.1,.08,.05,.05,.05,.05,.06,.08,.1,.12],snow:[.08,.08,.12,.2,.35,.4,.4,.4,.32,.2,.12,.08],rain:0,snowLine:[3800,3800,3500,3000,2600,2400,2400,2400,2700,3100,3500,3800]},
  'canyon':{sea:0.03,fog:0.05,storm:[0,0,0,0,.02,.1,.45,.45,.25,.02,0,0],snow:[.12,.1,.08,.03,0,0,0,0,0,0,.04,.1],rain:[.06,.06,.06,.04,.02,0,0,0,0,.04,.05,.06],snowLine:[1700,1750,1900,2100,9e3,9e3,9e3,9e3,9e3,2200,1900,1750]}};
const CLKEY=R.climate||({ebc:'himalaya',kili:'kili',elbrus:'caucasus',aconcagua:'andes',grandcanyon:'canyon',qixing:'tw-north',xiangshan:'tw-north'}[R.id])||(R.summit&&R.summit.elev>=3000?'tw-high':'tw-mid');
const CL0=CLIMATES[CLKEY],MO=new Date().getMonth();
const CL={sea:MON(CL0.sea)[MO],fog:MON(CL0.fog)[MO],storm:MON(CL0.storm)[MO],snow:MON(CL0.snow)[MO],rain:MON(CL0.rain)[MO],snowLine:MON(CL0.snowLine)[MO]};
// 每天的天氣劇本（同一天固定，換一天就不同）
function dayRng(d){let h=2166136261;const k=R.id+':'+d+':'+new Date().getFullYear();for(let i=0;i<k.length;i++){h^=k.charCodeAt(i);h=Math.imul(h,16777619);}return()=>{h=Math.imul(h^(h>>>15),2246822507);h=Math.imul(h^(h>>>13),3266489909);h^=h>>>16;return(h>>>0)/4294967296;};}
const planCache={};
function dayPlan(d){if(planCache[d])return planCache[d];const r=dayRng(d);
  const p={sea:r()<CL.sea,fog:r()<CL.fog,storm:r()<CL.storm,snow:r()<CL.snow,rain:r()<CL.rain,stormAt:780+r()*150,stormLen:60+r()*90,fogAt:690+r()*120,fogEnd:960+r()*150,
    snowAt:r()*660,snowLen:240+r()*480,rainAt:r()*900,rainLen:120+r()*300};
  if(p.snow)p.storm=false;return planCache[d]=p;}
function autoKey(min,d){const p=dayPlan(d);
  if(S.wxHint&&S.wxHint.day===d&&min>=S.wxHint.from&&min<S.wxHint.until)return S.wxHint.k;
  if(p.snow&&min>=p.snowAt&&min<p.snowAt+p.snowLen)return 'fall';
  if(p.storm){if(min>=p.stormAt&&min<p.stormAt+p.stormLen)return 'storm';if(min>=p.stormAt-70&&min<p.stormAt+p.stormLen+60)return 'mist';}
  if(p.rain&&min>=p.rainAt&&min<p.rainAt+p.rainLen)return 'fall';
  if(p.fog&&min>=p.fogAt&&min<p.fogEnd)return 'mist';
  if(p.sea&&(min<720||min>=1020))return 'sea';
  return 'clear';}
// 天氣效果：霧濃度、雲量、陰天、降水（rain/snow）、強度、閃電
const WXP={clear:{fog:0.000022,cov:0.22,dim:0,pr:0},sea:{fog:0.000032,cov:0.8,dim:0,pr:0},mist:{fog:0.0028,cov:0.6,dim:0.35,pr:0},
  storm:{fog:0.0016,cov:0.92,dim:0.78,pr:1,type:'rain',bolt:true},rain:{fog:0.0013,cov:0.85,dim:0.5,pr:0.55,type:'rain'},snow:{fog:0.0021,cov:0.88,dim:0.45,pr:0.85,type:'snow'}};
const WXNAME={clear:'晴朗',sea:'雲海',mist:'起霧',storm:'雷陣雨',rain:'下雨',snow:'下雪'};
// 降水粒子：在相機周圍的盒子裡循環，位置在 GPU 上算
const PBOX=new THREE.Vector3(56,34,56),PMAX=3200;
function precipMesh(kind){const g=new THREE.BufferGeometry(),n=PMAX,base=new Float32Array(n*(kind==='rain'?6:3)),tip=new Float32Array(n*(kind==='rain'?2:1));seed=41+(kind==='rain'?0:7);
  for(let i=0;i<n;i++){const b=[rnd(),rnd(),rnd()];if(kind==='rain'){base.set(b,i*6);base.set(b,i*6+3);tip[i*2+1]=1;}else base.set(b,i*3);}
  g.setAttribute('position',new THREE.BufferAttribute(base,3));g.setAttribute('tip',new THREE.BufferAttribute(tip,1));
  const u={uT:{value:0},uCam:{value:new THREE.Vector3()},uBox:{value:PBOX},uVel:{value:new THREE.Vector3()},uCol:{value:new THREE.Color()},uOp:{value:0},uScale:{value:500}};
  const vs=`attribute float tip;uniform float uT,uScale;uniform vec3 uCam,uBox,uVel;varying float vF;
    void main(){vec3 o=position*uBox+uVel*uT;${kind==='snow'?'o.x+=sin(uT*1.1+position.y*40.)*0.6;o.z+=cos(uT*0.9+position.x*37.)*0.6;':''}
    vec3 p=mod(o-uCam,uBox)-uBox*0.5+uCam;${kind==='rain'?'p-=uVel*0.05*tip;':''}vec4 mv=modelViewMatrix*vec4(p,1.);
    vF=1.-smoothstep(uBox.x*0.25,uBox.x*0.5,length(p.xz-uCam.xz));gl_Position=projectionMatrix*mv;${kind==='snow'?'gl_PointSize=clamp(0.09*uScale/-mv.z,1.2,9.);':''}}`;
  const fs=`uniform vec3 uCol;uniform float uOp;varying float vF;void main(){${kind==='snow'?'vec2 d=gl_PointCoord-0.5;float a=smoothstep(0.5,0.15,length(d));':'float a=1.;'}gl_FragColor=vec4(uCol,a*uOp*vF);}`;
  const m=new THREE.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:fs,transparent:true,depthWrite:false,fog:false});
  const o=kind==='rain'?new THREE.LineSegments(g,m):new THREE.Points(g,m);o.frustumCulled=false;o.visible=false;o.renderOrder=3;scene.add(o);return o;}
const RAIN=precipMesh('rain'),SNOW=precipMesh('snow');
// 閃電：遠方一道折線＋整片天空閃白
const boltMat=new THREE.LineBasicMaterial({color:0xf2f0ff,transparent:true,opacity:0,fog:false,depthWrite:false});
const bolt=new THREE.Line(new THREE.BufferGeometry(),boltMat);bolt.frustumCulled=false;bolt.visible=false;scene.add(bolt);
const WXS={key:'',pr:0,type:'rain',dim:0,flash:0,nextBolt:6,boltT:0,label:''};
function strike(){const a=rnd()*6.283,d=900+rnd()*2200,cx=camera.position.x+Math.cos(a)*d,cz=camera.position.z+Math.sin(a)*d;
  const top=camera.position.y+700+rnd()*500,gy=H(cx,-cz);const pts=[];let x=cx,z=cz;for(let y=top;y>gy;y-=40+rnd()*60){pts.push(x,y,z);x+=(rnd()-0.5)*90;z+=(rnd()-0.5)*90;}pts.push(x,gy,z);
  bolt.geometry.dispose();bolt.geometry=new THREE.BufferGeometry();bolt.geometry.setAttribute('position',new THREE.Float32BufferAttribute(pts,3));WXS.flash=1;WXS.boltT=0;}
// 每一幀：決定目前天氣並更新雨雪、積雪、濕地
function curWeather(alt){let k=S.weather==='auto'?autoKey(S.min,S.day||0):S.weather;
  if(k==='fall')k=alt>=CL.snowLine-60?'snow':'rain';return k;}
function weatherStep(dt,alt,gmin){const k=curWeather(alt),P=WXP[k]||WXP.clear;
  if(k!==WXS.key){if(WXS.key&&S.weather==='auto'&&!paused){const was=WXS.key;
      const msg=k==='storm'?'雷陣雨來了，遠處在打雷':k==='rain'?'下起雨了':k==='snow'?'開始下雪了':k==='mist'?(was==='storm'||was==='rain'?'雨停了，霧還沒散':'起霧了'):(was==='snow'?'雪停了':was==='storm'||was==='rain'?'雨停了':was==='mist'?'霧散了':'');if(msg)toast(msg);}
    WXS.key=k;$('wxl').textContent=WXNAME[k]+(S.weather==='auto'?'':'（固定）');}
  const f=Math.min(1,dt*0.5);WXS.pr+=(P.pr-WXS.pr)*f;WXS.dim+=(P.dim-WXS.dim)*f;if(P.type)WXS.type=P.type;
  // 積雪：下雪時累積（約 2 小時積滿），停了慢慢融（晴天白天融得快）
  if(k==='snow')S.snowCover=Math.min(1,(S.snowCover||0)+gmin/130*WXS.pr);else if(S.snowCover>0)S.snowCover=Math.max(0,S.snowCover-gmin/(k==='clear'&&S.min>480&&S.min<1020?320:900));
  if(k==='snow')S.snowLn=Math.min(S.snowLn||9e3,S.weather==='snow'?alt-350:CL.snowLine);if(!(S.snowCover>0))S.snowLn=CL.snowLine;
  WXU.uSnow.value=S.snowCover||0;WXU.uSnowLine.value+=((S.snowLn||CL.snowLine)-WXU.uSnowLine.value)*Math.min(1,dt*2);
  S.wet=Math.max(0,Math.min(1,(S.wet||0)+(WXS.type==='rain'&&WXS.pr>0.2?gmin/25:-gmin/240)));WXU.uWet.value=S.wet;
  // 粒子
  const q=S.quality==='low'?0.45:S.quality==='mid'?0.75:1;
  for(const [m,on] of [[RAIN,WXS.type==='rain'],[SNOW,WXS.type==='snow']]){const amt=on?WXS.pr:0;m.visible=amt>0.02;if(!m.visible)continue;
    const u=m.material.uniforms;u.uT.value+=dt;u.uCam.value.copy(camera.position);u.uOp.value=Math.min(1,amt*1.4)*(m===RAIN?0.55:0.95);
    m.geometry.setDrawRange(0,Math.round(PMAX*q*Math.min(1,amt*1.2))*(m===RAIN?2:1));u.uScale.value=renderer.domElement.height/(2*Math.tan(camera.fov*Math.PI/360));}
  RAIN.material.uniforms.uVel.value.set(1.2,-13,0.6);SNOW.material.uniforms.uVel.value.set(0.5,-1.3,0.3);
  // 閃電
  if(P.bolt&&WXS.pr>0.6){WXS.nextBolt-=dt;if(WXS.nextBolt<=0){strike();WXS.nextBolt=5+rnd()*12;}}
  if(WXS.flash>0){WXS.boltT+=dt;WXS.flash=Math.max(0,1-WXS.boltT/0.45)*(WXS.boltT<0.08||WXS.boltT>0.16?1:0.35);}
  bolt.visible=WXS.flash>0.15;boltMat.opacity=WXS.flash;
  return P;}

/* ===== 太陽位置（台灣時間） ===== */""")
# ---------- 遊戲狀態 ----------
rep("const S={x:0,n:0,yaw:0,pitch:-0.05,min:480,weather:'sea',quality:'mid',","const S={x:0,n:0,yaw:0,pitch:-0.05,min:480,day:0,weather:'auto',wxv:2,snowCover:0,wet:0,quality:'mid',")
# 時間：跨過午夜就換一天
rep("S.min+=dt*(input.ff?CONFIG.ffMul:S.clockMul)/60;if(S.min>=1440)S.min-=1440;",
"const gmin=dt*(input.ff?CONFIG.ffMul:S.clockMul)/60;S.min+=gmin;if(S.min>=1440){S.min-=1440;S.day=(S.day||0)+1;}")
# ---------- 天氣套用到畫面 ----------
old="""  const wx=S.weather,fogT=CONFIG.fogDensity[wx];scene.fog.density+=(fogT-scene.fog.density)*Math.min(1,dt*0.8);
  const fc=skyU.hor.value.clone();if(wx==='mist')fc.lerp(new THREE.Color(0.62,0.66,0.7).multiplyScalar(Math.max(0.12,amb*1.15)),0.85);scene.fog.color.copy(fc);
  if(wx==='mist'){skyU.zen.value.lerp(fc,0.75);skyU.hor.value.copy(fc);}
  renderer.setClearColor(fc);"""
new="""  const WP=weatherStep(dt,h,gmin),wx=WXS.key,fogT=WP.fog;scene.fog.density+=(fogT-scene.fog.density)*Math.min(1,dt*0.8);
  // 陰天：雲層遮住太陽，天空和霧變灰；閃電時整片亮一下
  const dim=WXS.dim,grey=new THREE.Color(0.62,0.66,0.7).multiplyScalar(Math.max(0.1,amb*1.15)*(1-dim*0.45));if(WXS.type==='snow'&&WXS.pr>0.1)grey.lerp(new THREE.Color(0.8,0.83,0.87).multiplyScalar(Math.max(0.1,amb*1.1)),WXS.pr);
  const fc=skyU.hor.value.clone().lerp(grey,Math.min(1,dim*1.6));scene.fog.color.copy(fc);
  if(dim>0.01){skyU.zen.value.lerp(fc,Math.min(1,dim*1.9));skyU.hor.value.lerp(fc,Math.min(1,dim*2.4));skyU.glow.value.multiplyScalar(1-Math.min(1,dim*1.5));}
  sun.intensity*=1-dim*0.85;hemi.intensity*=1-dim*0.3;
  if(WXS.flash>0){const fl=new THREE.Color(0.85,0.85,1);fc.lerp(fl,WXS.flash*0.55);scene.fog.color.copy(fc);skyU.zen.value.lerp(fl,WXS.flash*0.6);skyU.hor.value.lerp(fl,WXS.flash*0.6);hemi.intensity+=WXS.flash*2.2;}
  renderer.setClearColor(fc);"""
rep(old,new)
rep("const covT=wx==='clear'?0.22:wx==='sea'?0.8:0.6;cloudU.cov.value+=","const covT=WP.cov;cloudU.cov.value+=")
rep("cloudU.shade.value.copy(skyU.zen.value).lerp(new THREE.Color(0.55,0.6,0.7),0.5).multiplyScalar(Math.max(0.12,amb));",
"cloudU.shade.value.copy(skyU.zen.value).lerp(new THREE.Color(0.55,0.6,0.7),0.5).multiplyScalar(Math.max(0.12,amb)*(1-dim*0.4));cloudU.lit.value.multiplyScalar(1-dim*0.45);")
# ---------- 選單：天氣選項 ----------
rep("const WX=[['clear','晴朗'],['sea','雲海'],['mist','起霧']],","const WX=[['auto','自動'],['clear','晴朗'],['sea','雲海'],['mist','起霧'],['storm','雷陣雨'],['snow','下雪']],")
rep("opts($('wxOpts'),WX,S.weather,k=>{S.weather=k;save();});","opts($('wxOpts'),WX,S.weather,k=>{S.weather=k;S.wxHint=null;save();});$('wxNote').textContent=wxNote();")
rep('<h3>天氣</h3>\n  <div class="opts" id="wxOpts"></div>','<h3>天氣</h3>\n  <div class="opts" id="wxOpts"></div>\n  <p id="wxNote" style="font-size:13px;opacity:.75;margin-top:6px"></p>')
rep("function openMenu(){","""function wxNote(){const m=MO+1;const bits=[];if(CL.storm>0.25)bits.push('午後常有雷陣雨');else if(CL.fog>0.4)bits.push('午後常起霧');if(CL.snow>0.1&&THI>=CL.snowLine-60)bits.push(`冷鋒來時 ${Math.round(CL.snowLine/100)*100} m 以上會下雪`);else if(CL.snow>0.1)bits.push('高處偶爾下雪');if(CL.rain>0.25)bits.push('常下毛毛雨');
  return `自動：依 ${m} 月的季節和時段變化${bits.length?'，'+bits.join('，'):''}。每一天的天氣都不一樣。`;}
function openMenu(){""")
# ---------- 開始／存檔 ----------
rep("function start(mode){const sv=load();if(sv){S.stamps=sv.stamps||{};S.recs=sv.recs||{};S.quality=sv.quality||S.quality;S.weather=sv.weather||S.weather;}",
"function start(mode){const sv=load();if(sv){S.stamps=sv.stamps||{};S.recs=sv.recs||{};S.quality=sv.quality||S.quality;S.weather=sv.wxv?(sv.weather||S.weather):'auto';S.day=sv.day||0;}")
rep("  if(mode==='cont'&&sv){Object.assign(S,sv);resnap();}","  if(mode==='cont'&&sv){Object.assign(S,sv);if(!sv.wxv){S.weather='auto';S.wxv=2;}resnap();}")
rep("placeAt(w.s+(st.off||0),st.min);if(st.weather)S.weather=st.weather;}",
"placeAt(w.s+(st.off||0),st.min);S.day=(S.day||0)+1;S.snowCover=0;S.wet=0;S.wxHint=null;if(st.weather){if(S.weather==='auto')S.wxHint={k:st.weather,day:S.day,from:st.min,until:st.min+180};else S.weather=st.weather;}}")
rep("function boot(hd){if(hd&&hd.x){Object.assign(S,hd);resnap();","function boot(hd){if(hd&&hd.x){Object.assign(S,hd);if(!hd.wxv){S.weather='auto';S.wxv=2;}resnap();")
# ---------- 海拔剖面 ----------
old=s[s.index("/* ===== HUD：海拔剖面 ===== */"):s.index("/* ===== 選單 ===== */")]
new="""/* ===== HUD：海拔剖面 ===== */
const prof=$('prof'),pctx=prof.getContext('2d');let profImg=null,profPath=null;
// 累計爬升／下降（平滑後的高度），算「還要爬多少」
const CUP=new Float64Array(TR.length),CDN=new Float64Array(TR.length);
{const hs=TR.map((p,i)=>{let a=0,c=0;for(let j=i-4;j<=i+4;j++)if(j>=0&&j<TR.length){a+=TR[j].h;c++;}return a/c;});
  for(let i=1;i<TR.length;i++){const d=hs[i]-hs[i-1];CUP[i]=CUP[i-1]+Math.max(0,d);CDN[i]=CDN[i-1]+Math.max(0,-d);}}
function drawProfileBase(){const dp=devicePixelRatio,w=prof.clientWidth*dp,h=prof.clientHeight*dp;prof.width=w;prof.height=h;
  const lo=PLO,hi=PHI,top=14*dp,bh=h-top;const yy=el=>h-(el-lo)/(hi-lo)*bh;pctx.clearRect(0,0,w,h);
  profPath=new Path2D();profPath.moveTo(0,h);const st=Math.max(1,Math.round(12/STEP));TR.forEach((p,i)=>{if(i%st&&i<TR.length-1)return;profPath.lineTo(p.s/TLEN*w,yy(p.h));});profPath.lineTo(w,h);profPath.closePath();
  pctx.fillStyle='rgba(255,255,255,.26)';pctx.fill(profPath);
  pctx.fillStyle='rgba(255,255,255,.75)';WPS.filter(w=>STAMPS.includes(w.name)).forEach(wp=>{const x=wp.s/TLEN*w;pctx.fillRect(x-0.5*dp,top,dp,bh);});
  pctx.font=`${10*dp}px sans-serif`;pctx.fillStyle='rgba(255,255,255,.8)';pctx.textBaseline='top';pctx.textAlign='left';pctx.fillText(Math.round(THI)+' m',3*dp,1*dp);
  profImg=pctx.getImageData(0,0,w,h);}
function drawProfile(){if(!profImg)return;pctx.putImageData(profImg,0,0);const dp=devicePixelRatio,w=prof.width,h=prof.height,top=14*dp,bh=h-top;const nt=nearestTrail(S.x,S.n,4);if(nt.i<0||nt.d>60)return;const p=TR[nt.i];
  const x=p.s/TLEN*w,y=h-(H(S.x,S.n)-PLO)/(PHI-PLO)*bh;
  pctx.save();pctx.beginPath();pctx.rect(0,0,x,h);pctx.clip();pctx.fillStyle='rgba(255,138,80,.55)';pctx.fill(profPath);pctx.restore();
  // 下一個里程點的名字
  const nx=WPS.find(w=>STAMPS.includes(w.name)&&w.s>p.s+3);pctx.font=`${10*dp}px sans-serif`;pctx.textBaseline='top';
  if(nx){const tx=nx.s/TLEN*w,label='→ '+nx.name;pctx.textAlign=tx>w*0.7?'right':'left';pctx.fillStyle='#fff';pctx.fillText(label,tx+(tx>w*0.7?-3:3)*dp,1*dp);}
  pctx.fillStyle='#ff6b3d';pctx.strokeStyle='#fff';pctx.lineWidth=1.5*dp;pctx.beginPath();pctx.arc(x,y,4.5*dp,0,7);pctx.fill();pctx.stroke();}

/* ===== HUD：里程小地圖（跟著面向轉，上方是前方） ===== */
const mini=$('mini'),mnc=mini.getContext('2d');const MM={res:4,x0:0,n1:0,w:0,h:0,cv:null,row:0,done:false};
{const xs=TR.map(p=>p.x),ns=TR.map(p=>p.n),mg=420;const x0=Math.max(FAR.x0,Math.min(...xs)-mg),x1=Math.min(FAR.x0+(FAR.w-1)*FAR.dx,Math.max(...xs)+mg),n0=Math.max(FAR.n0,Math.min(...ns)-mg),n1=Math.min(FAR.n0+(FAR.h-1)*FAR.dx,Math.max(...ns)+mg);
  MM.res=Math.max(4,Math.max(x1-x0,n1-n0)/1500);MM.x0=x0;MM.n1=n1;MM.w=Math.ceil((x1-x0)/MM.res);MM.h=Math.ceil((n1-n0)/MM.res);}
function miniBaseStep(rows){if(MM.done)return;if(!MM.cv){MM.cv=document.createElement('canvas');MM.cv.width=MM.w;MM.cv.height=MM.h;MM.cx=MM.cv.getContext('2d');MM.img=MM.cx.createImageData(MM.w,1);}
  const ci=(PHI-PLO)>600?100:(PHI-PLO)>200?50:20,r=MM.res;
  for(let q=0;q<rows&&MM.row<MM.h;q++,MM.row++){const n=MM.n1-MM.row*r,d=MM.img.data;
    for(let i=0;i<MM.w;i++){const x=MM.x0+i*r,h=H(x,n),hx=H(x+r,n)-h,hn=H(x,n+r)-h;const sh=Math.max(0.35,Math.min(1.15,0.78+(-hx+hn)/r*0.9));
      const t=Math.max(0,Math.min(1,(h-PLO+150)/(PHI-PLO+300)));const k=i*4;let cr=(120+t*70)*sh,cg=(140+t*45)*sh,cb=(105+t*70)*sh;
      const hc=Math.floor(h/ci),hc2=Math.floor((h+Math.abs(hx)+Math.abs(hn))/ci);if(hc!==hc2){cr*=0.78;cg*=0.78;cb*=0.78;}
      d[k]=cr;d[k+1]=cg;d[k+2]=cb;d[k+3]=255;}
    MM.cx.putImageData(MM.img,0,MM.row);}
  if(MM.row>=MM.h)MM.done=true;}
function drawMini(){const dp=devicePixelRatio,W2=mini.clientWidth*dp;if(mini.width!==W2){mini.width=W2;mini.height=W2;}miniBaseStep(MM.done?0:90);
  const c=mnc,r=W2/2,RM=230,k=r/RM;c.clearRect(0,0,W2,W2);c.save();c.beginPath();c.arc(r,r,r,0,7);c.clip();c.fillStyle='rgba(30,40,45,.85)';c.fillRect(0,0,W2,W2);
  const fx=-Math.sin(S.yaw),fn=Math.cos(S.yaw),th=-Math.PI/2-Math.atan2(-fn,fx);
  c.translate(r,r);c.rotate(th);c.scale(k,k);
  if(MM.cv){c.globalAlpha=MM.done?1:0.6;c.imageSmoothingEnabled=true;c.drawImage(MM.cv,MM.x0-S.x,-(MM.n1-S.n),MM.w*MM.res,MM.h*MM.res);c.globalAlpha=1;}
  const nt=nearestTrail(S.x,S.n,4),ci=nt.i>=0&&nt.d<60?nt.i:-1;const R2=(RM*1.5)**2;
  c.lineCap='round';c.lineJoin='round';
  for(const [from,to,col,lw] of [[0,ci<0?TR.length-1:ci,'#ff7a45',6],[ci<0?TR.length:ci,TR.length-1,'#fff',5]]){if(to<=from)continue;c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=(lw+3)/k*dp/2;
    for(const pass of[0,1]){c.beginPath();let pen=false;for(let i=from;i<=to;i++){const p=TR[i],dx=p.x-S.x,dn=p.n-S.n;if(dx*dx+dn*dn>R2){pen=false;continue;}if(pen)c.lineTo(dx,-dn);else{c.moveTo(dx,-dn);pen=true;}}
      if(pass){c.strokeStyle=col;c.lineWidth=lw/k*dp/2;}c.stroke();}}
  c.fillStyle='#1c2430';c.strokeStyle='#fff';c.lineWidth=1.5/k*dp;for(const w of TP){const dx=w.x-S.x,dn=w.n-S.n;if(dx*dx+dn*dn>R2)continue;c.beginPath();c.arc(dx,-dn,3.5/k*dp,0,7);c.fill();c.stroke();}
  c.restore();
  // 中心的人（箭頭朝上＝前方）與北方
  c.fillStyle='#ff6b3d';c.strokeStyle='#fff';c.lineWidth=1.5*dp;c.beginPath();c.moveTo(r,r-9*dp);c.lineTo(r+6*dp,r+6*dp);c.lineTo(r,r+3*dp);c.lineTo(r-6*dp,r+6*dp);c.closePath();c.fill();c.stroke();
  const nX=r+Math.sin(th)*r*0.78,nY=r-Math.cos(th)*r*0.78;c.font=`bold ${11*dp}px sans-serif`;c.textAlign='center';c.textBaseline='middle';c.fillStyle='rgba(0,0,0,.45)';c.beginPath();c.arc(nX,nY,8*dp,0,7);c.fill();c.fillStyle='#fff';c.fillText('N',nX,nY+0.5*dp);
  c.font=`${9*dp}px sans-serif`;c.fillStyle='rgba(255,255,255,.85)';c.fillText('100 m',r,W2-9*dp);c.fillRect(r-100*k/2,W2-16*dp,100*k,1.5*dp);}
mini.addEventListener('click',()=>openMenu());

"""
s=s.replace(old,new)
# where 文字：官方里程與剩餘爬升
old=s[s.index("function whereText(){"):s.index("/* ===== 主迴圈 ===== */")]
new="""function whereText(){const nt=nearestTrail(S.x,S.n,4);if(nt.i<0||nt.d>40)return '離開步道了，點「沿步道走」可以回到步道';
  const s=TR[nt.i].s;let prev=WPS[0],next=null;for(const w of WPS){if(w.s<=s+3)prev=w;else{next=w;break;}}const nm=n=>n.replace(/^距主峰/,'距主峰 ');
  if(!next)return WPS[WPS.length-1].name;const left=(officialKm(next.s)-officialKm(s))*1000;const dist=left>=1000?(left/1000).toFixed(1)+' K':Math.round(left/10)*10+' m';
  const up=CUP[TR.length-1]-CUP[nt.i],dn=CDN[TR.length-1]-CDN[nt.i];const climb=up>=dn?`到${R.summit.short}還要爬 ${Math.round(up/10)*10} m`:`到${R.summit.short}還要下降 ${Math.round(dn/10)*10} m`;
  return `${nm(prev.name)} → ${nm(next.name)}・還有 ${dist}\\n${climb}`;}

"""
s=s.replace(old,new)
rep("#where{margin-top:4px;font-size:13px;opacity:.92;flex:1}","#where{margin-top:4px;font-size:13px;opacity:.92;flex:1;white-space:pre-line}")
rep("$('where').textContent=whereText();drawProfile();}","$('where').textContent=whereText();drawProfile();drawMini();}")
# 標題切換路線前把 wxl 清掉不用；除錯介面加 hud
rep("window.__yunbu={R,S,H,TR,WPS,step,","window.__yunbu={R,S,H,TR,WPS,hud:()=>{drawProfileBase();drawProfile();for(let i=0;i<40&&!MM.done;i++)miniBaseStep(200);drawMini();},CL,CLKEY,dayPlan,autoKey,step,")
open(p,'w').write(s);print('patched')
s=open(p).read()
def rep2(old,new):
    global s
    assert s.count(old)==1,old[:60];s=s.replace(old,new)
rep2("stars.material.opacity=Math.max(0,Math.min(1,(-deg-4)/8));","stars.material.opacity=Math.max(0,Math.min(1,(-deg-4)/8))*(1-Math.min(1,WXS.dim*1.6));")
open(p,'w').write(s);print('patched2')
