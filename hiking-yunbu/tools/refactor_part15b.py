"""part15b：玉山用的細葉樹木與灌叢、分區顯示（只畫看得到的區塊）、近處地面細節。接在 part15 之後。
只有設了 R.fine 的路線會用到。"""
import sys
f=sys.argv[1];s=open(f,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 近處地面細節
rep("sh.uniforms.uTrod={value:trail?0.5:1};","sh.uniforms.uTrod={value:trail?0.5:1};sh.uniforms.uDet={value:R.fine?(trail?1:0.8):0};")
rep("uSnow,uWet,uSnowLine,uTrod;","uSnow,uWet,uSnowLine,uTrod,uDet;")
rep("float bb=gn(p*4.6)*0.5+gn(p*11.3+3.)*0.5;","float bb=uDet>0.?gn(p*7.3)*0.45+gn(p*19.+3.)*0.55:gn(p*4.6)*0.5+gn(p*11.3+3.)*0.5;")
rep("diffuseColor.rgb*=(0.7+0.6*t)*sp;","""diffuseColor.rgb*=(0.7+0.6*t)*sp;
if(uDet>0.){float dd=distance(vWP,cameraPosition),k1=smoothstep(34.,3.,dd)*uDet,k2=smoothstep(12.,1.5,dd)*uDet;vec3 an=abs(vWN);vec2 q2=an.y>0.62?p:(an.x>an.z?vWP.zy:vWP.xy);q2=vec2(q2.x*0.8+q2.y*0.6,q2.y*0.8-q2.x*0.6);float g1=gn(q2*5.7),g2=gn(q2*17.+5.),g3=gn(q2*41.);
diffuseColor.rgb*=mix(1.,0.74+0.52*(g1*0.45+g2*0.55),k1);diffuseColor.rgb*=mix(1.,0.78+0.44*g3,k2);diffuseColor.rgb+=vec3(0.06,0.057,0.05)*smoothstep(0.68,0.88,g2)*k1;
float fk=smoothstep(70.,260.,dd)*smoothstep(3590.,3420.,vWP.y)*smoothstep(1300.,1900.,vWP.y);if(fk>0.){float fa=smoothstep(3500.,900.,dd),tn=gn(p*0.11)*0.5+gn(p*0.27+9.)*0.5;float tk=mix(0.62,0.34+0.62*smoothstep(0.3,0.75,tn),fa);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(0.255,0.33,0.215)*(0.75+0.6*c)*tk*1.75,fk*0.8);}}""")
# 細葉幾何
rep("// 箭竹：一叢細桿","""// 細葉：深色內核＋一片片往外的小葉，法線朝外，近看像枝葉、遠看是柔和的團塊
const LEAFMAT=()=>{const m=new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide});m.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('#include <normal_fragment_begin>',THREE.ShaderChunk.normal_fragment_begin.replace(/normal \\*= faceDirection;|normal = normal \\* faceDirection;/g,''));};return m;};
function leafSet(){const P=[],N=[],K=[],col=new THREE.Color();
  const tri=(a,b,c,n,k)=>{P.push(...a,...b,...c);const l=Math.hypot(...n)||1;for(let i=0;i<3;i++)N.push(n[0]/l,n[1]/l,n[2]/l);for(const q of k)K.push(...q);};
  const L={tri,
    solid(g,hex){const gi=g.index?g.toNonIndexed():g;gi.computeVertexNormals();const p=gi.attributes.position.array,n=gi.attributes.normal.array;col.setHex(hex);for(let i=0;i<p.length;i+=3){P.push(p[i],p[i+1],p[i+2]);N.push(n[i],n[i+1],n[i+2]);K.push(col.r,col.g,col.b);}},
    // 一團葉子：中心、半徑、壓扁、片數、葉長、葉寬、顏色、向外的程度
    tuft(cx,cy,cz,r,sy,n,len,wd,hex,out){col.setHex(hex);const c=[col.r,col.g,col.b];for(let i=0;i<n;i++){const u=1-1.55*((i+rnd()*0.8)/n),a=i*2.4+rnd()*0.9,h=Math.sqrt(Math.max(0,1-u*u)),d=[Math.cos(a)*h,u,Math.sin(a)*h],rr=r*(0.72+rnd()*0.3);
        const q=[cx+d[0]*rr,cy+d[1]*rr*sy,cz+d[2]*rr],o=out==null?0.6:out,e=[d[0]*o+(rnd()-0.5)*1.1,d[1]*o*0.7+(rnd()-0.35)*0.7,d[2]*o+(rnd()-0.5)*1.1],l=Math.hypot(...e)||1,t=[e[2]/l,(rnd()-0.5)*0.7,-e[0]/l],ll=len*(0.7+rnd()*0.6)/l,w=wd*(0.7+rnd()*0.6)/2;
        const k=(0.5+0.42*(d[1]*0.5+0.5))*(0.82+rnd()*0.36);const k2=k*1.22;
        tri([q[0]+t[0]*w,q[1]+t[1]*w,q[2]+t[2]*w],[q[0]-t[0]*w,q[1]-t[1]*w,q[2]-t[2]*w],[q[0]+e[0]*ll,q[1]+e[1]*ll,q[2]+e[2]*ll],[d[0],d[1]*0.9+0.45,d[2]],[[c[0]*k,c[1]*k,c[2]*k],[c[0]*k,c[1]*k,c[2]*k],[c[0]*k2,c[1]*k2,c[2]*k2]]);}},
    core(cx,cy,cz,r,sy,hex,det){const g=new THREE.IcosahedronGeometry(r,det||0),p=g.attributes.position.array;col.setHex(hex);for(let i=0;i<p.length;i+=3){const x=p[i]/r,y=p[i+1]/r,z=p[i+2]/r,j=1+0.16*Math.sin(x*9+y*7+z*11),k=0.62+0.38*(y*0.5+0.5);P.push(cx+p[i]*j,cy+p[i+1]*sy*j,cz+p[i+2]*j);const l=Math.hypot(x,y+0.35,z)||1;N.push(x/l,(y+0.35)/l,z/l);K.push(col.r*k,col.g*k,col.b*k);}},
    branch(x0,y0,z0,x1,y1,z1,w,hex){const g=new THREE.CylinderGeometry(w*0.5,w,1,4,1,true);const d=new THREE.Vector3(x1-x0,y1-y0,z1-z0),l=d.length();g.scale(1,l,1);g.translate(0,l/2,0);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));g.translate(x0,y0,z0);L.solid(g,hex);},
    geo(far){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.userData={far,leaf:true};return g;}};
  return L;}
// 輪生枝條的針葉樹（冷杉、小雲杉）：每層一圈下垂的枝，上短下長
function whorlTree(H0,H1,R1,layers,per,trunk,bark,hexes,far,droop){const L=leafSet();const t=new THREE.CylinderGeometry(trunk*0.25,trunk,H1,7);t.translate(0,H1/2,0);L.solid(t,bark);const col=new THREE.Color();
  for(let i=0;i<layers;i++){const u=i/(layers-1),y=H0+(H1-H0)*u*0.99,r=R1*Math.pow(1-u,0.75)+0.16;for(let j=0;j<per;j++){const a=j/per*6.283+i*1.1+(rnd()-0.5)*0.5,l=r*(0.75+rnd()*0.4),dx=Math.cos(a),dz=Math.sin(a),w=l*0.34+0.08,dy=-l*(droop||0.28)*(0.7+rnd()*0.6),px=-dz*w,pz=dx*w;
      col.setHex(hexes[(i+j)%hexes.length]).multiplyScalar((0.62+u*0.4)*(0.85+rnd()*0.3));const k=[col.r,col.g,col.b],ki=k.map(v=>v*0.5),ko=k.map(v=>v*1.25),n=[dx*0.8,0.75,dz*0.8],mx=dx*l*0.62,mz=dz*l*0.62,my=y+dy*0.45;
      L.tri([0,y+0.1,0],[mx+px,my-0.1,mz+pz],[mx-px,my-0.1,mz-pz],n,[ki,k,k]);L.tri([mx+px,my-0.1,mz+pz],[dx*l,y+dy,dz*l],[mx-px,my-0.1,mz-pz],n,[k,ko,k]);}}
  return L.geo(far);}
const FINE={
  pine(lo){seed=71;const L=leafSet();const t=new THREE.CylinderGeometry(0.1,0.24,8.6,lo?4:7,1,lo);t.translate(0,4.3,0);L.solid(t,0x7c5a46);
    for(let i=0;i<9;i++){const a=i*2.3+rnd(),r=0.9+rnd()*1.5*(1-i/12),y=3.6+i*0.62,x=Math.cos(a)*r,z=Math.sin(a)*r,h=i%2?0x55713c:0x486334,q=0.75+rnd()*0.3;if(lo){if(i%2==0)L.core(x*0.8,y+0.1,z*0.8,q*1.35,0.6,h);continue;}
      L.branch(0,y-0.5,0,x,y,z,0.06,0x6a5040);L.core(x,y+0.05,z,q*0.4,0.5,0x44592f);L.tuft(x,y+0.1,z,q*0.9,0.6,46,0.5,0.25,h,0.75);}
    if(lo)L.core(0,9,0,0.9,0.8,0x55713c);else L.tuft(0,9,0,0.75,0.85,30,0.55,0.22,0x5b7840,0.9);const g=L.geo(1000);if(!lo)g.userData.lo=FINE.pine(true);return g;},
  hemlock(lo){seed=73;const L=leafSet();const t=new THREE.CylinderGeometry(0.12,0.34,9.6,lo?4:7,1,lo);t.translate(0,4.8,0);L.solid(t,0x6e5c4c);
    for(let i=0;i<12;i++){const a=i*2.4+rnd()*0.8,r=(2.5-i*0.13)*(0.65+rnd()*0.4),y=3.0+i*0.6,x=Math.cos(a)*r,z=Math.sin(a)*r,h=i%2?0x4d6742:0x405a38,q=1.1+rnd()*0.35;if(lo){if(i%2==0)L.core(x*0.7,y+0.1,z*0.7,q*1.35,0.36,h);continue;}
      L.branch(0,y-0.25,0,x,y,z,0.07,0x5e4c3e);L.core(x*0.85,y+0.06,z*0.85,q*0.45,0.2,0x3d5636);L.tuft(x*0.85,y+0.1,z*0.85,q*0.9,0.28,46,0.48,0.3,h,0.6);}
    if(lo)L.core(0,9.9,0,1.1,0.5,0x4f6a44);else L.tuft(0,9.9,0,0.9,0.5,26,0.5,0.26,0x4f6a44,0.7);const g=L.geo(1000);if(!lo)g.userData.lo=FINE.hemlock(true);return g;},
  tallfir(){seed=79;const g=whorlTree(4.8,18,2.1,17,8,0.32,0x877f74,[0x3e5a44,0x365040,0x49644a],1200,0.3);g.userData.lo=coneTree(4.4,18.3,1.75,3,0x877f74,0x3a5542);return g;},
  spruce(){seed=83;const g=whorlTree(0.4,9,2.6,17,9,0.15,0x6e5a48,[0x5d7a40,0x4f6c38,0x6c8848],700,0.12);g.userData.lo=coneTree(0.3,9.2,2.2,2,0x6e5a48,0x557238);return g;},
  fir(){seed=87;const g=whorlTree(1.6,10.5,2.7,14,8,0.24,0x64564a,[0xf0f0f0,0xd8d8d8,0xffffff],1e6,0.25);g.userData.lo=coneTree(1.4,10.8,2.3,3,0x64564a,0xe2e2e2);return g;},
  broad(lo){seed=89;const L=leafSet();for(let i=0;i<4;i++){const a=i*1.57+rnd(),x=Math.cos(a)*1.3,z=Math.sin(a)*1.3,y=3.8+rnd()*1.2;if(lo){L.core(x,y,z,1.6,0.75,0xe4e4e4);continue;}L.branch(0,0,0,x,3+rnd(),z,0.13,0x5d5044);L.core(x,y,z,0.8,0.7,0x9a9a9a);L.tuft(x,y,z,1.4,0.75,80,0.42,0.34,0xffffff,0.35);}
    if(lo)L.core(0,5.2,0,1.6,0.7,0xf4f4f4);else L.tuft(0,5.2,0,1.5,0.7,50,0.42,0.34,0xffffff,0.35);const g=L.geo(800);if(!lo)g.userData.lo=FINE.broad(true);return g;},
  rhodo(lo){seed=97;const L=leafSet();for(let i=0;i<5;i++){const a=i*1.4+rnd(),r=i?0.5+rnd()*0.3:0,x=Math.cos(a)*r,z=Math.sin(a)*r,y=0.45+rnd()*0.5;if(lo){if(i<3)L.core(x,y,z,0.6,0.8,0xd6d6d6);continue;}L.branch(0,0,0,x,y,z,0.03,0x6d5a4b);L.core(x,y,z,0.22,0.75,0x8c8c8c);L.tuft(x,y,z,0.48,0.82,95,0.14,0.11,0xffffff,0.25);}const g=L.geo(520);if(!lo){g.userData.lo=FINE.rhodo(true);g.userData.hi=30;g.userData.sink=0.4;g.userData.keep=0.95;}return g;},
  juniper(lo){seed=101;const L=leafSet();for(let i=0;i<7;i++){const a=i*1.05+rnd()*0.5,r=i?0.62+rnd()*0.35:0,x=Math.cos(a)*r,z=Math.sin(a)*r,q=i?0.46+rnd()*0.22:0.66,y=0.26+q*0.36;if(lo){if(i%2==0)L.core(x*0.8,y,z*0.8,q*1.35,0.68,0xe6e6e6);continue;}L.core(x,y-0.04,z,q*0.6,0.62,0x8a8a8a);L.tuft(x,y,z,q*0.92,0.74,120,0.17,0.19,0xffffff,0.15);}
    if(!lo)L.branch(-0.2,0,0.1,0.95,0.3,0.7,0.045,0x9a9084);const g=L.geo(1300);if(!lo){g.userData.lo=FINE.juniper(true);g.userData.hi=14;g.userData.sink=0.6;g.userData.keep=1.0;}return g;},
  // 芒草：細長彎垂的葉
  reed(){seed=103;const L=leafSet(),up=[0,1,0];for(let i=0;i<26;i++){const a=rnd()*6.283,ox=(rnd()-0.5)*0.45,oz=(rnd()-0.5)*0.45,h=0.55+rnd()*0.45,ln=0.18+rnd()*0.42,dx=Math.cos(a),dz=Math.sin(a),w=0.0038+rnd()*0.004,px=-dz*w,pz=dx*w,m=[ox+dx*ln*0.42,h*0.8,oz+dz*ln*0.42],e=[ox+dx*ln*1.25,h*(0.72+rnd()*0.25),oz+dz*ln*1.25],c=0.75+rnd()*0.35;
      const k0=[0.42*c,0.44*c,0.36*c],k1=[0.85*c,0.88*c,0.78*c],k2=[1.1*c,1.06*c,0.88*c];L.tri([ox+px,0,oz+pz],[ox-px,0,oz-pz],[m[0]+px,m[1],m[2]+pz],up,[k0,k0,k1]);L.tri([ox-px,0,oz-pz],[m[0]-px,m[1],m[2]-pz],[m[0]+px,m[1],m[2]+pz],up,[k0,k1,k1]);L.tri([m[0]+px,m[1],m[2]+pz],[m[0]-px,m[1],m[2]-pz],e,up,[k1,k1,k2]);}
    const g=L.geo(230);g.userData.keep=0.16;return g;},
  // 箭竹：細桿上半段長滿小葉，下半段是枯葉
  bamboo(){seed=107;const L=leafSet(),up=[0,1,0];for(let i=0;i<10;i++){const a=rnd()*6.283,ox=(rnd()-0.5)*0.55,oz=(rnd()-0.5)*0.55,H1=0.7+rnd()*0.4,ln=0.08+rnd()*0.26,dx=Math.cos(a),dz=Math.sin(a),px=-dz*0.0045,pz=dx*0.0045;
      L.tri([ox+px,0,oz+pz],[ox-px,0,oz-pz],[ox+dx*ln,H1,oz+dz*ln],[dx*0.4,0.8,dz*0.4],[[0.75,0.66,0.5],[0.75,0.66,0.5],[0.9,0.88,0.6]]);
      for(let k=0;k<15;k++){const t=0.2+0.8*Math.sqrt(rnd()),y=t*H1,b=rnd()*6.283,ll=0.09+rnd()*0.09,w=0.008+rnd()*0.007,bx=Math.cos(b),bz=Math.sin(b),qx=-bz*w,qz=bx*w,cx=ox+dx*ln*t*t,cz=oz+dz*ln*t*t,g=(0.45+t*0.6)*(0.8+rnd()*0.4),dry=t<0.42?1:0,c0=dry?[0.95*g,0.8*g,0.66*g]:[0.8*g,0.86*g,0.68*g],c1=c0.map(v=>v*1.2),sx=cx+bx*0.03,sz=cz+bz*0.03;
        L.tri([sx+qx,y+0.015,sz+qz],[sx-qx,y+0.015,sz-qz],[sx+bx*ll,y+0.02-rnd()*0.07,sz+bz*ll],[bx*0.35,0.9,bz*0.35],[c0,c0,c1]);}}
    const g=L.geo(240);g.userData.keep=0.16;return g;}
};
function coneTree(y0,y1,r,n,bark,hex){const L=leafSet();const t=new THREE.CylinderGeometry(0.08,0.26,y1*0.9,4,1,true);t.translate(0,y1*0.45,0);L.solid(t,bark);const col=new THREE.Color();
  for(let i=0;i<n;i++){const a=y0+(y1-y0)*i/n*0.9,b=Math.min(y1,a+(y1-y0)/n*1.5),rr=r*(1-i/n*0.72);for(let j=0;j<6;j++){const p=j/6*6.283,q=(j+1)/6*6.283,m=(p+q)/2;col.setHex(hex).multiplyScalar(j%2?0.85:1);const k=[col.r,col.g,col.b],kd=k.map(v=>v*0.7);L.tri([0,b,0],[Math.cos(p)*rr,a,-Math.sin(p)*rr],[Math.cos(q)*rr,a,-Math.sin(q)*rr],[Math.cos(m),0.7,-Math.sin(m)],[k,kd,kd]);}}
  return L.geo(1);}
// 分區顯示：把一整條路線的植被切成小區，看不到或太遠的區塊不畫
let CELLS=[];
// 樹冠最低的高度與半徑：樹冠和眼睛同高時要離步道遠一點，不擋視線
const CROWN={pine:[2.6,3.2],hemlock:[2.6,3.6],tallfir:[3.8,2.4],spruce:[0,2.7],fir:[1,2.8],broad:[2,3]};
function cellMeshes(geo,mt,items,cell,far){const bins=new Map();for(const it of items){const k=Math.floor(it.x/cell)+','+Math.floor(it.z/cell);(bins.get(k)||bins.set(k,[]).get(k)).push(it);}
  const lo=geo.userData.lo,hiD=(geo.userData.hi||70)+cell*0.7;
  for(const L of bins.values()){let cx=0,cz=0;L.forEach(it=>{cx+=it.x;cz+=it.z;});cx/=L.length;cz/=L.length;const mk=g=>{const im=new THREE.InstancedMesh(g,mt,L.length);L.forEach((it,i)=>{im.setMatrixAt(i,it.m);im.setColorAt(i,it.c);});im.computeBoundingSphere();im.visible=false;forest.add(im);return im;};
    const im=mk(geo);CELLS.push({im,x:cx,z:cz,near:0,far:lo?hiD:far+cell*0.7});if(lo){const i2=mk(lo);i2.instanceMatrix=im.instanceMatrix;i2.instanceColor=im.instanceColor;CELLS.push({im:i2,x:cx,z:cz,near:hiD,far:far+cell*0.7});}}}
function cullCells(){const x=camera.position.x,z=camera.position.z;for(const c of CELLS){const d=(c.x-x)**2+(c.z-z)**2;c.im.visible=d<c.far*c.far&&d>=c.near*c.near;}}
// 箭竹：一叢細桿""")
rep("function scatter(geo,mt,max,place){const im=new THREE.InstancedMesh(geo,mt,max);","""CELLS=[];const matL=R.fine?LEAFMAT():null;
  function scatter(geo,mt,max,place,far0){max=Math.round(max);
    if(R.fine){const items=[];let t=0;if(!geo.boundingBox)geo.computeBoundingBox();const tall=geo.boundingBox.max.y>4,rock=geo.userData.rock,sink=geo.userData.sink,keep=geo.userData.keep,crown=CROWN[geo.userData.kind],tall0=geo.boundingBox.max.y,nv=new THREE.Vector3(),yv=new THREE.Vector3(0,1,0),qa=new THREE.Quaternion(),far=far0||geo.userData.far||(tall?1e6:300);while(items.length<max&&t<max*30){t++;if(place(items.length)){if(keep||crown){const nt=nearestTrail(ps.x,-ps.z,1);if(keep&&nt.d<TW+0.1+sc.x*keep)continue;
        if(crown&&nt.i>=0){const e=TR[nt.i].lv+CONFIG.eye;if(ps.y+crown[0]*sc.y<e+0.7&&ps.y+tall0*sc.y>e-0.5&&nt.d<crown[1]*sc.x+0.9)continue;}}if(sink){const e=sc.x*sink;ps.y=Math.min(ps.y,Math.min(H(ps.x+e,-ps.z),H(ps.x-e,-ps.z),H(ps.x,-ps.z+e),H(ps.x,-ps.z-e))+0.12*sc.y);}if(rock){const e=1.2,gx=(H(ps.x+e,-ps.z)-H(ps.x-e,-ps.z))/(2*e),gn=(H(ps.x,-ps.z+e)-H(ps.x,-ps.z-e))/(2*e);nv.set(-gx*0.85,1,gn*0.85).normalize();q.premultiply(qa.setFromUnitVectors(yv,nv));}m.compose(ps,q,sc);items.push({m:m.clone(),c:c.clone(),x:ps.x,z:ps.z});}}
      cellMeshes(geo,geo.userData.leaf?matL:mt,items,tall?180:(geo.userData.lo?60:150),far);return null;}
    const im=new THREE.InstancedMesh(geo,mt,max);""")
rep("  const moving=S.auto||Math.hypot(mx,my)>0.12;\n","  const moving=S.auto||Math.hypot(mx,my)>0.12;if(CELLS.length)cullCells();\n")
# 套用細葉
rep("SG={grass:grassGeo,bamboo:bambooGeo,rhodo:rhodoGeo,juniper:juniperBigGeo,","SG={grass:R.fine?FINE.reed:grassGeo,bamboo:R.fine?FINE.bamboo:bambooGeo,rhodo:R.fine?()=>FINE.rhodo():rhodoGeo,juniper:R.fine?()=>FINE.juniper():juniperBigGeo,")
rep("function slateGeo(){","const rockG=g=>{g.userData.rock=true;return g;};\nfunction slateGeo(){")
rep("p.getZ(i)*(0.7+rnd()*0.6));return mergeGeos([[g,C(0xffffff)]]);}","p.getZ(i)*(0.7+rnd()*0.6));return rockG(mergeGeos([[g,C(0xffffff)]]));}")
rep("p.getZ(i)+j[2]);}\n  return mergeGeos([[g,C(0xffffff)]]);}","p.getZ(i)+j[2]);}\n  return rockG(mergeGeos([[g,C(0xffffff)]]));}")
rep("list.push([g,C([0xffffff,0xdcd6cc,0xf2ece2,0xcfc8be][i])]);}\n  return mergeGeos(list);}","list.push([g,C([0xffffff,0xdcd6cc,0xf2ece2,0xcfc8be][i])]);}\n  const lg=mergeGeos(list);lg.userData.keep=0.8;return lg;}")
rep("const GEO={pine:pineGeo,","const kindOf=k=>()=>{const g=FINE[k]();g.userData.kind=k;return g;};const GEO=R.fine?Object.assign({snag:snagGeo},Object.fromEntries(Object.keys(CROWN).map(k=>[k,kindOf(k)]))):{pine:pineGeo,")
rep("scatter(juniperGeo(),mat,Math.round(4200*qmul)","scatter(R.fine?FINE.juniper():juniperGeo(),mat,Math.round((R.fine?2600:4200)*qmul)")
rep("scatter(juniperBigGeo(),mat,Math.round(3200*qmul)","scatter(R.fine?FINE.juniper():juniperBigGeo(),mat,Math.round(3200*qmul)")
rep("scatter(boulderGeo(),mat,Math.round(2400*qmul),()=>{","scatter(boulderGeo(),mat,Math.round((R.fine?3200:2400)*qmul),()=>{")
# 原本的路邊高草：玉山改淡一點、混一點綠
rep("if(h>3050)c.setRGB(0.5+y*0.2,0.6+y*0.12,0.3);return true;});","if(h>3050)c.setRGB(0.5+y*0.2,0.6+y*0.12,0.3);if(R.fine)c.setRGB(0.44+y*0.22,0.5+y*0.14,0.29+y*0.1);return true;});")
# 路面石塊可以指定大小
rep("for(const [t0,t1,tmul,tcol] of E.trailStones){","for(const [t0,t1,tmul,tcol,tsz] of E.trailStones){")
rep("const s=0.18+rnd()*rnd()*0.5;sc.set(s*(1+rnd()),s*0.5,s*(0.8+rnd()*0.6));ps.set(x,lv+0.02,-n);","const s=(0.18+rnd()*rnd()*0.5)*(tsz||1);sc.set(s*(1+rnd()),s*(tsz?0.7:0.5),s*(0.8+rnd()*0.6));ps.set(x,lv+(tsz?-0.01:0.02),-n);")
# 地表顏色：玉山的森林偏橄欖綠、高處偏褐
rep("function terrainColor(h,slope,x,n){if(R.biome!=='yushan')return ecoColor(h,slope,x,n);","if(R.fine){COL.low.setHex(0x66703f);COL.forest.setHex(0x4b5a35);COL.fir.setHex(0x465738);COL.bamboo.setHex(0x858a50);COL.shrub.setHex(0x5f6539);COL.scree.setHex(0x8d867b);COL.rock.setHex(0x74654f);COL.dark.setHex(0x5b5247);}\nfunction terrainColor(h,slope,x,n){if(R.biome!=='yushan')return ecoColor(h,slope,x,n);")
rep("  else if(h<3650)tmp.copy(COL.shrub)","  else if(R.fine&&h<3830){const st=snoise(x*0.02+11,n*0.05)*0.65+snoise(x*0.08,n*0.08+3)*0.35;tmp.copy(COL.shrub).lerp(COL.scree,Math.max(0,Math.min(1,(st-0.5)*5+(h-3640)/130)));}\n  else if(h<3650)tmp.copy(COL.shrub)")
# 擋土牆石紋：不規則石塊
rep("const wood=new THREE.MeshLambertMaterial({color:0x6b4b33})","""function rubbleTex(){const cv=document.createElement('canvas');cv.width=cv.height=256;const x=cv.getContext('2d');x.fillStyle='#4a463f';x.fillRect(0,0,256,256);seed=57;let y=0;
  while(y<256){const h=Math.min(256-y,9+rnd()*17);let cx=-rnd()*20;while(cx<256){const w=14+rnd()*44,v=Math.round(96+rnd()*52),ms=rnd()<0.14;x.fillStyle=ms?`rgb(${v-26},${v-17},${v-44})`:`rgb(${v+5},${v},${v-9})`;const j=()=>(rnd()-0.5)*4;x.beginPath();x.moveTo(cx+2+j(),y+1.5+j()*0.4);x.lineTo(cx+w-1+j(),y+1.5+j()*0.4);x.lineTo(cx+w-1+j(),y+h-1+j()*0.4);x.lineTo(cx+2+j(),y+h-1+j()*0.4);x.fill();cx+=w;}y+=h;}
  const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t;}
const wood=new THREE.MeshLambertMaterial({color:0x6b4b33})""")
rep("map:stoneTex(118),side","map:rubbleTex(),side")
rep("window.__yunbu={R,S,H,","window.__yunbu={info:()=>renderer.info.render,R,S,H,")
rep("diffuseColor.rgb*=mix(1.,0.62+0.8*smoothstep(0.32,0.78,bb),sc*0.9);","diffuseColor.rgb*=uDet>0.?mix(1.,0.8+0.4*smoothstep(0.3,0.75,bb),sc):mix(1.,0.62+0.8*smoothstep(0.32,0.78,bb),sc*0.9);")
rep("scatter(grassGeo(),mat2,Math.round(15000*qmul)","scatter(R.fine?FINE.reed():grassGeo(),mat2,Math.round((R.fine?7000:15000)*qmul)")
rep("scatter(fernGeo(),mat2,Math.round(2600*qmul)","scatter((g=>{if(R.fine)g.userData.keep=0.7;return g;})(fernGeo()),mat2,Math.round(2600*qmul)")
rep("c.setRGB(0.3+rnd()*0.08,0.5+rnd()*0.1,0.25);return true;});\n  // 玉山圓柏","c.setRGB(0.3+rnd()*0.08,0.5+rnd()*0.1,0.25);if(R.fine)c.setRGB(0.36+rnd()*0.08,0.43+rnd()*0.07,0.24);return true;});\n  // 玉山圓柏")
open(f,'w',encoding='utf8').write(s);print('ok b',len(s))
