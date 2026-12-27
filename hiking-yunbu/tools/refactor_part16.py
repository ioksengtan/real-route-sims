#!/usr/bin/env python3
# 玉山主峰岩壁（R.crag）：風口到主峰的層狀裸岩壁、碎石著色與有稜角的落石。只有設定 crag 的路線才會用到。
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)

# 1. 著色器：層狀岩（岩層、節理、裂縫）與碎石。只在 R.crag 時注入，其他路線的著色器一字不變
SHADER=r'''
/* 層狀板岩與碎石的著色（R.crag）：mode 'rock' 整面都是岩壁；'ground' 依坡度分成岩壁與碎石；'trail' 只有碎石 */
const CRAGU={uRQ:{value:1}};
function rockShader(sh,mode){Object.assign(sh.uniforms,CRAGU);if(mode==='rock')sh.vertexShader=sh.vertexShader.replace('vWP=(modelMatrix*vec4(transformed,1.)).xyz;vWN=normalize(mat3(modelMatrix)*objectNormal);','\n#ifdef USE_INSTANCING\nvWP=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;vWN=normalize(mat3(instanceMatrix)*objectNormal);\n#else\nvWP=(modelMatrix*vec4(transformed,1.)).xyz;vWN=normalize(objectNormal);\n#endif\n');const c=R.crag,lo=(c.from||3600).toFixed(1),hx=h=>{const k=new THREE.Color(h);return`vec3(${k.r.toFixed(3)},${k.g.toFixed(3)},${k.b.toFixed(3)})`;},[c0,c1,c2,c3]=(c.colors||[0x86735c,0x7f7b74,0x9a734b,0x4c4238]).map(hx);
  sh.fragmentShader=sh.fragmentShader.replace('float gn(vec2 p){',`uniform float uRQ;float rkH=0.,rkA=0.,rkP=0.;
float gn(vec2 p);
// 碎裂的岩面：不規則格子，每格一塊有自己斜度的小石面。回傳 (亂數, 離邊緣, 高低)
vec3 fac(vec2 p){vec2 i=floor(p),f=p-i;float a=9.,b=9.;vec3 o=vec3(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(float(x),float(y)),e=i+g;float h1=gh(e),h2=gh(e+57.),h3=gh(e+113.);vec2 r=g+vec2(h1,h2)*.9+.05-f;float k=(h3-.5)*1.1,d=max(abs(r.x+r.y*k),abs(r.y-r.x*k*.5)*1.15+abs(r.x)*.18);if(d<a){b=a;a=d;o=vec3(h3,0.,h1*.55-dot(r,vec2(h2-.5,h1-.5))*1.5);}else if(d<b)b=d;}o.y=b-a;o.z*=smoothstep(.0,.16,o.y);return o;}
vec3 rockCol(vec3 P,vec3 N,float dd){float b=dot(P,vec3(.17,.965,.20))+(gn(P.xz*0.11)-.5)*1.2,t=(abs(N.x)>abs(N.z)?P.z:P.x)+P.y*.13;
 float f1=smoothstep(40.,8.,dd)*smoothstep(.10,.035,rkP),f2=smoothstep(280.,50.,dd)*smoothstep(.5,.16,rkP),f3=smoothstep(3500.,500.,dd),near=smoothstep(13.,3.,dd)*smoothstep(.03,.010,rkP);
 // 先把座標揉亂，格子和岩層就不會排成直線
 float n0=gn(vec2(t*.55,b*.7)+7.),n1=gn(vec2(t*1.9,b*2.3)),n2=gn(vec2(t*5.3,b*6.1)+3.);vec2 q=vec2(t+n1*.20+n2*.13,b+n0*.16+n1*.09+n2*.09);
 vec3 A=fac(q*vec2(.62,1.05));float tone=mix(1.,.80+.36*A.x,f2*(1.-.35*f1)),rust=gn(vec2(t*.33,b*.55)+3.)*.65+n1*.35;
 float ck=(1.-smoothstep(.0,.05+.06*n1,A.y))*f2*smoothstep(.30,.60,n0*.5+n2*.5)*.7;rkH+=A.z*.26*f2;
 tone*=mix(1.,.72+.56*gn(vec2(t*.10,b*.17)+11.),f3);tone*=mix(1.,.84+.32*n1,f2);
 if(uRQ>.5){vec3 B=fac(q*vec2(2.3,4.4)+5.);tone*=mix(1.,.80+.38*B.x,f1);ck=max(ck,(1.-smoothstep(.0,.07+.08*n2,B.y))*f1*smoothstep(.40,.66,n2*.55+n1*.45)*.72);rkH+=B.z*.085*f1;rust=mix(rust,B.x,.22*f1);
  // 短短的層裂：只在少數地方露出，長度不到一公尺
  float ly=q.y*5.2+n2*.35+B.x*3.1+q.x*(B.x-.5)*1.6,lf=abs(fract(ly)-.5),lm=smoothstep(.50,.75,fract(B.x*9.7))*smoothstep(.0,.12,B.y);ck=max(ck,smoothstep(.40,.49,lf)*lm*f1*.62);rkH-=lm*smoothstep(.30,.5,lf)*.02*f1;
  if(near>0.){vec3 D=fac(q*vec2(7.7,12.5)+19.);tone*=mix(1.,.84+.30*D.x,near);rkH+=D.z*.018*near;ck=max(ck,(1.-smoothstep(.0,.10,D.y))*near*smoothstep(.45,.7,n1)*.35);}
  tone*=mix(1.,.80+.40*gn(q*vec2(17.,21.)),smoothstep(18.,4.,dd)*smoothstep(.05,.015,rkP))*mix(1.,.86+.28*gn(q*vec2(47.,53.)),near);}
 else tone*=mix(1.,.72+.56*n2,f1);
 vec3 c=mix(${c1},${c0},smoothstep(.30,.52,rust));c=mix(c,${c2},smoothstep(.56,.78,rust)*.8);c=mix(c,vec3(.60,.57,.52),smoothstep(.66,.9,n0*.5+n2*.5)*.35*f2);c*=tone;return mix(c,${c3}*.5,ck);}
// 碎石：不規則格子，每格一塊有稜角的石片
vec3 cellv(vec2 p){vec2 i=floor(p),f=p-i;float a=9.,b=9.,id=0.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(float(x),float(y)),o=vec2(gh(i+g),gh(i+g+57.));float an=gh(i+g+23.)*6.28,ca=cos(an),sa=sin(an),sz=.75+.6*gh(i+g+91.);vec2 r=g+o*.86+.07-f;r=abs(vec2(r.x*ca+r.y*sa,(r.y*ca-r.x*sa)*1.6));float d=max(r.x+r.y*.22,r.y*1.2)*sz;if(d<a){b=a;a=d;id=gh(i+g+113.);}else if(d<b)b=d;}return vec3(id,b-a,a);}
vec3 rubCol(vec2 q,float dd,float k){vec2 qw=q+vec2(gn(q*3.7),gn(q*3.7+40.))*.03;float f1=smoothstep(34.,8.,dd)*smoothstep(.20,.07,rkP),f2=smoothstep(14.,3.,dd)*smoothstep(.06,.02,rkP),pile=gn(q*.9+5.)*.6+gn(q*.27)*.4;
 float tone=mix(1.,.74+.5*gn(q*1.9),smoothstep(150.,30.,dd))*mix(1.,.72+.56*gn(q*7.),f1),org=0.;
 vec3 A=cellv(qw*3.1);float th=.10+.34*A.x*smoothstep(.35,.65,pile),m=smoothstep(th+.025,th,A.z)*step(.22,A.x),sh=smoothstep(th+.20,th,A.z)*step(.22,A.x);
 if(uRQ>.5){vec3 B=cellv(qw*10.+9.);float t2=.24+.40*B.x,m2=smoothstep(t2+.05,t2,B.z),s2=smoothstep(t2+.22,t2,B.z);float gr=.68+.22*gn(q*17.+1.)+.24*gn(q*33.)*smoothstep(.03,.012,rkP)+.12*smoothstep(.012,.03,rkP)+.10;if(dd<7.&&rkP<.016){vec3 D=cellv(q*27.+3.);float md=smoothstep(.5,.4,D.z);gr*=mix(1.,.80+.42*D.x-.10*(1.-md),smoothstep(7.,3.,dd)*smoothstep(.016,.007,rkP));}tone*=mix(1.,mix(gr,(.72+.56*B.x)*(.88+.24*gn(q*47.)),m2)*(1.-.20*(s2-m2)),f2);rkH+=m2*(.008+.016*B.x)*f2*k*(1.-m);}else tone*=mix(1.,.62+.46*gn(q*13.)+.36*gn(q*29.+2.),smoothstep(12.,3.,dd)*smoothstep(.04,.015,rkP));
 float st=(.66+.62*fract(A.x*7.3))*(.86+.28*gn(q*21.));tone=mix(tone,st,m*f1)*(1.-.26*(sh-m)*f1);rkH+=m*(.05+.05*A.x)*f1*k;org=m*step(.7,fract(A.x*13.7))*f1;
 float wv=gn(q*.23)*.6+gn(q*.05+3.)*.4;vec3 c=mix(${c1},${c0},smoothstep(.25,.65,wv));c=mix(c,${c2},org*.6+.1);return c*tone*1.1;}
float gn(vec2 p){`)
  .replace('float cov=0.;',`{float dd=distance(vWP,cameraPosition);rkP=length(fwidth(vWP));vec3 N0=normalize(vWN);vec3 an=abs(N0);vec2 q=an.y>.5?vWP.xz:(an.x>an.z?vWP.zy:vWP.xy);float lum=dot(vColor,vec3(.333));
${mode==='rock'?`rkA=1.;float toe=smoothstep(.10,.18,1.-vColor.b/max(.001,vColor.r)),rb=max(smoothstep(.60,.80,an.y+(gn(vWP.xz*.6)-.5)*.3)*.9,toe*smoothstep(.45,.64,an.y));vec3 rc=vec3(0.);if(rb<.97){rc=rockCol(vWP,N0,dd);rkH*=1.-rb;}if(rb>0.)rc=mix(rc,rubCol(vWP.xz,dd,rb),min(1.,rb*1.03));diffuseColor.rgb=rc*mix(vColor,vColor.rrr,toe)*1.9;`
 :mode==='trail'?`rkA=smoothstep(${lo},${lo}+70.,vWP.y);if(rkA>0.)diffuseColor.rgb=mix(diffuseColor.rgb,rubCol(q*1.25,dd,.7)*(.55+.9*lum),rkA*.9);`
 :`rkA=smoothstep(${lo},${lo}+90.,vWP.y+(gn(vWP.xz*.03)-.5)*90.);if(rkA>0.){float st=smoothstep(.84,.70,an.y+(gn(vWP.xz*.07)-.5)*.22);float bare=smoothstep(.0,.05,vColor.r-vColor.g+.012);vec3 rc=vec3(0.);if(st<1.)rc=rubCol(q,dd,1.-st)*(1.-st);if(st>0.)rc+=rockCol(vWP,N0,dd)*st;diffuseColor.rgb=mix(diffuseColor.rgb,rc*(.62+.8*lum),rkA*mix(.35,1.,bare));}`}}
float cov=0.;`)
  // 裂縫與石塊邊緣的明暗（凹凸）
  .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
{vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition);float lx=length(sx),ly=length(sy),hx=clamp(dFdx(rkH),-.9*lx,.9*lx),hy=clamp(dFdy(rkH),-.9*ly,.9*ly);vec3 r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1);vec3 gr=sign(dt)*(hx*r1+hy*r2);vec3 pn=normalize(abs(dt)*normal-gr*rkA*uRQ);if(abs(dt)>1e-9)normal=normalize(mix(normal,pn,.85));}`);}
// 落石的材質：石面有層理和細紋
function stoneMat(){const m=new THREE.MeshLambertMaterial({vertexColors:true,flatShading:true});m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,WXU);
  sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vLP,vWP,vWN;').replace('#include <fog_vertex>','#include <fog_vertex>\nvec4 q4=vec4(transformed,1.);vec3 n4=objectNormal;\n#ifdef USE_INSTANCING\nq4=instanceMatrix*q4;n4=mat3(instanceMatrix)*n4;\n#endif\nvLP=vec3(dot(transformed.xz,vec2(1.)),transformed.y,0.);vWP=(modelMatrix*q4).xyz;vWN=normalize(n4);');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vLP,vWP,vWN;uniform float uSnow,uWet,uSnowLine;
float gh(vec2 p){p=mod(p,997.);vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float gn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(gh(i),gh(i+vec2(1,0)),f.x),mix(gh(i+vec2(0,1)),gh(i+vec2(1,1)),f.x),f.y);}`)
  .replace('#include <color_fragment>',`#include <color_fragment>
{float dd=distance(vWP,cameraPosition),k=smoothstep(26.,4.,dd);vec2 p=vWP.xz+vWP.y*vec2(.7,-.4);diffuseColor.rgb*=mix(1.,(.86+.28*gn(p*6.))*(.80+.40*gn(p*31.))*(.74+.52*gn(p*73.)),k)*(.84+.32*gn(p*3.1));
float cov=0.;if(uSnow>0.)cov=clamp(uSnow*1.35-.3+(gn(p*1.9)-.5)*.6,0.,1.)*smoothstep(.45,.8,vWN.y)*smoothstep(uSnowLine-140.,uSnowLine+60.,vWP.y);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.9,.93,.97),cov);diffuseColor.rgb*=1.-.3*uWet*(1.-cov);}`);};return m;}
'''
rep("function groundMat(opts,fine,scree,trail){",SHADER+"function groundMat(opts,fine,scree,trail,rock){")
rep("diffuseColor.rgb*=1.-0.3*uWet*(1.-cov);}`);};\n  return m;}","diffuseColor.rgb*=1.-0.3*uWet*(1.-cov);}`);if(R.crag)rockShader(sh,rock?'rock':trail?'trail':'ground');};\n  if(R.crag)m.extensions={derivatives:true};return m;}")

