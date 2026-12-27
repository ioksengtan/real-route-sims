#!/usr/bin/env python3
# 第 18 次：碎石路面改成鬆散碎石（不再像拼石板），圓柏腳邊補灰色層狀岩塊
# 用法：python3 refactor_part18.py index.html　（接在 part17 之後）
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
# 1. 路面與碎石坡的圖樣：細砂礫打底，上面散著大中小三層、互相疊著的碎石，不描邊
a=s.index("// 碎石：不規則格子，每格一塊有稜角的石片");b=s.index("float gn(vec2 p){`)",a)
s=s[:a]+r"""// 散落的碎石：每格最多一顆，大小、方向都不同，會互相蓋住。回傳 (亂數, 離石邊多深, 高低, 石旁的影子)
vec4 gst(vec2 p,float den){vec2 b=floor(p-.5);vec4 o=vec4(0.,-1.,0.,0.);float top=-1.,sh=0.;for(int y=0;y<=1;y++)for(int x=0;x<=1;x++){vec2 e=b+vec2(float(x),float(y));float h3=gh(e+113.);if(h3<den){float h1=gh(e),h2=gh(e+57.),k=(fract(h1*7.3)-.5)*1.7,R=.17+.23*fract(h2*5.3+h1);vec2 r=p-e-.5-(vec2(h1,h2)-.5)*.48;float w=R*sqrt(1.+k*k),d=max(max(abs(r.x+r.y*k),abs(r.y-r.x*k)*(1.1+.7*h2))/w,(abs(r.x)+abs(r.y))/(R*(1.1+.25*h1)));
 if(d<1.&&h3>top){top=h3;o=vec4(fract(h1*13.7+h2*3.1),1.-d,dot(r,vec2(h2-.5,h1-.5))*2.2/R,0.);}vec2 t=r+vec2(.075,.05);sh=max(sh,smoothstep(1.12,.72,max(abs(t.x+t.y*k),abs(t.y-t.x*k)*(1.1+.7*h2))/w));}}o.w=o.y<0.?sh:0.;return o;}
float rkT=0.;
// 路邊岩塊的石面：平整的灰石面，幾條直的裂線，偶爾帶鏽色
vec3 ledgeCol(vec2 g,float dd){float f1=smoothstep(30.,8.,dd)*smoothstep(.06,.02,rkP),f2=smoothstep(10.,3.,dd)*smoothstep(.02,.008,rkP),n1=gn(g*1.3),n2=gn(g*5.1+2.);vec3 A=fac(g*1.15+n2*.05);float tone=(.84+.30*A.x)*(.86+.28*n1)*mix(1.,.80+.40*n2,.6),ck=(1.-smoothstep(.0,.035,A.y))*f1*.75;rkH+=A.z*.10*f1;
 if(uRQ>.5&&f1>0.){vec3 B=fac(g*vec2(2.7,4.3)+n2*.08+7.);tone*=mix(1.,.84+.32*B.x,f1);ck=max(ck,(1.-smoothstep(.0,.045,B.y))*step(.45,n1*.5+B.x*.5)*f1*.55);rkH+=B.z*.015*f1;}
 tone*=.92*mix(1.,.80+.24*gn(g*17.)+.18*gn(g*43.),f2);vec3 c=mix(vec3(.50,.49,.47),vec3(.52,.42,.33),smoothstep(.58,.80,gn(g*.9+13.)*.7+n2*.3)*.8);return mix(c*tone,vec3(.10,.085,.075),ck);}
vec3 rubCol(vec2 q,float dd,float k){float f1=smoothstep(80.,30.,dd)*smoothstep(.15,.05,rkP),f2=smoothstep(30.,10.,dd)*smoothstep(.06,.018,rkP),f3=smoothstep(12.,4.,dd)*smoothstep(.021,.008,rkP);
 float pile=gn(q*.8+5.)*.6+gn(q*.27)*.4,lane=rkT*smoothstep(.25,.6,gn(q*.55+31.));
 // 細砂礫
 float n2=gn(q*7.),tone=mix(1.,.80+.40*gn(q*1.7),smoothstep(160.,30.,dd))*mix(1.,.84+.32*n2,f1)*mix(1.,.62+.34*gn(q*24.)+.38*gn(q*61.+3.),f2)*mix(1.,.70+.60*gn(q*131.),f3),rust=0.,gry=0.;
 vec2 qa=vec2(q.x*.80+q.y*.60,q.y*.80-q.x*.60),qb=vec2(q.x*.28-q.y*.96,q.y*.28+q.x*.96);
 if(uRQ>.5&&f3>0.){vec4 c=gst(qa*19.+3.,.95);if(c.y>0.){float m=f3*smoothstep(.0,.12,c.y);tone=mix(tone,.78+.62*c.x+c.z*.12,m);rkH+=(c.z*.010+min(c.y,.4)*.012)*m*k;rust=step(.86,c.x)*m*.5;}else tone*=1.-.30*c.w*f3;}
 if(f2>0.){vec4 c=gst(qb*7.3+9.,mix(.88+.12*pile,.72+.24*pile-.16*lane,rkT));if(c.y>0.){float m=f2*smoothstep(.0,.05,c.y);tone=mix(tone,(.70+.62*c.x)*(.90+.2*gn(q*61.))+c.z*.09,m);rkH=mix(rkH,(c.z*.022+min(c.y,.35)*.035)*k*f2,smoothstep(.0,.05,c.y));rust=mix(rust,step(.72,fract(c.x*7.7)),m);gry=step(.55,fract(c.x*5.1))*m;}else tone*=1.-.36*c.w*f2;}
 {vec4 c=gst(qa*2.7+17.,mix(.45+.5*pile,.16+.14*pile-.10*lane,rkT));if(c.y>0.){float m=f1*smoothstep(.0,.03,c.y);tone=mix(tone,((.68+.60*c.x)*(.88+.24*gn(q*37.))*(.90+.2*n2)+c.z*.08),m);rkH=mix(rkH,(c.z*.055+min(c.y,.3)*.10)*k*f1,smoothstep(.0,.03,c.y));rust=mix(rust,step(.66,fract(c.x*7.7)),m);gry=mix(gry,step(.5,fract(c.x*5.1)),m);}else tone*=1.-.42*c.w*f1;}
 float wv=gn(q*.23)*.6+gn(q*.05+3.)*.4;vec3 c=mix(${c1},${c0},smoothstep(.25,.65,wv)*(1.-.45*rkT));c=mix(c,${c2},rust*.55);c=mix(c,vec3(dot(c,vec3(.36)))*vec3(1.,1.01,1.02),gry*.6);c=mix(c,vec3(dot(c,vec3(.34)))*vec3(1.03,1.,.97),.28*rkT);return c*tone*(1.18+.06*rkT)*mix(vec3(1.),vec3(1.06,1.,.92),rkT);}
"""+s[b:]
rep("if(rkA>0.)diffuseColor.rgb=mix(diffuseColor.rgb,rubCol(q*1.25,dd,.7)*(.55+.9*lum),rkA*.9);","if(rkA>0.){rkT=1.;diffuseColor.rgb=mix(diffuseColor.rgb,rubCol(q,dd,.8)*(.55+.9*lum),rkA*.94);}")
rep("sh.uniforms.uDet={value:R.fine?(trail?1:0.8):0};","sh.uniforms.uDet={value:R.fine?(trail?1:0.8):0};sh.uniforms.uLedge={value:rock==='ledge'?1:0};")
rep("uniform float uRQ;float rkH=0.","uniform float uRQ,uLedge;float rkH=0.")
rep("toe*smoothstep(.45,.64,an.y));vec3 rc","toe*smoothstep(.45,.64,an.y))*(1.-uLedge);vec3 rc")
rep("rc=rockCol(vWP,N0,dd);rkH*=1.-rb;","if(uLedge>.5){vec2 g=an.y>.6?vec2(vWP.x*.8+vWP.z*.6,vWP.z*.8-vWP.x*.6):vec2((an.x>an.z?vWP.z:vWP.x)*.9,vWP.y*2.6+vWP.x*.2);rc=ledgeCol(g,dd);}else rc=rockCol(vWP,N0,dd);rkH*=1.-rb;")
# 2. 層狀岩塊：不規則多角形的厚石板，兩三層錯開疊著，頂面亮、側面暗
rep("// 大塊板岩：有稜角、表面平整的石塊",r"""function strataGeo(v){seed=301+v*19;const pos=[],col=[],T=(a,b,c,k)=>{for(const q of[a,b,c]){pos.push(q[0],q[1],q[2]);col.push(k,k,k);}},L=3,N=9;let y=0;const da=rnd()*6.28;
  // 每層外形都有缺角，越上層越小、往一邊縮，露出一階一階的層面；最底下往外斜伸進土裡
  for(let l=0;l<L;l++){const h=0.2+rnd()*0.22,sh=1-l*(0.16+rnd()*0.08),ox=l*0.10*Math.cos(da)+(rnd()-0.5)*0.08,oz=l*0.10*Math.sin(da),tx=0.10+(rnd()-0.5)*0.14,tz=(rnd()-0.5)*0.12,B=[],M=[],U=[];
    for(let i=0;i<N;i++){const a=(i+rnd()*0.75)/N*6.283,r=(0.36+rnd()*0.24)*(rnd()<0.22?0.72:1),x=Math.cos(a)*r*1.15*sh+ox,z=Math.sin(a)*r*0.92*sh+oz,yt=y+h+x*tx+z*tz+(rnd()-0.5)*0.05,g=0.82+rnd()*0.14,o=l?0.9+rnd()*0.1:1.45+rnd()*0.4;B.push([x*o,l?y-0.05:-1.5,z*o]);M.push([x,yt-0.03-rnd()*0.10,z]);U.push([ox+(x-ox)*g,yt+rnd()*0.03,oz+(z-oz)*g]);}
    const cy=[ox+(rnd()-0.5)*0.2,y+h+ox*tx+oz*tz+rnd()*0.05,oz+(rnd()-0.5)*0.2],kt=0.9+rnd()*0.2;
    for(let i=0;i<N;i++){const j=(i+1)%N,ks=0.58+rnd()*0.24;T(B[i],M[i],B[j],ks);T(B[j],M[i],M[j],ks*(0.9+rnd()*0.2));T(M[i],U[i],M[j],0.8);T(M[j],U[i],U[j],0.86);T(cy,U[j],U[i],kt*(0.94+rnd()*0.12));}
    y+=h*0.9;}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.computeVertexNormals();return g;}
// 大塊板岩：有稜角、表面平整的石塊""")
rep("  for(const [ti,w] of (R.talus||[]).entries()){",r"""  // R.ledges：[{k:[起,迄], side:1 左 -1 右, n:每公尺幾塊, s:[長度], off:[離路邊], th:厚度比, dip:往路面傾斜, col}]，沿路邊排成一階一階
  const lMat=R.ledges?groundMat({vertexColors:true,flatShading:true},1,false,false,'ledge'):null;for(const [li,w] of (R.ledges||[]).entries()){const s0=kmToS(w.k[0]),s1=kmToS(w.k[1]);for(let v=0;v<4;v++)scatter((g=>{g.userData.cell=26;g.userData.far=w.far||110;return g;})(strataGeo(li*4+v)),lMat,(s1-s0)*w.n*Math.max(0.8,qmul)/4,()=>{const s=s0+rnd()*(s1-s0),p=trailAt(s),d=trailDir(s),L=w.s[0]+Math.pow(rnd(),1.4)*(w.s[1]-w.s[0]),D=L*(0.6+rnd()*0.3),r=TW+w.off[0]+Math.pow(rnd(),1.3)*(w.off[1]-w.off[0])+D*0.42,x=p.x-d.n*r*w.side,n=p.n+d.x*r*w.side,nt=nearestTrail(x,n,1);
    // 整塊都在路面外
    for(const u of[-0.55,0,0.55])if(nearestTrail(x+d.x*L*u,n+d.n*L*u,1).d<TW+0.06+D*0.42)return false;
    const h=H(x,n),th=L*(w.th||0.42)*(0.75+rnd()*0.5),lv=trailLevel(s),far=Math.max(0,nt.d-TW);if(h>lv+1.6)return false;
    // 路邊比路面低的地方，岩塊往下伸進坡裡，頂面仍跟路面差不多高
    sc.set(L,th,D);ps.set(x,Math.max(h-th*0.35,lv-th*0.75-far*0.35+rnd()*th*0.8),-n);if(ps.y-th*1.35>h)return false;
    eu.set((rnd()-0.5)*0.16+(w.dip||0)*w.side,Math.atan2(d.n,d.x)+(rnd()-0.5)*0.7,(w.tilt||0)+(rnd()-0.5)*0.2,'YXZ');q.setFromEuler(eu);eu.order='XYZ';
    c.setHex(w.col[Math.floor(rnd()*w.col.length)]);const b=0.85+rnd()*0.3;c.r*=b;c.g*=b;c.b*=b;return true;});}
  for(const [ti,w] of (R.talus||[]).entries()){""")
open(p,'w',encoding='utf8').write(s)
