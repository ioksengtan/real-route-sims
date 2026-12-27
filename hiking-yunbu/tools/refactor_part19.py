#!/usr/bin/env python3
# 第 19 次：路邊岩塊改成大小不一的碎裂岩層；路面中間踩低、石頭堆在兩邊、遠處也看得到碎石
# 用法：python3 refactor_part19.py index.html　（接在 part18 之後）
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# 1. 岩塊形狀：外緣參差、頂面高低不平；小塊只有一層
cut("function strataGeo(v){","// 大塊板岩：有稜角、表面平整的石塊",r"""function strataGeo(v,small){seed=401+v*23;const pos=[],col=[],T=(a,b,c,k)=>{for(const q of[a,b,c]){pos.push(q[0],q[1],q[2]);col.push(k,k,k);}},L=small?1:3+(v%2),N=small?6+(v%2):10;let y=0,ox=0,oz=0;
  for(let l=0;l<L;l++){const h=(small?0.5:0.24)*(0.7+rnd()*0.7),sh=1-l*(0.13+rnd()*0.08),B=[],M=[],U=[];if(l){ox+=(rnd()-0.5)*0.34;oz+=(rnd()-0.5)*0.26;}
    for(let i=0;i<N;i++){const a=(i+rnd()*0.85)/N*6.283,r=0.5*(0.66+rnd()*0.5)*(rnd()<0.28?0.68:1),x=Math.cos(a)*r*1.18*sh+ox,z=Math.sin(a)*r*0.86*sh+oz,yt=y+h*(0.80+rnd()*0.20),g=0.62+rnd()*0.30,o=l?0.84+rnd()*0.2:1.02+rnd()*0.16;B.push([ox+(x-ox)*o,l?y-0.12:-0.75,oz+(z-oz)*o]);M.push([x,yt,z]);U.push([ox+(x-ox)*g,y+h*(0.95+rnd()*0.11),oz+(z-oz)*g]);}
    const cy=[ox+(rnd()-0.5)*0.2,y+h*(0.97+rnd()*0.09),oz+(rnd()-0.5)*0.2];
    for(let i=0;i<N;i++){const j=(i+1)%N,ks=0.58+rnd()*0.16;T(B[i],M[i],B[j],ks);T(B[j],M[i],M[j],ks*(0.86+rnd()*0.28));const kt=0.86+rnd()*0.10;T(M[i],U[i],M[j],kt);T(M[j],U[i],U[j],kt*(0.92+rnd()*0.14));T(cy,U[j],U[i],0.90+rnd()*0.07);}
    y+=h*0.82;}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.computeVertexNormals();return g;}
""")
# 2. 岩塊石面：不再有一條條的層帶，改成風化的灰褐斑塊和少數裂縫
cut("vec3 ledgeCol(vec2 g,float dd){","vec3 rubCol(",r"""vec3 ledgeCol(vec2 g,float dd,float side){float f1=smoothstep(34.,9.,dd)*smoothstep(.07,.022,rkP),f2=smoothstep(12.,3.,dd)*smoothstep(.022,.008,rkP),n1=gn(g*1.7),n2=gn(g*6.3+2.),n3=gn(g*15.);vec2 w=g+vec2(n2,gn(g*6.1+31.))*.045;vec3 A=fac(w*2.1);
 float tone=(.80+.34*A.x)*(.80+.40*n1)*mix(1.,.74+.52*n2,.8)*mix(1.,.82+.36*n3,f1),ck=(1.-smoothstep(.0,.04,A.y))*smoothstep(.50,.66,n1*.6+n2*.4)*f1*.5;rkH+=(A.z*.05+n2*.035+n3*.012)*f1;
 if(uRQ>.5&&f1>0.){vec3 B=fac(w*vec2(6.3,8.1)+n3*.10+5.);tone*=mix(1.,.90+.20*B.x,f1)*mix(1.,.80+.40*gn(g*vec2(19.,24.)),f1);ck=max(ck,(1.-smoothstep(.0,.035,B.y))*smoothstep(.52,.68,n1*.5+n3*.5)*f1*.4);rkH+=B.z*.010*f1;}
 tone*=mix(1.,.74+.30*gn(g*37.)+.24*gn(g*83.),f2);float br=smoothstep(.42,.72,gn(g*1.1+13.)*.6+n2*.25+.24*side),ru=smoothstep(.62,.80,gn(g*2.3+41.)*.7+n3*.3);
 vec3 c=mix(vec3(.505,.485,.455)*(1.+.22*side),vec3(.50,.42,.35),br*(.45+.40*side));c=mix(c,vec3(.52,.375,.265),ru*.45);c=mix(c,vec3(.61,.595,.565),smoothstep(.66,.9,n2)*(1.-side)*.4);return mix(c*tone,vec3(.09,.075,.065),ck);}
""")
rep("vec2((an.x>an.z?vWP.z:vWP.x)*.9,vWP.y*2.6+vWP.x*.2);rc=ledgeCol(g,dd);","vec2((an.x>an.z?vWP.z:vWP.x),vWP.y*1.15+(an.x>an.z?vWP.x:vWP.z)*.35);rc=ledgeCol(g,dd,1.-smoothstep(.45,.7,an.y));")
# 3. 岩塊放在看得到的地面上（路邊的坡面或岩壁），順著同一個岩層傾斜
i=s.index("const lMat=R.ledges?");j=s.index("  for(const [ti,w] of (R.talus||[]).entries()){",i)
s=s[:i]+r"""const lMat=R.ledges?groundMat({vertexColors:true,flatShading:true},1,false,false,'ledge'):null;for(const [li,w] of (R.ledges||[]).entries()){const s0=kmToS(w.k[0]),s1=kmToS(w.k[1]),NV=w.small?3:4;for(let v=0;v<NV;v++)scatter((g=>{g.userData.cell=26;g.userData.far=w.far||110;return g;})(strataGeo(li*4+v,w.small)),lMat,(s1-s0)*w.n*Math.max(0.75,Math.min(1,qmul))/NV,()=>{const s=s0+rnd()*(s1-s0),p=trailAt(s),d=trailDir(s),L=w.s[0]+Math.pow(rnd(),w.pow||1.7)*(w.s[1]-w.s[0]),D=L*(0.62+rnd()*0.4),r=TW+w.off[0]+Math.pow(rnd(),1.25)*(w.off[1]-w.off[0])+D*0.42,x=p.x-d.n*r*w.side,n=p.n+d.x*r*w.side;
    for(const u of[-0.55,0,0.55])if(nearestTrail(x+d.x*L*u,n+d.n*L*u,1).d<TW+0.05+D*0.42)return false;
    const h=Math.max(H(x,n),skirtY(s,r*w.side)),th=L*(w.th||0.42)*(0.7+rnd()*0.7),lv=trailLevel(s);if(h>lv+1.8)return false;
    sc.set(L,th,D);ps.set(x,h+th*(-0.22+rnd()*0.3),-n);
    eu.set((rnd()-0.5)*0.22+(w.dip||0)*w.side,Math.atan2(d.n,d.x)+(rnd()-0.5)*1.3,(w.tilt||0)+(rnd()-0.5)*0.2,'YXZ');q.setFromEuler(eu);eu.order='XYZ';
    c.setHex(w.col[Math.floor(rnd()*w.col.length)]);const b=0.8+rnd()*0.36;c.r*=b;c.g*=b;c.b*=b;return true;});}
"""+s[j:]
# 4. 路面：每 0.4 公尺一排、橫向 13 點；中間踩低、兩側微微隆起；lane 是離路中心幾公尺
rep("{const pos=[],col=[],idx=[],tc=new THREE.Color();\n  TR.forEach((p,i)=>{const d=trailDir(p.s)",r"""const LANE0=R.crag&&R.crag.lane?(()=>{let q=0;TR.forEach((p,i)=>{if(p.h<R.crag.lane)q=i;});return q;})():1e9;
const trailW=s=>TW*(0.85+snoise(s*0.05,3)*0.35);
function skirtOut(s,k){const p=trailAt(s),d=trailDir(s),px=-d.n,pn=d.x,w=trailW(s),lv=trailLevel(s);let sk=TSK,oh=H(p.x+px*(w+sk)*k,p.n+pn*(w+sk)*k)+0.03;for(let it=0;it<2&&lv-oh>0.5;it++){sk=Math.min(3.5,Math.max(sk,TSK*(lv-oh)/0.5));oh=H(p.x+px*(w+sk)*k,p.n+pn*(w+sk)*k)+0.03;}return[w,sk,oh,lv];}
// 路邊斜面的高度（o：離中心幾公尺，左正右負）
function skirtY(s,o){const[w,sk,oh,lv]=skirtOut(s,o<0?-1:1),a=Math.abs(o);return a<=w?lv:a>=w+sk?-1e9:lv+(oh-lv)*(a-w)/sk;}
if(LANE0<TR.length-2){const pos=[],col=[],idx=[],lane=[],tc=new THREE.Color(),s0=TR[LANE0].s,NS=Math.ceil((TLEN-s0)/0.4),C=13;
  for(let i=0;i<=NS;i++){const s=Math.min(TLEN,s0+i*0.4),p=trailAt(s),d=trailDir(s),px=-d.n,pn=d.x,am=Math.min(1,i/60)*Math.min(1,(TLEN-s)/6),L=skirtOut(s,-1),Rr=skirtOut(s,1),w=L[0],lv=L[3],v=0.86+snoise(s*0.09,1)*0.26,TC=R.trailBands?bandColor(R.trailBands,lv).toArray():TCOL,wob=(snoise(s*0.35,9)-0.5)*0.16*am;
    for(let c=0;c<C;c++){const k=c<6?-1:1,q=Math.abs(c-6),K=k<0?L:Rr,sk=K[1],oh=K[2],a=[0,w*0.38,w*0.72,w+0.02,w+0.24,w+0.24+(sk-0.24)*0.45,w+sk][q],o=a*k+(q<3?wob:0),x=p.x+px*o,n=p.n+pn*o;
      const lump=(snoise(s*0.75+q*3.1,o*2.7+5)-0.5),bm=0.25+1.1*snoise(s*0.8,k*7+3);let y=a<=w?lv:lv+(oh-lv)*Math.min(1,(a-w)/sk);y+=am*(q===0?-0.055:q===1?-0.045+lump*0.015:q===2?0.0+lump*0.05:q===3?0.085*bm+lump*0.05:q===4?0.075*bm+lump*0.08:q===5?0.03+Math.max(0,lump)*0.14:0);
      pos.push(x,y,-n);lane.push(a+(q<3?0:0));if(q<4)col.push(TC[0]*v*0.96,TC[1]*v*0.96,TC[2]*v);else{tc.copy(terrainColor(oh,Math.abs(oh-lv)/sk,x,n));const u=q===4?0.35:q===5?0.7:1;col.push(TC[0]*v*(1-u)+tc.r*u,TC[1]*v*(1-u)+tc.g*u,TC[2]*v*(1-u)+tc.b*u);}}
    if(i>0){const a=(i-1)*C,b=i*C;for(let q=0;q<C-1;q++)idx.push(a+q,a+q+1,b+q,a+q+1,b+q+1,b+q);}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setAttribute('lane',new THREE.Float32BufferAttribute(lane,1));g.setIndex(idx);g.computeVertexNormals();
  scene.add(new THREE.Mesh(g,groundMat({vertexColors:true,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,side:THREE.DoubleSide},4,false,'lane')));}
{const pos=[],col=[],idx=[],tc=new THREE.Color();
  TR.forEach((p,i)=>{if(i>LANE0)return;const d=trailDir(p.s)""")
