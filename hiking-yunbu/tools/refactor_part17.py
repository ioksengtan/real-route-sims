#!/usr/bin/env python3
# 第 17 次：大叢圓柏（玉山 10.3K 街景左側那一片）
# 用法：python3 refactor_part17.py index.html　（接在 part16 之後）
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
# 1. 圓柏大叢：枝葉圖樣由程式畫出（不用照片），貼在一團團朝外的葉片上，內部是深色枝叢
rep("function coneTree(",r"""// 圓柏枝葉圖樣：一小段一小段往外長的鱗葉小枝，後暗前亮；透明處留深色
let JUNTEX=null;function junTex(){if(JUNTEX)return JUNTEX;const S=256,A=new Uint8Array(S*S*4),keep=seed;seed=211;for(let i=0;i<S*S;i++){A[i*4]=44;A[i*4+1]=48;A[i*4+2]=40;}
  const dot=(x,y,r,v)=>{const R2=r*r;for(let j=Math.floor(y-r);j<=y+r;j++)for(let i=Math.floor(x-r);i<=x+r;i++){const d=(i-x)**2+(j-y)**2;if(d>R2||i<1||j<1||i>S-2||j>S-2)continue;const k=(j*S+i)*4,e=v*(1.06-0.4*d/R2+0.14*((y-j)/r*-1));A[k]=Math.min(255,e*255);A[k+1]=Math.min(255,e*252);A[k+2]=Math.min(255,e*(208+v*20));A[k+3]=255;}};
  for(let n=0;n<620;n++){const z=n/620,a=rnd()*6.283,q=Math.sqrt(rnd())*(0.42-0.05*z)*S*(0.86+0.14*Math.sin(a*5+1)),x0=S/2+Math.cos(a)*q,y0=S/2+Math.sin(a)*q,b=a+(rnd()-0.5)*1.9,L=6+rnd()*8,v=0.34+0.5*z+rnd()*0.16;
    for(let t=0;t<=1;t+=0.12){const w=(1-t)*1.9+1.3,bx=x0+Math.cos(b)*L*t,by=y0+Math.sin(b)*L*t;dot(bx,by,w,v*(0.72+0.38*t));if(t>0.2&&t<0.9)for(const g of[-1,1])dot(bx+Math.cos(b+g*0.9)*3.8*(1-t*0.6),by+Math.sin(b+g*0.9)*3.8*(1-t*0.6),1.5,v*(0.8+0.36*t));}}
  seed=keep;const T=new THREE.DataTexture(A,S,S,THREE.RGBAFormat);T.wrapS=T.wrapT=THREE.RepeatWrapping;T.magFilter=THREE.LinearFilter;T.minFilter=THREE.LinearMipmapLinearFilter;T.generateMipmaps=true;T.anisotropy=2;T.needsUpdate=true;return JUNTEX=T;}
let JUNMAT=null;const junMat=()=>{if(JUNMAT)return JUNMAT;const m=LEAFMAT(),old=m.onBeforeCompile;m.map=junTex();m.side=THREE.FrontSide;m.extensions={derivatives:true};m.onBeforeCompile=sh=>{old(sh);
  // uv.x 大於 1.5 是內部枝叢：不透明；其餘依圖樣挖空
  sh.fragmentShader=sh.fragmentShader.replace('#include <map_fragment>','vec4 jt=texture2D(map,vMapUv);vec3 gn=normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition)));if(vMapUv.x<1.5&&(jt.a<0.42||abs(dot(gn,normalize(vViewPosition)))<0.3))discard;diffuseColor.rgb*=vMapUv.x<1.5?jt.rgb/max(jt.a,0.55)*1.02:jt.rgb*1.15;');};
  m.customProgramCacheKey=()=>'junmat';return JUNMAT=m;};
// 一大叢圓柏：半徑約 1、高約 1.15，外圍一團團枝葉高低錯落，底下露出灰白的枝幹
function junMass(lo){seed=lo?223:221;const P=[],N=[],K=[],U=[],col=new THREE.Color(),v3=(a,b,c)=>new THREE.Vector3(a,b,c);
  const vert=(p,n,k,u,w)=>{P.push(p.x,p.y,p.z);N.push(n.x,n.y,n.z);K.push(k[0],k[1],k[2]);U.push(u,w);};
  const core=(cx,cy,cz,r,sy,k0,det)=>{const g=new THREE.IcosahedronGeometry(1,det),a=g.attributes.position.array;for(let i=0;i<a.length;i+=9){const T=[0,1,2].map(j=>v3(a[i+j*3],a[i+j*3+1],a[i+j*3+2]));const f=v3(0,0,0).add(T[0]).add(T[1]).add(T[2]).normalize(),ax=Math.abs(f.y)>0.6;
      for(const t of T){const j=1+0.12*Math.sin(t.x*9+t.y*7+t.z*11+cx*5),k=k0*(0.5+0.5*(t.y*0.5+0.5));vert(v3(cx+t.x*r*j,Math.max(-0.12,cy+t.y*r*sy*j),cz+t.z*r*j),v3(t.x,t.y+0.35,t.z).normalize(),[k,k,k*0.94],3+(ax?t.x:t.x+t.z)*r*1.6+cx,1+(ax?t.z:t.y)*r*1.6+cy);}}};
  const M=lo?11:24;if(!lo)core(0,0.3,0,0.7,0.9,0.42,1);
  for(let i=0;i<M;i++){const t=(i+0.5)/M,y=1-t*1.06,h=Math.sqrt(Math.max(0,1-y*y)),a=i*2.4+rnd()*0.5,bump=0.68+rnd()*0.3,cx=Math.cos(a)*h*bump*0.86,cz=Math.sin(a)*h*bump*0.86,cy=0.14+Math.max(0,y)*0.74*(0.82+rnd()*0.3),r=(lo?0.44:0.3)+rnd()*0.1,o=v3(cx,(cy-0.1)*0.9,cz).normalize(),lum=0.8+rnd()*0.34;
    core(cx*0.93,cy-0.03,cz*0.93,r*(lo?1.0:0.86),0.78,(lo?0.92:0.6)*lum,lo?0:0);
    const C=lo?2:8;for(let j=0;j<C;j++){const u=1-1.7*(j+rnd()*0.6)/C,b=j*2.4+rnd(),w=Math.sqrt(Math.max(0,1-u*u)),d=v3(Math.cos(b)*w,u,Math.sin(b)*w).addScaledVector(o,0.8).normalize();
      // 葉片大致貼著團塊表面，再隨意傾斜，邊緣才會毛毛的
      const nn=v3(d.x+(rnd()-0.5)*0.9,d.y+(rnd()-0.5)*0.8+0.15,d.z+(rnd()-0.5)*0.9).normalize(),t1=v3(0,1,0).cross(nn).normalize(),t2=nn.clone().cross(t1),ro=rnd()*6.283,e1=t1.clone().multiplyScalar(Math.cos(ro)).addScaledVector(t2,Math.sin(ro)),e2=nn.clone().cross(e1),z=(lo?0.5:0.3)*(0.8+rnd()*0.45),p0=v3(cx+d.x*r*0.92,cy+d.y*r*0.8,cz+d.z*r*0.92);
      if(p0.y<0.02)continue;const kk=lum*(0.62+0.42*(d.y*0.5+0.5))*(0.72+0.34*Math.min(1,p0.y))*(0.9+rnd()*0.2),sn=v3(d.x,d.y*0.9+0.42,d.z).normalize(),q=(sx,sy)=>[p0.clone().addScaledVector(e1,z*sx).addScaledVector(e2,z*sy),sn,[kk,kk,kk*0.95],0.5+sx*0.5,0.5+sy*0.5];
      const A=q(-1,-1),B=q(1,-1),D=q(1,1),E=q(-1,1);vert(...A);vert(...B);vert(...D);vert(...A);vert(...D);vert(...E);}}
  // 露出的灰白枝幹
  if(!lo)for(let i=0;i<5;i++){const a=i*1.3+rnd(),x=Math.cos(a),z=Math.sin(a),g=new THREE.CylinderGeometry(0.014,0.034,1,5,1,true),A=v3(x*0.25,-0.05,z*0.25),B=v3(x*(0.95+rnd()*0.15),0.05+rnd()*0.22,z*(0.95+rnd()*0.15)),d=B.clone().sub(A),l=d.length();g.scale(1,l,1);g.translate(0,l/2,0);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(v3(0,1,0),d.normalize()));g.translate(A.x,A.y,A.z);
    const n=g.toNonIndexed(),p=n.attributes.position.array,m=n.attributes.normal.array;for(let j=0;j<p.length;j+=3)vert(v3(p[j],p[j+1],p[j+2]),v3(m[j],m[j+1],m[j+2]),[3.4,2.9,3.3],2.5,0.02);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));
  g.userData={far:900,mat:junMat(),late:true};if(!lo){g.userData.lo=junMass(true);g.userData.hi=11;g.userData.cell=13;g.userData.sink=0.45;}return g;}
function coneTree(""")
rep("      cellMeshes(geo,geo.userData.leaf?matL:mt,items,","""      // R.junZone:[公里,半徑]：這個範圍裡原本的小叢圓柏改用大叢的枝葉，位置不變
      if(R.junZone&&geo.userData.juni){const o=trailAt(kmToS(R.junZone[0])),r2=R.junZone[1]**2,z=[];for(let i=items.length-1;i>=0;i--){const it=items[i];if((it.x-o.x)**2+(it.z+o.n)**2<r2){it.c.multiplyScalar(1.35);it.c.b*=1.25;z.push(it);items.splice(i,1);}}if(z.length){const k=seed,g=junMass();seed=k;cellMeshes(g,g.userData.mat,z,g.userData.cell,g.userData.far);}}
      cellMeshes(geo,geo.userData.mat||(geo.userData.leaf?matL:mt),items,""")
