#!/usr/bin/env python3
# 2026-12-29 富士山：七合目熔岩岩場改成手腳並用的岩坡（路面本身就是一塊塊岩石）、山頂火山口改成陡直的斷崖和殘雪。只有富士山用到
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 1. 岩場（R.lava 重寫）：大小兩層不規則岩塊，每塊高低、傾斜不同，塊與塊之間是裂縫；over:1 的路段連路面都是岩塊
i=s.index("let lavaAt=null;if(R.lava){");j=s.index("function kmToS(k){",i)
s=s[:i]+"""let lavaAt=null,lavaOver=null,lavaZone=null;const LVM=[];if(R.lava){const LV=R.lava.map(b=>({s0:kmToS(b.k[0]),s1:kmToS(b.k[1]),b})),H1=H,rid=(x,y)=>1-Math.abs(2*snoise(x,y)-1);
  const NR=new Set();TR.forEach(p=>{for(const l of LV)if(p.s>=l.s0&&p.s<=l.s1)for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)NR.add((Math.floor(p.x/8)+a)*65536+Math.floor(p.n/8)+b);});
  // 某一點的岩場強度：LA 強度、LT 離路多近（1 在路上）、LL 哪一段
  let LA=0,LT=0,LL=null,LD=0;const amt=(x,n)=>{LA=0;if(!NR.has(Math.floor(x/8)*65536+Math.floor(n/8)))return 0;const nt=nearestTrail(x,n,1);if(nt.i<0)return 0;const q=TR[nt.i].s,d=LD=nt.d;if(d>18)return 0;for(const l of LV){const b=l.b;if(q<l.s0||q>l.s1||d>b.w)continue;const hw=b.over?0:(b.hw||1.1);const a=sst01(l.s0,l.s0+12,q)*(1-sst01(l.s1-12,l.s1,q))*(b.over?1:sst01(hw,hw+1.6,d))*(d<b.w*0.62-1.5?1:1-sst01(b.w*0.62,b.w,d+(snoise(x*0.2,n*0.2)-0.5)*3));if(a>LA){LA=a;LL=b;LT=b.over?1-sst01(1.1,3.2,d):0;}}
    if(LA<=0.01)return LA=0;for(const Y of YAMA)if(Math.abs(x-Y.cx)<30&&Math.abs(n-Y.cn)<30)LA*=sst01(0.3,3.5,Y.sd(x,n));return LA;};
  // 不規則格子：最近的格心 VX,VN、到邊界多遠 VE、亂數 VR
  let VX=0,VN=0,VE=0,VR=0,VI=0,VJ=0;const hs=(a,b,k)=>{let h=Math.imul(a,374761393)+Math.imul(b,668265263)+Math.imul(k,1274126177)|0;h=Math.imul(h^h>>>13,1103515245);h^=h>>>16;return (h>>>0)/4294967296;};const vor=(u,v,c,k)=>{const a=u/c,b=v/c,i=Math.floor(a),j=Math.floor(b);let d1=9,d2=9;for(let p=i-1;p<=i+1;p++)for(let q=j-1;q<=j+1;q++){const cx=p+0.12+hs(p,q,k)*0.76,cn=q+0.12+hs(p,q,k+31)*0.76,d=(cx-a)*(cx-a)+(cn-b)*(cn-b);if(d<d1){d2=d1;d1=d;VX=cx*c;VN=cn*c;VI=p;VJ=q;}else if(d<d2)d2=d;}VE=Math.sqrt(d2)-Math.sqrt(d1);VR=hs(VI,VJ,k+57);return Math.sqrt(d1);};
  const HC=new Map(),hc=(k,x,n)=>{let v=HC.get(k);if(v===undefined)HC.set(k,v=H1(x,n));return v;};
  let GR=0,AO=1;const rock=(x,n,h1,fine)=>{const t=LT,b=LL,A=(b.amp||1)*(1-t)+(b.on||0.42)*t,C=b.cell||1.3,w1=(snoise(x*0.6,n*0.6)-0.5)*0.9,w2=(snoise(x*0.6+8,n*0.6)-0.5)*0.9;
    const d1=vor(x+w1,n+w2,C,3),x0=VX-w1,n0=VN-w2,r=VR,e=VE,tx=hs(VI,VJ,77)-0.5,tn=hs(VI,VJ,78)-0.5,h0=hc(VI*65536+VJ,VX,VN),st=b.step==null?0.75:b.step;
    // 岩塊頂面比坡面平：一塊一階
    let h=h0*st+h1*(1-st)+(r-0.42)*A+(tx*(x-x0)+tn*(n-n0))*(0.35+0.45*(1-t))-d1*d1*0.20*A;const cr=1-sst01(0,0.24,e);h-=cr*A*0.42;GR=Math.max(cr*0.75*sst01(0.35,0.7,snoise(x*0.31+4,n*0.31)),r<0.2?0.95:0);if(r<0.2)h+=(h1-A*0.28-h)*0.75;
    if(t<1){const rg=rid(x*0.13+3,n*0.13);h+=(rg*rg*1.15-0.3)*(1-t)*(b.amp||1);}AO=1-0.42*cr+0.12*(r-0.5);
    if(fine){vor(x+w2*0.7,n+w1*0.7,C*0.36,9);const c2=1-sst01(0,0.3,VE);h+=((VR-0.5)*0.20-c2*0.075)*(1-GR*0.7)+(vnoise(x*7.1,n*6.3)-0.5)*0.045;AO*=(1-0.26*c2)*(0.88+0.24*VR);}return Math.max(h,h1-0.55);};
  lavaAt=(x,n)=>{const a=amt(x,n);if(a<=0)return 0;const h1=H1(x,n);return a*(rock(x,n,h1,false)-h1);};
  // 腳踩的高度取附近幾點平均，走起來一階一階但不會卡住
  H=(x,n)=>{const h1=H1(x,n),a=amt(x,n);if(a<=0)return h1;const q=0.34;let m=0;for(const [u,v] of [[0,0],[q,0],[-q,0],[0,q],[0,-q]])m+=rock(x+u,n+v,u||v?H1(x+u,n+v):h1,false);return h1+a*(m/5-h1);};
  const OV=TR.map(p=>{let v=0;for(const l of LV)if(l.b.over)v=Math.max(v,sst01(l.s0+3,l.s0+11,p.s)*(1-sst01(l.s1-11,l.s1-3,p.s)));for(const Y of YAMA)v*=sst01(0.6,3.2,Y.sd(p.x,p.n));return v;});lavaOver=i=>OV[i];const OZ=TR.map(p=>LV.some(l=>p.s>l.s0-8&&p.s<l.s1+8));lavaZone=i=>OZ[i];
  const mt=groundMat({vertexColors:true,flatShading:true},1,false,false,'lava'),c=new THREE.Color(),c1=new THREE.Color();
  // 路上和路邊用細格子，再外面用粗格子
  for(const [g,CH,dA,dB,dy] of [[0.19,130,-1,3.3,0],[0.46,72,3.0,99,-0.04]]){const cells=new Set(),RR=Math.min(dB,Math.max(...LV.map(l=>l.b.w)))+1;TR.forEach(p=>{for(const l of LV)if(p.s>=l.s0&&p.s<=l.s1)for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)cells.add(Math.floor((p.x+a*RR)/(g*CH))+','+Math.floor((p.n+b*RR)/(g*CH)));});
    for(const key of cells){const [ci,cj]=key.split(',').map(Number),pos=[],col=[],gr=[],idx=[],W=CH+1,A=new Float32Array(W*W),AT=new Float32Array(W*W),AL=[],SK=8,ok=new Int32Array(W*W).fill(-1);let any=false;
      for(let J=0;J<W;J+=SK)for(let I=0;I<W;I+=SK){const mx=(ci*CH+I+SK/2)*g,mn=(cj*CH+J+SK/2)*g,q=nearestTrail(mx,mn,2),rd=SK*g*0.75;if(q.i<0||q.d-rd>Math.min(dB,RR)||q.d+rd<dA)continue;
        for(let j=J;j<Math.min(W,J+SK);j++)for(let i=I;i<Math.min(W,I+SK);i++){let v=amt((ci*CH+i)*g,(cj*CH+j)*g);if(v>0&&(LD<dA||LD>dB))v=0;const k=j*W+i;A[k]=v;AT[k]=LT;AL[k]=LL;if(v>0.02)any=true;}}if(!any)continue;
      const vid=(i,j)=>{const k=j*W+i;if(ok[k]>=0)return ok[k];const I=ci*CH+i,J=cj*CH+j,x=I*g+(hs(I,J,1)-0.5)*g*0.5,n=J*g+(hs(I,J,2)-0.5)*g*0.5,h1=H1(x,n);let a=A[k];if(a>0){LT=AT[k];LL=AL[k];}else a=amt(x,n);let y=h1-0.12,ao=1;GR=1;if(a>0){y=h1+a*(rock(x,n,h1,dA<0)-h1)-(a<0.05?0.12:0)+dy;ao=AO;}
        const b=LL||LV[0].b;c.setHex(b.col[0]).lerp(c1.setHex(b.col[1]),sst01(0.42,0.72,snoise(x*0.07,n*0.07)*0.7+snoise(x*0.5,n*0.5)*0.3)).multiplyScalar(ao);pos.push(x,y,-n);col.push(c.r,c.g,c.b);gr.push(GR);return ok[k]=pos.length/3-1;};
      for(let j=0;j<CH;j++)for(let i=0;i<CH;i++){const k=j*W+i;if(Math.max(A[k],A[k+1],A[k+W],A[k+W+1])<0.02)continue;const a=vid(i,j),b=vid(i+1,j),d=vid(i,j+1),e=vid(i+1,j+1);if(hs(i,j,ci)<0.5)idx.push(a,b,e,a,e,d);else idx.push(a,b,d,b,e,d);}
      if(!idx.length)continue;const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));ge.setAttribute('color',new THREE.Float32BufferAttribute(col,3));ge.setAttribute('gr',new THREE.Float32BufferAttribute(gr,1));ge.setIndex(idx);ge.computeVertexNormals();const ms=new THREE.Mesh(ge,mt);ms.name='lava';scene.add(ms);LVM.push({x:(ci+0.5)*g*CH,z:-(cj+0.5)*g*CH,near:0,far:dA<0?420:1100,im:ms});}}
  // 岩塊底下的坡面往下沉，不會從裂縫穿出來
  scene.traverse(o=>{if(o.name!=='cut')return;const a=o.geometry.attributes.position;for(let i=0;i<a.count;i++){const v=amt(a.getX(i),-a.getZ(i));if(v>0.15)a.setY(i,a.getY(i)-1.0*sst01(0.15,0.9,v));}a.needsUpdate=true;});}
"""+s[j:]
# 岩石的材質：粗糙多孔、暗裂縫、凹處積碎礫
rep("if(trail==='lane'){","if(rock==='lava'){sh.vertexShader=sh.vertexShader.replace('varying vec3 vWP;','attribute float gr;varying float vGr;varying vec3 vWP;').replace('vWP=(modelMatrix','vGr=gr;vWP=(modelMatrix');sh.fragmentShader=sh.fragmentShader.replace('varying vec3 vWP;','varying float vGr;varying vec3 vWP;');}if(trail==='lane'){")
rep("rockShader(sh,rock?'rock':trail?'trail':'ground')","rockShader(sh,rock==='lava'?'lava':rock?'rock':trail?'trail':'ground')")
rep("${mode==='rock'?`rkA=1.;float toe=","${mode==='lava'?`rkA=1.;float gq=smoothstep(.35,.75,vGr+(gn(vWP.xz*2.7)-.5)*.6)*smoothstep(.45,.75,an.y);q=an.y>.62?vWP.xz:an.x>an.z?vWP.zy+7.:vWP.xy+13.;vec3 rc=lavCol(vWP,q,dd)*vColor;if(gq>0.){float kh=rkH;rc=mix(rc,rubCol(vWP.xz,dd,1.)*vColor*vec3(1.45,1.28,1.16),gq);rkH=mix(kh,rkH,gq);}diffuseColor.rgb=rc;`\n :mode==='rock'?`rkA=1.;float toe=")
rep("vec3 rubCol(vec2 q,float dd,float k){","""${R.lava?`vec3 lavCol(vec3 P,vec2 q,float dd){float f1=smoothstep(34.,8.,dd),f2=smoothstep(12.,2.5,dd);float n0=gn(q*.7),n1=gn(q*2.3+n0*2.),n2=gn(q*6.1+n1*1.4+3.),n3=gn(q*15.+n2*1.5),n4=gn(q*41.+n3);
 // 流紋般的皺褶、氣孔
 float wr=1.-abs(2.*gn(vec2(q.x*2.1+n1*1.6,q.y*5.2+n0*3.)+20.)-1.),pit=smoothstep(.60,.85,gn(q*58.+n3*3.+7.))*f2;
 float tone=mix(1.,.80+.40*n1,mix(.6,1.,f1))*mix(1.,.80+.40*n2,f1)*mix(1.,.74+.52*n3,f1)*mix(1.,.74+.52*n4,f2)*(1.-.20*pit)*mix(1.,.90+.18*wr,f1);
 rkH+=(n2*.040+wr*.020)*f1+(n3*.020+n4*.008-pit*.010)*f2;
 vec3 c=mix(vec3(.66,.585,.52),vec3(.86,.79,.715),smoothstep(.25,.8,n1*.55+n0*.45));c=mix(c,vec3(.78,.53,.42),smoothstep(.56,.80,gn(q*.45+11.)*.7+n2*.3)*.5);return c*tone*1.12;}`:''}
vec3 rubCol(vec2 q,float dd,float k){""")
# 2. 路面：岩場的路段不鋪平的碎石路，踩在岩塊上，走慢一點
rep("function trailLevel(s){","if(lavaOver)TR.forEach((p,i)=>{const v=p.ov=lavaOver(i);if(v>0)p.lv+=(H(p.x,p.n)-p.lv)*v;});\nfunction trailLevel(s){")
rep("if(i>0&&!(p.shore>0.4)){","if(i>0&&!(p.shore>0.4)&&!(p.ov>0.7)){")
rep("  const h0=H(S.x,S.n);\n  if(S.auto)","  const lvQ=lavaOver?nearestTrail(S.x,S.n,1):null,lvO=lvQ&&lvQ.i>=0&&lvQ.d<3?lavaOver(lvQ.i):0,lvZ=lvQ&&lvQ.i>=0&&lvQ.d<19&&lavaZone(lvQ.i);if(lvO>0)spd*=1-0.3*lvO;\n  const h0=H(S.x,S.n);\n  if(S.auto)")
rep("  const h=S.auto?trailLevel(S.s):groundH(S.x,S.n),bob=","  const hT=lvO>0.5?H(S.x,S.n):S.auto?trailLevel(S.s):groundH(S.x,S.n),h=LVH=lvZ&&LVH!=null&&Math.abs(LVH-hT)<2.5?LVH+(hT-LVH)*Math.min(1,dt*7):hT,bob=")
rep("const g=(H(nx,nn)-h0)/(spd*dt+1e-6);if(g>1.4){","const qg=0.6/(spd*dt+1e-6),g=lvZ?(H(S.x+(nx-S.x)*qg,S.n+(nn-S.n)*qg)-h0)/0.6:(H(nx,nn)-h0)/(spd*dt+1e-6);if(g>(lvZ?2.6:1.4)){")
rep("const fwd=new THREE.Vector3();\nfunction step(dt){","let LVH=null;const fwd=new THREE.Vector3();\nfunction step(dt){")
# 3. 火山口：從火口緣直落的斷崖、中段岩壁、崖腳碎石坡。粗網格的高度一起改，細網格只鋪在崖壁
i=s.index("if(R.craterCliff){");j=s.index("for(const b of (R.bare||[])){const P=polyXN(b.poly);b.f=",i)
s=s[:i]+"""if(R.craterCliff){const b=R.craterCliff,c=polyXN([b.c])[0],Hb=H,N=360,RT=new Float32Array(N),PK=b.peak?polyXN([b.peak])[0]:null,pa=PK?Math.atan2(PK[1]-c[1],PK[0]-c[0]):0,pk=th=>PK?sst01(0.80,0.95,Math.cos(th-pa)):0,D0=DET.a.slice(),raw=(x,n)=>{const a=DET.a;DET.a=D0;const h=gridH(DET,x,n);DET.a=a;return h;};
  // 每個方位找火口緣：由內往外第一次高過 lip 的地方，離步道至少 keep 公尺
  for(let k=0;k<N;k++){const a=k/N*6.28318,u=Math.cos(a),v=Math.sin(a);let r=60;for(;r<b.r;r+=2){const x=c[0]+u*r,n=c[1]+v*r;if(raw(x,n)>=b.lip+pk(a)*(b.up||0))break;const nt=nearestTrail(x,n,2);if(nt.i>=0&&nt.d<(b.keep||34))break;}RT[k]=r;}
  for(let it=0;it<3;it++){const q=RT.slice();for(let k=0;k<N;k++)RT[k]=(q[(k+N-2)%N]+q[(k+N-1)%N]*2+q[k]*2+q[(k+1)%N]*2+q[(k+2)%N])/8;}
  const rim=(th)=>{const f=((th/6.28318)%1+1)%1*N,i=Math.floor(f)%N,u=f-Math.floor(f);return RT[i]*(1-u)+RT[(i+1)%N]*u;};let CD=0;
  // 崖緣有凹有凸：大的岩稜和小的缺口
  const edge=(x,n)=>{const dx=x-c[0],dn=n-c[1],r=Math.hypot(dx,dn),th=Math.atan2(dn,dx),rr=rim(th),q=1-sst01(4,34,rr-r-8),w=(1-Math.abs(2*snoise(th*7+9,2.3)-1))*15+((snoise(th*26,5.1)-0.5)*9+(snoise(th*41+n*0.02,8.7)-0.5)*3.5)*q+(snoise(x*0.03+7,n*0.03)-0.5)*14*(1-q);return CD=rr-w-r;};
  const cut=(x,n,h)=>{const d=edge(x,n);if(d<=0)return h;const th=Math.atan2(n-c[1],x-c[0]),rr=rim(th),hr=raw(c[0]+Math.cos(th)*rr,c[1]+Math.sin(th)*rr),P=pk(th),v1=(20+snoise(th*9+3,1.1)*24)*(1-0.75*P),g=(1-Math.abs(2*snoise(th*15+4+snoise(x*0.02,n*0.02)*2.2,d*0.03)-1))*sst01(0.25,0.6,snoise(th*5+20,d*0.02)),nz=(snoise(x*0.06,n*0.06)-0.5);
    // 直崖 → 窄階 → 陡壁（一階一階）→ 碎石坡
    let f=d<5?v1*sst01(0,5,d):d<11?v1+(d-5)*0.45:v1+2.7+(d-11)*(1.75-0.8*P);f+=g*8*sst01(9,24,d)+nz*13*sst01(8,20,d)+(snoise(x*0.17,n*0.17)-0.5)*4*sst01(4,12,d);{const T=13,y=f/T+snoise(x*0.03,n*0.03)*1.6,i=Math.floor(y),q=y-i;f+=((i+(q<0.45?q*0.35:0.1575+(q-0.45)*1.5318))-y)*T*0.8*sst01(11,20,d);}
    const foot=b.floor+0.62*Math.max(0,92-d)+nz*3+g*3*sst01(20,60,d);return Math.min(h,Math.max(hr-f,foot));};
  {const a=DET.a,W=DET.w,i0=Math.max(1,Math.floor((c[0]-b.r-DET.x0)/DET.dx)),i1=Math.ceil((c[0]+b.r-DET.x0)/DET.dx),j0=Math.max(1,Math.floor((c[1]-b.r-DET.n0)/DET.dx)),j1=Math.ceil((c[1]+b.r-DET.n0)/DET.dx),nw=[];for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const x=DET.x0+i*DET.dx,n=DET.n0+j*DET.dx;if(Math.hypot(x-c[0],n-c[1])<b.r)nw.push([j*W+i,cut(x,n,D0[j*W+i])]);}for(const [k,v] of nw)a[k]=v;}
  const IN=112;H=(x,n)=>{const q=Math.hypot(x-c[0],n-c[1]);if(q>=b.r+30)return Hb(x,n);const d=edge(x,n);if(d>IN)return Hb(x,n);const h=raw(x,n);return d<=0?h:cut(x,n,h);};
  BASINS.push({flat:1,sd:(x,n)=>{const d=edge(x,n);return Math.max(-14-d,d-IN+16);},L:0,bx:[c[0]-b.r-20,c[0]+b.r+20,c[1]-b.r-20,c[1]+b.r+20],b:{},e:0,b2:0,hit:()=>false,cx:c[0],cn:c[1]});}
"""+s[j:]
# 4. 岩壁顏色：上緣暗灰直節理帶、黃褐斑駁的岩壁、殘雪；只看陡不陡，不再是一圈圈條紋
i=s.index("  return `{vec2 cz=vec2(");j=s.index("})();\nconst FTOP=",i)
s=s[:i]+"""  return `{vec2 cz=vec2(${x.toFixed(1)},${z.toFixed(1)});float cq=distance(p,cz),cw=(1.-smoothstep(${(k.r*0.94).toFixed(1)},${(k.r*1.04).toFixed(1)},cq));vec3 cn=normalize(vWN);vec2 dr=normalize(p-cz);cw*=smoothstep(.0,.22,dot(cn.xz,-dr)+smoothstep(3650.,3620.,vWP.y));float ny=cn.y,st=smoothstep(.88,.70,ny);cw*=max(st*smoothstep(3790.,3760.,vWP.y),smoothstep(3662.,3632.,vWP.y)*.85);if(cw>0.){float th=atan(p.y-cz.y,p.x-cz.x)*230.,y=vWP.y;float g1=gn(p*.021+5.),g2=gn(vec2(th*.09,y*.05)),g3=gn(vec2(th*(.16+.10*g1)+g2*2.4,y*.045+3.)),g4=gn(vec2(th*.55+g3*3.,y*.13+g1*3.)),g5=gn(vec2(th*.5,y*1.1+g2*5.));
  vec3 cc=mix(vec3(.36,.30,.24),vec3(.58,.495,.385),smoothstep(.25,.72,g1*.55+g2*.45));cc=mix(cc,vec3(.47,.35,.21),smoothstep(.60,.80,g2*.6+gn(p*.05+9.)*.4)*.5);cc=mix(cc,vec3(.36,.18,.125),smoothstep(.66,.82,gn(vec2(th*.05,y*.045+30.)))*.6);
  float g6=gn(vec2(th*3.1+g4*2.,y*.9)),g7=gn(vec2(p.x+p.y,y)*1.7);cc*=(.78+.44*g3)*(.82+.36*g4)*(.88+.24*g5)*(.84+.32*g6)*(.86+.28*g7);
  // 火口緣正下方的暗色直節理
  float band=smoothstep(3652.,3664.,y+(g1-.5)*20.)*smoothstep(3699.,3688.,y)*smoothstep(.72,.45,ny);vec3 dk=mix(vec3(.225,.185,.155),vec3(.42,.35,.27),smoothstep(.45,.85,g3*.5+g4*.5))*(.65+.7*g4);cc=mix(cc,dk,band*(.55+.4*smoothstep(.3,.6,g1)));
  // 崖腳和火口底：灰褐碎石
  float fl=smoothstep(.74,.86,ny);cc=mix(cc,mix(vec3(.31,.25,.205),vec3(.44,.36,.285),g1)*(.75+.5*gn(p*.31))*(.8+.4*gn(p*1.3)),fl);
  diffuseColor.rgb=mix(diffuseColor.rgb,cc,cw*.94);rkA*=1.-cw;
  // 殘雪：背陽的西南側岩壁，順著溝槽往下拖
  float sh=smoothstep(.1,.75,dot(dr,vec2(-.80,.60)));float sn=smoothstep(.55,.62,gn(vec2(th*.045+y*.014,y*.019+2.))*.70+gn(p*.06)*.30+sh*.06)*sh*smoothstep(3772.,3750.,y)*smoothstep(3546.,3566.,y)*smoothstep(.22,.36,ny)*smoothstep(.97,.90,ny);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.60,.61,.62)*(.84+.2*g4)*(.9+.2*g7),sn*cw*.92);}}\\n`;"""+s[j:]
# 火山口的顏色要蓋在碎石紋理之後（原本順序相反，被碎石蓋掉了）
rep("${CRATER}float cov=0.;if(uSnow>0.){float up","float cov=0.;if(uSnow>0.){float up")
rep("\nfloat cov=0.;`)\n","\n${mode==='ground'?CRATER:''}float cov=0.;`)\n")
rep("function cullCells(){","function cullCells(){for(const c of LVM)c.im.visible=(c.x-camera.position.x)**2+(c.z-camera.position.z)**2<c.far*c.far;")
# 5. 步道最近點的查表改用整數鍵（結果一樣，載入快一點，每條路線都受惠）
rep("const k=Math.floor(p.x/CELL)+','+Math.floor(p.n/CELL);(tgrid.get(k)","const k=(Math.floor(p.x/CELL)+9999)*20000+Math.floor(p.n/CELL)+9999;(tgrid.get(k)")
rep("tgrid.get((cx+a)+','+(cn+b))","tgrid.get((cx+a+9999)*20000+cn+b+9999)")
open(p,'w',encoding='utf8').write(s)