rep("rockShader(sh,rock?'rock':trail?'trail':'ground');","{rockShader(sh,rock?'rock':trail?'trail':'ground');if(trail==='lane'){sh.vertexShader=sh.vertexShader.replace('varying vec3 vWP;','attribute float lane;varying float vLane;varying vec3 vWP;').replace('vWP=(modelMatrix','vLane=lane;vWP=(modelMatrix');sh.fragmentShader=sh.fragmentShader.replace('varying vec3 vWP;','varying float vLane;varying vec3 vWP;').replace('{rkT=1.;','{rkT=1.;rkL=vLane;');}}")
# 5. 碎石圖樣：中間細、兩邊粗；遠處改用跟著距離放大的顆粒，不會糊成一條
rep("float rkT=0.;\n","float rkT=0.,rkL=-1.;\n")
rep("vec3 rubCol(vec2 q,float dd,float k){float f1=smoothstep(80.,30.,dd)*smoothstep(.15,.05,rkP),f2=smoothstep(30.,10.,dd)*smoothstep(.06,.018,rkP)",
 "vec3 rubCol(vec2 q,float dd,float k){float rp=rkP,re=min(rkP,1.5*sqrt(length(dFdx(vWP))*length(dFdy(vWP))));rkP=re;float f1=smoothstep(140.,60.,dd)*smoothstep(.17,.06,re),f2=smoothstep(42.,16.,dd)*smoothstep(.07,.022,re)")