rep("g.userData.hi=14;g.userData.sink=0.6;g.userData.keep=1.0;","g.userData.hi=14;g.userData.sink=0.6;g.userData.keep=1.0;g.userData.juni=true;")
rep("ledge:ledgeGeo,fern:fernGeo};","ledge:ledgeGeo,fern:fernGeo,junmass:junMass};")
# 2. 圓柏那一段的上坡側不放突出的岩板
rep("const flat=R.crag.flatFrom&&s>kmToS(R.crag.flatFrom)&&nt.d>2.4;","if(R.crag.bare&&s>kmToS(R.crag.bare[0])&&s<kmToS(R.crag.bare[1])&&sd===(R.crag.bare[2]||upSide(s)))return false;const flat=R.crag.flatFrom&&s>kmToS(R.crag.flatFrom)&&nt.d>2.4;")
# 3. 路邊植被可以指定固定在左側或右側（side:1 左、-1 右）
rep("sd=isUp?u:-u,r=HW+o0+Math.pow(rnd(),1.4)*(o1-o0);","sd=w.side||(isUp?u:-u),r=HW+o0+Math.pow(rnd(),1.4)*(o1-o0);")
rep("im.computeBoundingSphere();im.visible=false;forest.add(im);return im;};","im.computeBoundingSphere();im.visible=false;if(g.userData.late)im.userData.late=true;forest.add(im);return im;};")
# 圓柏最後畫、近的先畫，被擋住的部分不用重算
rep("c.im.visible=d<c.far*c.far&&d>=c.near*c.near;}","c.im.visible=d<c.far*c.far&&d>=c.near*c.near;if(c.im.userData.late)c.im.renderOrder=1+Math.sqrt(d)*0.001;}")
open(p,'w',encoding='utf8').write(s)