# 1b. 步道下切（trailCut.dips：[[里程, 往下幾公尺],...]）：20 公尺網格把岩溝抹平的地方，讓步道走回溝裡
rep("lvc[i]=a/k;}}\n  function segNear",r"""lvc[i]=a/k;}}
  if(CT.dips){const Q=CT.dips.map(q=>[kmToS(q[0]),q[1]]);for(let i=0;i<TR.length;i++){const z=TR[i].s;if(z<=Q[0][0]||z>=Q[Q.length-1][0])continue;let j=0;while(j<Q.length-2&&z>Q[j+1][0])j++;const u=(z-Q[j][0])/(Q[j+1][0]-Q[j][0]);lvc[i]-=Q[j][1]+(Q[j+1][1]-Q[j][1])*u;}}
  function segNear""")

# 2. 岩壁的地形：H 疊上階梯狀的岩層、扶壁與岩溝；步道淨空
CRAG=r'''
/* 裸岩壁（R.crag）：依原本坡面疊出階梯狀的傾斜岩層、突出的岩稜和岩溝。步道兩側留淨空，下坡側不高過路面 */
let cragAt=null,cragToe=null;
if(R.crag){const CG=R.crag,sst=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);},K=CG.k.map(q=>[kmToS(q[0]),q[1]]),RMAX=CG.reach||95,RN=CG.near||13,H1=H;
  // 最近的步道點：先找近的格子，40 公尺內就不必再往外找
  const NT=(x,n)=>{const a=nearestTrail(x,n,1);return a.i>=0&&a.d<=CELL?a:nearestTrail(x,n,3);};
  const wS=s=>{let i=0;while(i<K.length-2&&s>K[i+1][0])i++;const a=K[i],b=K[i+1],u=Math.max(0,Math.min(1,(s-a[0])/Math.max(1,b[0]-a[0])));return a[1]+(b[1]-a[1])*u;};
  let bx0=1e9,bx1=-1e9,bn0=1e9,bn1=-1e9;const SA=K[0][0];TR.forEach(p=>{if(p.s<SA)return;bx0=Math.min(bx0,p.x);bx1=Math.max(bx1,p.x);bn0=Math.min(bn0,p.n);bn1=Math.max(bn1,p.n);});bx0-=RMAX;bx1+=RMAX;bn0-=RMAX;bn1+=RMAX;
  // 步道下切的那段，開闊的一側（open：1 左、-1 右，往上走的方向）壓低，另一側才是岩壁
  const DP=((R.trailCut||{}).dips||[]).map(q=>[kmToS(q[0]),q[1]]),drop=z=>{if(!DP.length||z<=DP[0][0]||z>=DP[DP.length-1][0])return 0;let j=0;while(j<DP.length-2&&z>DP[j+1][0])j++;return DP[j][1]+(DP[j+1][1]-DP[j][1])*(z-DP[j][0])/(DP[j+1][0]-DP[j][0]);};
  const TE=TR[TR.length-1],rid=(x,y)=>1-Math.abs(2*snoise(x,y)-1);
  // 階梯：b 是沿岩層法線的座標，bl 讓每一塊岩石錯開
  const step=(b,T,sh)=>{const y=b/T,i=Math.floor(y),f=y-i;return(i+(f<sh?f/sh*0.2:0.2+(f-sh)/(1-sh)*0.8))*T;};
  let LH=NaN;const lvl=i=>TR[i].lv0!==undefined?TR[i].lv0:TR[i].h;
  // 坡度每 4 公尺算一次就夠
  const SM=new Map(),sv=(i,j)=>{const k=i*65536+j;let v=SM.get(k);if(v===undefined){const X=bx0+(i-1)*4,N=bn0+(j-1)*4;SM.set(k,v=Math.hypot(H1(X+3,N)-H1(X-3,N),H1(X,N+3)-H1(X,N-3))/6);}return v;};
  const slp=(x,n)=>{const u=(x-bx0)/4+1,v=(n-bn0)/4+1,i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;return(sv(i,j)*(1-a)+sv(i+1,j)*a)*(1-b)+(sv(i,j+1)*(1-a)+sv(i+1,j+1)*a)*b;};
  // 岩壁腳的落石堆（toe：[[里程, 寬幾公尺],...]）：上坡側先是約 36 度的碎石斜面，再過去才是岩壁
  const TO=(CG.toe||[]).map(q=>[kmToS(q[0]),q[1]]),toe=z=>{for(let j=0;j<TO.length-1;j++)if(z>=TO[j][0]&&z<TO[j+1][0])return TO[j][1]+(TO[j+1][1]-TO[j][1])*(z-TO[j][0])/(TO[j+1][0]-TO[j][0]);return 0;};
  const toeW=(z,d)=>{const W=toe(z);return W<0.3?0:Math.min(1,W/2)*(1-sst(W,W+4,d));};
  // 上一段或下一段步道就在旁邊時不挖，免得在兩段之間切出直立的土牆
  const toeF=(x,n,i,d)=>{let w=toeW(TR[i].s,d);if(w<=0)return 0;const l0=lvl(i);let m=9;for(let j=Math.max(0,i-60);j<=Math.min(TR.length-1,i+60);j+=2){const q=TR[j],e=Math.max(0,3-Math.abs(lvl(j)-l0))*2+(j===i?9:8*sst(0.6,0.92,Math.hypot(q.x-TR[i].x,q.n-TR[i].n)/(Math.abs(j-i)*STEP)));if(e>=4)continue;const v=Math.hypot(q.x-x,q.n-n)-d+e;if(v<m)m=v;}return w*sst(0.3,4,m);};
  cragToe=(x,n)=>{const z=nearestTrail(x,n,1);return z.i<0||z.d>16?0:toeF(x,n,z.i,z.d);};
  // 步道高度沿路內插，陡的地方才不會每兩公尺一階
  const lvi=(i,x,n)=>{const p=TR[i],a=TR[Math.max(0,i-1)],b=TR[Math.min(TR.length-1,i+1)],dx=b.x-a.x,dn=b.n-a.n,l=Math.hypot(dx,dn)||1,u=Math.max(-1,Math.min(1,((x-p.x)*dx+(n-p.n)*dn)/l/STEP));return u<0?lvl(i)+(lvl(Math.max(0,i-1))-lvl(i))*-u:lvl(i)+(lvl(Math.min(TR.length-1,i+1))-lvl(i))*u;};
  const f=(x,n)=>{if(x<bx0||x>bx1||n<bn0||n>bn1)return 0;const nt=NT(x,n);if(nt.i<0||nt.d>RMAX||nt.d<1.25)return 0;const p=TR[nt.i],d=nt.d;let w=wS(p.s);if(w<=0.01)return 0;
    const h0=LH=H1(x,n),sl=slp(x,n),LV=lvi(nt.i,x,n),dh=h0-LV,up=sst(0.2,2.2,dh),far=sst(9,19,d);
    // 山頂平台四周壓低，保留視野
    const sm=Math.hypot(x-TE.x,n-TE.n),ts=sst(7,26,sm);const out=1-sst(RMAX*0.72,RMAX,d),cl=sst(1.22,1.95,d);w*=out;
    const a=snoise(x*0.055+3,n*0.055),rb=rid(x*0.075+9,n*0.075+2),r2=rid(x*0.19+1,n*0.19+6);
    let up1=(CG.lift||3)*(0.45+1.1*a)*(1.35-Math.min(1,sl)*0.75)*sst(1.5,13,d)*(1-sst(16,50,d))*up;
    let rel=up1+(CG.rib||4)*Math.pow(rb,1.6)*sst(2.5,14,d)*(0.35+0.65*Math.min(1,sl))+1.3*r2*sst(2,7,d);
    rel*=0.25+0.75*ts;
    let h=h0+rel*w;const tw=dh>0.1?toeF(x,n,nt.i,d):0;if(tw>0)h+=(Math.min(h,LV+0.74*Math.max(0,d-1.3)+(snoise(x*0.5,n*0.5)-0.5)*0.7*sst(1.8,3.5,d))-h)*tw;
    // 岩層往東南傾，走向上每 2–3 公尺一道節理錯開
    const wp=(snoise(x*0.05,n*0.05)-0.5)*2.4+(snoise(x*0.21+5,n*0.21)-0.5)*0.8,dp=0.176*x-0.207*n+wp,str=0.77*x+0.64*n;
    const bb=h+dp,j1=Math.floor(str/2.3+snoise(x*0.3,n*0.3)*1.2),o1=vnoise(j1,Math.floor(bb/2.6))*0.5,j2=Math.floor(str/7+snoise(x*0.09,n*0.09)),o2=vnoise(j2+5,Math.floor(bb/9))*1.5;
    const T1=snoise(x*0.06+20,n*0.06)>0.5?1.15:1.9,t1=step(bb+o1,T1,0.7)-o1-dp,t2=step(bb+o2,5.2,0.62)-o2-dp;const k=w*Math.min(1,0.25+sl)*(1-sst(0.4,0.95,tw));
    h=h+((t1-h+T1*0.4)*(1-0.55*far)+(t2-h+1.9)*0.55*far)*k+(vnoise(x*3.1,n*2.7)-0.5)*0.26*w*(1+far);
    let ad=(h-h0)*cl;
    // 下坡側：六公尺內不高過路面
    if(dh<0.6&&d<14)ad=Math.min(ad,Math.max(0,-dh+0.12+Math.max(0,d-6)*0.35));
{const dq=drop(p.s);if(dq>0&&CG.open){const td=trailDir(p.s),sg=((x-p.x)*-td.n+(n-p.n)*td.x)*CG.open;if(sg>0){const lim=LV+0.15+(0.5+2.2*rb*snoise(x*0.4,n*0.4))*sst(2,5.5,d)-Math.max(0,d-9)*0.3,b=Math.min(1,dq/2.2)*sst(0,1.2,sg)*(1-sst(15,24,d));const c=Math.min(h0+Math.max(0,ad),lim)-h0;return Math.max(0,ad)*(1-b)+c*b;}}}
if(tw>0)return ad;
    if(CG.top)ad=Math.min(ad,Math.max(0,CG.top-h0-(sm<30?0.6:0)));return Math.max(0,ad);};
  cragAt=(x,n)=>{if(x<bx0||x>bx1||n<bn0||n>bn1)return 0;const nt=nearestTrail(x,n,1);return nt.i<0||nt.d>60?0:wS(TR[nt.i].s);};
  // 高度場先算在網格上（近 0.4 m、遠 2 m），H 用內插，畫面和腳下一致
  const G1=CG.cell||0.32,G2=CG.cellFar||2,GS=[G1,G2];
  const DM=GS.map(g=>[Math.ceil((bx1-bx0)/g)+6,Math.ceil((bn1-bn0)/g)+6]),AR=DM.map(d=>new Float32Array(d[0]*d[1]).fill(NaN)),HR=DM.map(d=>new Float32Array(d[0]*d[1]).fill(NaN));
  const gv=(q,i,j)=>{const w=DM[q][0];if(i<0||j<0||i>=w||j>=DM[q][1])return 0;const k=j*w+i;let v=AR[q][k];if(v!==v)AR[q][k]=v=f(bx0+i*GS[q],bn0+j*GS[q]);return v;};
  const hv=(q,i,j)=>{const w=DM[q][0];if(i<0||j<0||i>=w||j>=DM[q][1])return H1(bx0+i*GS[q],bn0+j*GS[q]);const k=j*w+i;let v=HR[q][k];if(v!==v){LH=NaN;const ad=gv(q,i,j);HR[q][k]=v=(LH===LH?LH:H1(bx0+i*GS[q],bn0+j*GS[q]))+ad;}return v;};
  // 每 2 公尺記一次離步道多遠，H 查表就好
  const ZM=new Uint8Array(DM[1][0]*DM[1][1]),ZD=new Float32Array(ZM.length);
  const zone=(i,j)=>{const k=j*DM[1][0]+i;let v=ZM[k];if(!v){const z=NT(bx0+(i+.5)*G2,bn0+(j+.5)*G2);ZD[k]=z.i<0?1e6:z.d;ZM[k]=v=z.i<0||z.d>RMAX||TR[z.i].s<SA-3?1:z.d<RN?2:3;}return v;};
  const zd=(x,n)=>{const i=Math.floor((x-bx0)/G2),j=Math.floor((n-bn0)/G2);if(i<0||j<0||i>=DM[1][0]||j>=DM[1][1])return 1e6;zone(i,j);return ZD[j*DM[1][0]+i];};
  const val=(x,n)=>{if(x<=bx0||x>=bx1-G2||n<=bn0||n>=bn1-G2)return H1(x,n);const z=zone(Math.floor((x-bx0)/G2),Math.floor((n-bn0)/G2));if(z===1)return H1(x,n);const q=z-2,g=GS[q],u=(x-bx0)/g,v=(n-bn0)/g,i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;
    return(hv(q,i,j)*(1-a)+hv(q,i+1,j)*a)*(1-b)+(hv(q,i,j+1)*(1-a)+hv(q,i+1,j+1)*a)*b;};
  H=val;
  const mat=groundMat({vertexColors:true,flatShading:true},1,false,false,true),tint=new THREE.Color(),t2=new THREE.Color();
  const mesh=(q,inR)=>{const g=GS[q],CH=q?48:19.2,nc=Math.round(CH/g),NX=Math.ceil((bx1-bx0)/g),NN=Math.ceil((bn1-bn0)/g);
    for(let ci=0;ci<NX;ci+=nc)for(let cj=0;cj<NN;cj+=nc){const pos=[],col=[],idx=[],id=new Map();
      {const mx=bx0+(ci+nc/2)*g,mn=bn0+(cj+nc/2)*g,z=NT(mx,mn);if(z.i<0||z.d>(q?RMAX:RN)+CH)continue;}
      const vid=(i,j)=>{const key=(i-ci)*1000+(j-cj);let v=id.get(key);if(v!==undefined)return v;const x=bx0+i*g,n=bn0+j*g,nt=NT(x,n);
        if(nt.i<0||!inR(nt.d)||TR[nt.i].s<SA){id.set(key,-1);return-1;}const h=hv(q,i,j);
        // 凹處變暗、突出的稜角變亮
        const m=2,av=k=>hv(q,i+k[0],j+k[1]),cv=h-(av([m,0])+av([-m,0])+av([0,m])+av([0,-m]))/4,ao=Math.max(0.5,Math.min(1.3,1+cv*(q?0.16:0.75)));
        v=pos.length/3;pos.push(x,h+0.02,-n);const big=snoise(x*0.03+2,n*0.03);const k=(0.45+0.1*big)*ao;const tw=q||toe(TR[nt.i].s)<0.3?0:toeF(x,n,nt.i,nt.d)*(H1(x,n)>lvl(nt.i)+0.1?1:0);col.push(k*1.02,k,k*(0.98-0.24*Math.max(0,Math.min(1,(tw-0.75)*5))));id.set(key,v);return v;};
      for(let i=ci;i<Math.min(NX-3,ci+nc);i++)for(let j=cj;j<Math.min(NN-3,cj+nc);j++){if(i<3||j<3)continue;{const z=zd(bx0+(i+.5)*g,bn0+(j+.5)*g);if(q?z<RN-6||z>RMAX+4:z>RN+3)continue;}if(gv(q,i,j)<0.01&&gv(q,i+1,j)<0.01&&gv(q,i,j+1)<0.01&&gv(q,i+1,j+1)<0.01){const z=NT(bx0+(i+.5)*g,bn0+(j+.5)*g);if(z.i<0||z.d<1.5)continue;}const a=vid(i,j),b=vid(i+1,j),c=vid(i,j+1),d=vid(i+1,j+1);if(a<0||b<0||c<0||d<0)continue;
        if(vnoise(i,j)<0.5)idx.push(a,b,d,a,d,c);else idx.push(a,b,c,b,d,c);}
      if(!idx.length)continue;const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));ge.setAttribute('color',new THREE.Float32BufferAttribute(col,3));ge.setIndex(idx);ge.computeVertexNormals();const ms=new THREE.Mesh(ge,mat);ms.name='crag';scene.add(ms);}};
  TR.forEach(p=>{p.lv0=p.h;});
  // 岩壁蓋住的地方，底下的粗網格往下沉，免得三角形穿出岩面
  {const low=(ms,d0,mg,dy)=>{const a=ms.geometry.attributes.position;for(let i=0;i<a.count;i++){const x=a.getX(i),n=-a.getZ(i);if(x<bx0||x>bx1||n<bn0||n>bn1)continue;const z=NT(x,n);if(z.i<0||z.d<d0||z.d>RMAX-32||TR[z.i].s<SA+mg)continue;a.setY(i,a.getY(i)-Math.min(dy,(z.d-d0)*1.2+0.25)-(z.d<26?drop(TR[z.i].s)*1.3+(toe(TR[z.i].s)>0.3&&z.d<15?8:0):0));}a.needsUpdate=true;};
    low(detMesh,8,45,5);scene.traverse(o=>{if(o.name==='cut')low(o,1.9,6,3);});}
  mesh(0,d=>d<RN+1);mesh(1,d=>d>RN-2.5);}
'''
rep("const farMesh=buildGrid(FAR,true);scene.add(farMesh);",CRAG+"const farMesh=buildGrid(FAR,true);scene.add(farMesh);")