rep("lane=rkT*smoothstep(.25,.6,gn(q*.55+31.));","lane=rkL<0.?rkT*smoothstep(.25,.6,gn(q*.55+31.)):smoothstep(.46,.24,rkL+(gn(q*1.3+31.)-.5)*.30),edge=rkL<0.?0.:smoothstep(.30,.50,rkL+(gn(q*2.1+7.)-.5)*.24);")
rep(".72+.24*pile-.16*lane,rkT)",".72+.24*pile-.34*lane+.2*edge,rkT)")
rep(".16+.14*pile-.10*lane,rkT)",".16+.14*pile-.15*lane+.50*edge,rkT)")
rep("float wv=gn(q*.23)*.6+gn(q*.05+3.)*.4;vec3 c=mix(${c1},${c0},smoothstep(.25,.65,wv)*(1.-.45*rkT));","""{float l=log2(max(re,.004)*3.2),b=floor(l),u=l-b,f=1.-f1*.85;float g0=gn(q*exp2(-b)+b*3.),g1=gn(q*exp2(-b-1.)+b*3.+3.),sp=mix(g0,g1,u);sp=smoothstep(.22,.78,sp);tone*=mix(1.,.62+.76*sp,f*smoothstep(500.,120.,dd));rust=mix(rust,step(.72,sp)*step(.5,gn(q*exp2(-b-2.)+9.)),f*.6);}
 tone*=1.-.15*lane;rkP=rp;float wv=gn(q*.23)*.6+gn(q*.05+3.)*.4;vec3 c=mix(${c1},${c0},smoothstep(.25,.65,wv)*(1.-.45*rkT));""")
# 6. 碎石近看：邊緣不規則、斜邊窄、石面有起伏，不像有框的磁磚
rep("gst(qa*2.7+17.,","gst(qa*2.7+17.+(vec2(gn(q*9.),gn(q*9.+20.))-.5)*.13,")
rep("(c.z*.055+min(c.y,.3)*.10)*k*f1","(c.z*.075+smoothstep(.0,.16,c.y)*.022+(n2*.02+gn(q*21.)*.010))*k*f1")
rep("gst(qb*7.3+9.,","gst(qb*7.3+9.+(vec2(gn(q*23.),gn(q*23.+20.))-.5)*.13,")
rep("(c.z*.022+min(c.y,.35)*.035)*k*f2","(c.z*.030+smoothstep(.0,.22,c.y)*.009+gn(q*47.)*.004)*k*f2")
open(p,'w',encoding='utf8').write(s)
