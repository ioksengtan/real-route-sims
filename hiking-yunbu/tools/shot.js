// 無頭截圖：xvfb-run node shot.js 遊戲資料夾 路線id 輸出前綴 '[{"s":0,"min":480,"yaw":0,"pitch":0,"wx":"clear"},...]'
const path=require('path'),fs=require('fs');
const M='/tmp/glenv/node_modules/';
const createGL=require(M+'gl'),{createCanvas}=require(M+'@napi-rs/canvas'),{PNG}=require(M+'pngjs');
const [dir,route,out,scen]=process.argv.slice(2);const W=540,Hh=960;
const gl=createGL(W,Hh,{antialias:false,preserveDrawingBuffer:true});
const t2=gl.texImage2D.bind(gl);
gl.texImage2D=function(...a){if(a.length===6&&a[5]&&a[5].getContext){const c=a[5];const id=c.getContext('2d').getImageData(0,0,c.width,c.height);return t2(a[0],a[1],a[2],c.width,c.height,0,a[3],a[4],new Uint8Array(id.data.buffer));}return t2(...a);};
function el(id){const e={id,style:{},classList:{_s:new Set(),add(c){this._s.add(c)},remove(c){this._s.delete(c)},toggle(c,v){v?this._s.add(c):this._s.delete(c)},contains(c){return this._s.has(c)}},
  textContent:'',innerHTML:'',dataset:{},addEventListener(){},setPointerCapture(){},querySelector(){return el('q')},clientWidth:W,clientHeight:44,width:600,height:380};
  return e;}
const els={};
const glCanvas=el('gl');glCanvas.width=W;glCanvas.height=Hh;glCanvas.clientWidth=W;glCanvas.clientHeight=Hh;glCanvas.getContext=(t)=>gl;glCanvas.style={};glCanvas.addEventListener=()=>{};glCanvas.getBoundingClientRect=()=>({left:0,top:0,width:W,height:Hh});
function canvas2d(w=300,h=150){const c=createCanvas(w,h);return c;}
const document={getElementById(id){if(id==='gl')return glCanvas;if(!els[id]){const e=el(id);if(id==='prof'||id==='mapc'){const c=canvas2d(id==='prof'?W:600,id==='prof'?44:380);c.style={};c.clientWidth=id==='prof'?W:600;c.clientHeight=id==='prof'?44:380;c.addEventListener=()=>{};els[id]=c;}else els[id]=e;}return els[id];},
  createElement(t){if(t==='canvas')return canvas2d();return el(t);},createElementNS(ns,t){if(t==='canvas'){const c=canvas2d();c.style={};c.addEventListener=()=>{};return c;}return el(t);},
  addEventListener(){},head:{appendChild(){}},hidden:false,body:el('body')};
const window=globalThis;Object.assign(globalThis,{window,document,innerWidth:W,innerHeight:Hh,devicePixelRatio:1,addEventListener(){},requestAnimationFrame(){},
  localStorage:{_d:{},getItem(k){return this._d[k]??null},setItem(k,v){this._d[k]=String(v)}},location:{search:'?route='+route,href:'http://x/?route='+route},self:globalThis});
globalThis.HTMLCanvasElement=function(){};globalThis.ImageBitmap=function(){};globalThis.OffscreenCanvas=undefined;
const vm=require('vm');
function run(file){vm.runInThisContext(fs.readFileSync(file,'utf8'),{filename:file});}
run(M+'three/build/three.min.js');
const html=fs.readFileSync(path.join(dir,'index.html'),'utf8');
run(path.join(dir,'routes.js'));
const R=window.YUNBU_ROUTES.find(r=>r.id===route);
run(path.join(dir,R.file));
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
// 不跑動態載入，直接呼叫 YUNBU_MAIN
const main=scripts[0].replace(/\(function\(\)\{[\s\S]*?\}\)\(\);/,'');
vm.runInThisContext(main+'\nYUNBU_MAIN(window.YUNBU_ROUTES.find(r=>r.id==='+JSON.stringify(route)+'),'+(R.global?'window.'+R.global:'window.YUNBU_DATA['+JSON.stringify(R.data)+']')+');',{filename:'index.html'});
const Y=window.__yunbu;
Y.start('0');
const list=JSON.parse(scen||'[{}]');
list.forEach((c,i)=>{if(c.s!=null)Y.placeAt(c.s,c.min??480);if(c.min!=null)Y.S.min=c.min;if(c.wx)Y.S.weather=c.wx;Y.setAuto(false);if(c.yaw!=null)Y.S.yaw+=c.yaw;if(c.ayaw!=null)Y.S.yaw=c.ayaw;if(c.pitch!=null)Y.S.pitch=c.pitch;
  for(let k=0;k<40;k++)Y.step(0.05);Y.render();
  const px=new Uint8Array(W*Hh*4);gl.readPixels(0,0,W,Hh,gl.RGBA,gl.UNSIGNED_BYTE,px);const png=new PNG({width:W,height:Hh});
  for(let y=0;y<Hh;y++)for(let x=0;x<W;x++){const a=((Hh-1-y)*W+x)*4,b=(y*W+x)*4;png.data[b]=px[a];png.data[b+1]=px[a+1];png.data[b+2]=px[a+2];png.data[b+3]=255;}
  const f=`${out}_${i}.png`;fs.writeFileSync(f,PNG.sync.write(png));
  const S=Y.S;console.log(f,'alt',Math.round(Y.H(S.x,S.n)),'s',Math.round(S.s),'K',Y.officialKm(S.s).toFixed(2),'TLEN',Y.TR.length*4);});