# 3. 有稜角的落石
rep("// 大塊板岩：有稜角、表面平整的石塊",r'''// 落石：一頭寬一頭窄的岩塊，底面暗、頂面亮
function shardGeo(v){const g=new THREE.BoxGeometry(1,0.5,0.7,1,1,1),p=g.attributes.position,m=new Map(),col=[];seed=71+v*13;for(let i=0;i<p.count;i++){const k=[p.getX(i),p.getY(i),p.getZ(i)].map(q=>q.toFixed(2)).join();if(!m.has(k)){const t=p.getY(i)>0;m.set(k,[p.getX(i)*(t?0.45+rnd()*0.5:0.85+rnd()*0.4)+(rnd()-0.5)*0.2,p.getY(i)*(0.55+rnd()*0.95),p.getZ(i)*(t?0.4+rnd()*0.55:0.85+rnd()*0.4)+(rnd()-0.5)*0.2]);}const q=m.get(k);p.setXYZ(i,q[0],q[1],q[2]);const c=q[1]>0?1:0.62;col.push(c,c,c);}
  g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));return rockG(mergeGeos([[g,C(0xffffff)]]));}
// 岩簷：從岩壁突出來的層狀岩板，下緣暗
function eaveGeo(v){seed=83+v*17;const list=[];let y=0;for(let k=0;k<2;k++){const hh=0.42+rnd()*0.3,g=new THREE.BoxGeometry(1,hh,1,3,1,1),p=g.attributes.position,col=[],m=new Map();for(let i=0;i<p.count;i++){const key=[p.getX(i),p.getY(i),p.getZ(i)].map(q=>q.toFixed(2)).join();if(!m.has(key))m.set(key,[(rnd()-0.5)*0.22,(rnd()-0.5)*0.12,(rnd()-0.5)*0.34]);const j=m.get(key),t=p.getY(i)>0;p.setXYZ(i,p.getX(i)*(1-k*0.22)+j[0],p.getY(i)+y+j[1],p.getZ(i)*(1-k*0.15)+j[2]-k*0.12);const c=t?1.15:0.52;col.push(c,c,c);}
    g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));list.push([g,C(0xffffff)]);y+=hh*0.95;}return mergeGeos(list);}
// 大塊板岩：有稜角、表面平整的石塊''')
rep("  if(ECO.trees)buildEcoExtra(count,{scatter,nearTrail,mat,mat2,m,q,sc,ps,eu,c,cc:new THREE.Color(),qmul,lenK:Math.min(1.6,TLEN/4000),HW:TW});\n}",r'''  if(ECO.trees)buildEcoExtra(count,{scatter,nearTrail,mat,mat2,m,q,sc,ps,eu,c,cc:new THREE.Color(),qmul,lenK:Math.min(1.6,TLEN/4000),HW:TW});
  // R.talus：[{k:[起,迄], n:每公尺幾塊, s:[最小,最大], off:[離路邊,最遠], col:[...], on:路面上的比例}]
  const sMat=R.talus?stoneMat():null,rMat=R.crag?groundMat({vertexColors:true,flatShading:true},1,false,false,true):null;
  if(R.crag&&R.crag.eaves){const [k0,k1,nn,l0,l1]=R.crag.eaves,s0=kmToS(k0),s1=kmToS(k1);for(let v=0;v<3;v++)scatter((g=>{g.userData.far=170;return g;})(eaveGeo(v)),rMat,(s1-s0)*nn/3*Math.max(0.7,qmul),()=>{const s=s0+rnd()*(s1-s0),p=trailAt(s),d=trailDir(s),sd=rnd()<0.8?upSide(s):-upSide(s),r=1.7+Math.pow(rnd(),1.5)*15,x=p.x-d.n*r*sd,n=p.n+d.x*r*sd,nt=nearestTrail(x,n,1);
    const e=0.7,gx=(H(x+e,n)-H(x-e,n))/(2*e),gn=(H(x,n+e)-H(x,n-e))/(2*e),sl=Math.hypot(gx,gn);const flat=R.crag.flatFrom&&s>kmToS(R.crag.flatFrom)&&nt.d>2.4;if(cragToe(x,n)>0.55)return false;if(sl<(flat?0.1:0.75)||rnd()>cragAt(x,n)*1.2||cleared(x,n))return false;
    const L=(l0+Math.pow(rnd(),1.6)*(l1-l0)*(r<4?0.6:1))*(flat?0.7:1),dp=L*(0.35+rnd()*0.3),th=0.3+rnd()*0.55*Math.min(1.6,L/1.6);{const l2=Math.max(0.01,sl),ax=-gn/l2*L*0.55,an=gx/l2*L*0.55;if(nearestTrail(x+ax,n+an,1).d<TW+0.45||nearestTrail(x-ax,n-an,1).d<TW+0.45)return false;}if(nt.d<TW+0.55+dp*0.6||(nt.d<TW+0.7+L*0.55&&sl<1.1))return false;
    // 長邊沿等高線，後半埋進岩壁
    const y=H(x,n);sc.set(L,th,dp);ps.set(x,y-th*0.25,-n);const yaw=Math.atan2(gx,-gn);eu.set(0.05+(rnd()-0.5)*0.18,yaw+(rnd()-0.5)*0.45,(rnd()-0.5)*0.16,'YXZ');q.setFromEuler(eu);eu.order='XYZ';
    const b=0.46+rnd()*0.18;c.setRGB(b*1.02,b,b*0.98);return true;});}
  for(const [ti,w] of (R.talus||[]).entries()){const s0=kmToS(w.k[0]),s1=kmToS(w.k[1]);for(let v=0;v<3;v++)scatter((g=>{if(w.far)g.userData.cell=26;if(w.far)g.userData.far=w.far*Math.min(1,0.45+0.6*qmul);return g;})(shardGeo(ti*3+v)),w.far||!rMat?sMat:rMat,(s1-s0)*w.n*qmul/3,()=>{const s=s0+rnd()*(s1-s0),p=trailAt(s),d=trailDir(s),on=rnd()<(w.on||0),sd=w.up!=null?(rnd()<w.up?1:-1)*upSide(s):rnd()<0.5?-1:1,r=on?rnd()*(TW+0.1):TW+w.off[0]+Math.pow(rnd(),w.pow||1.8)*(w.off[1]-w.off[0]);
      const x=p.x-d.n*r*sd,n=p.n+d.x*r*sd,nt=nearestTrail(x,n,1);let z=w.s[0]+Math.pow(rnd(),w.sp||3.2)*(w.s[1]-w.s[0]);if(on)z=Math.min(z*0.6,0.17);else if(nt.d<TW+0.12+z*0.95)return false;if(cleared(x,n))return false;
      if(!on){if(slopeAt(x,n)>2.1)return false;if(w.up!=null){const e=0.6;if(Math.hypot(H(x+e,n)-H(x-e,n),H(x,n+e)-H(x,n-e))/(2*e)>(w.sl||1.25))return false;}}const fl=0.45+rnd()*0.6;sc.set(z*(0.9+rnd()*0.7),z*fl,z*(0.8+rnd()*0.5));ps.set(x,on?trailLevel(s)+0.01:H(x,n)+0.04*z,-n);q.setFromEuler(eu.set((rnd()-0.5)*(on?0.2:0.7),rnd()*6.28,(rnd()-0.5)*(on?0.2:0.7)));
      if(w.far||!rMat)c.setHex(w.col[Math.floor(rnd()*w.col.length)]);else c.setRGB(0.54,0.52,0.5);const b=0.8+rnd()*0.4;c.r*=b;c.g*=b;c.b*=b;return true;});}
}''')
# 4. 岩壁上不長成片圓柏；舊的平板石片讓出位置
rep("const h=H(x,n);if(h<3300||h>3880||nearestTrail(x,n,1).d<1.4","const h=H(x,n);if(cragAt&&rnd()<cragAt(x,n)*1.3)return false;if(h<3300||h>3880||nearestTrail(x,n,1).d<1.4")
rep("    if(h<3380||h>3900||cleared(x,n)||slopeAt(x,n)>2.2)return false;","    if(cragAt&&rnd()<cragAt(x,n)*1.3)return false;if(h<3380||h>3900||cleared(x,n)||slopeAt(x,n)>2.2)return false;")
rep("    if(h<3350||cleared(x,n))return false;const s=(near?0.5:0.8)","    if(h<3350||cleared(x,n)||(cragAt&&rnd()<cragAt(x,n)*2))return false;const s=(near?0.5:0.8)")
rep("if(h<3350||cleared(x,n)||nearestTrail(x,n,1).d<TW+TSK+0.2)return false;","if(h<3350||cleared(x,n)||(cragAt&&rnd()<cragAt(x,n)*2)||nearestTrail(x,n,1).d<TW+TSK+0.2)return false;")
rep("const h=H(x,n);if(cleared(x,n))return false;if(h<3200&&rnd()<0.75)return false;","const h=H(x,n);if(cleared(x,n)||(cragAt&&rnd()<cragAt(x,n)*2))return false;if(h<3200&&rnd()<0.75)return false;")
rep("    if(h<3780||nearestTrail(x,n,1).d<3.2||cleared(x,n))return false;const s=0.5+rnd()*rnd()*1.6;","    if(h<3780||nearestTrail(x,n,1).d<3.2||cleared(x,n)||(cragAt&&rnd()<cragAt(x,n)*2))return false;const s=0.5+rnd()*rnd()*1.6;")
rep("const nt=nearestTrail(x,n,1);if(nt.i<0||nt.d>TW*0.95)return false;\n    const s=0.14+rnd()*rnd()*0.4;","const nt=nearestTrail(x,n,1);if(nt.i<0||nt.d>TW*0.95||(cragAt&&cragAt(x,n)>0.15))return false;\n    const s=0.14+rnd()*rnd()*0.4;")
# 4b. 落石用小格子分區，遠的才不用畫
rep("(geo.userData.lo?60:150)","(geo.userData.cell||(geo.userData.lo?60:150))")
# 5. 省電：岩石細節著色簡化
rep("curQ=S.quality;buildForest(","curQ=S.quality;if(R.crag)CRAGU.uRQ.value=S.quality==='low'?0:1;buildForest(")
open(p,'w',encoding='utf8').write(s)
