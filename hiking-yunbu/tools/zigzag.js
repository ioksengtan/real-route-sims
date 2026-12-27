/* ===== 之字坡：依官方里程把陡坡改成之字形 ===== */
// 地圖解析度（10–20 m 格）描不出之字坡，A* 找出的路常直衝坡面，地圖距離也比官方短。
// 這裡在每段里程點之間，把多出來的官方里程分配到陡的地方，改成之字形；坡越陡、彎越多。
// R.zigzag：false 關掉；{a:腿距(m), max:最大倍數, minG:最緩目標坡度, amp:最大擺幅(m)}
function makeSwitchbacks(raw,wps,opt){
  const o=Object.assign({a:18,max:3.4,minG:0.07,amp:38,near:30},opt||{});
  const N=raw.length,RS=4;const cx=raw.map(p=>p[0]),cn=raw.map(p=>p[1]);
  // 密集中心線（0.5 m）
  const DS=0.5,M=Math.floor((N-1)*RS/DS)+1,X=new Float64Array(M),Nn=new Float64Array(M);
  for(let j=0;j<M;j++){const f=j*DS/RS,i=Math.min(N-2,Math.floor(f)),u=f-i;X[j]=cx[i]+(cx[i+1]-cx[i])*u;Nn[j]=cn[i]+(cn[i+1]-cn[i])*u;}
  const hc=new Float64Array(M);for(let j=0;j<M;j++)hc[j]=H(X[j],Nn[j]);
  // 平滑後的法向量（±20 m）
  const PX=new Float64Array(M),PN=new Float64Array(M),K=40;
  for(let j=0;j<M;j++){const a=Math.max(0,j-K),b=Math.min(M-1,j+K);let dx=X[b]-X[a],dn=Nn[b]-Nn[a];const l=Math.hypot(dx,dn)||1;PX[j]=-dn/l;PN[j]=dx/l;}
  // 擺動方向沿等高線（垂直地形坡向），每 8 m 算一次，±24 m 平均；和步道夾角太小就不擺
  const okDir=new Float64Array(M),ae=new Float64Array(M).fill(o.a);
  {const gx=[],gn=[];for(let j=0;j<M;j+=16){const e=12;gx.push((H(X[j]+e,Nn[j])-H(X[j]-e,Nn[j]))/(2*e));gn.push((H(X[j],Nn[j]+e)-H(X[j],Nn[j]-e))/(2*e));}
   for(let j=0;j<M;j++){const c=j/16;let sx=0,sn=0;for(let q=Math.max(0,Math.floor(c)-3);q<=Math.min(gx.length-1,Math.ceil(c)+3);q++){sx+=gx[q];sn+=gn[q];}
     const gl=Math.hypot(sx,sn);if(gl<1e-6){okDir[j]=0;continue;}let ux=-sn/gl,un=sx/gl;if(ux*PX[j]+un*PN[j]<0){ux=-ux;un=-un;}
     const tx=PN[j],tn=-PX[j],cs=Math.abs(ux*tx+un*tn);okDir[j]=cs<0.86?1:Math.max(0,(0.94-cs)/0.08);ae[j]=o.a*Math.min(2,Math.max(1,0.85/Math.sqrt(Math.max(0.01,1-cs*cs))));PX[j]=ux;PN[j]=un;}}
  // 坡度（±16 m），再平滑
  const g0=new Float64Array(M),G=new Float64Array(M);
  for(let j=0;j<M;j++){const a=Math.max(0,j-32),b=Math.min(M-1,j+32);g0[j]=Math.abs(hc[b]-hc[a])/Math.max(1,(b-a)*DS);}
  {let acc=0;const W=24;const cs=new Float64Array(M+1);for(let j=0;j<M;j++)cs[j+1]=cs[j]+g0[j];for(let j=0;j<M;j++){const a=Math.max(0,j-W),b=Math.min(M,j+W+1);G[j]=(cs[b]-cs[a])/(b-a);}}
  // 每段里程點之間的伸長倍數 m
  const m=new Float64Array(M).fill(1);const segs=[];
  const wj=wps.map(w=>Math.round(w.s/DS));
  for(let k=0;k<wps.length-1;k++){const ja=wj[k],jb=wj[k+1];const Lm=(jb-ja)*DS,Lo=(wps[k+1].km-wps[k].km)*1000;
    const T=Math.min(Lo,Lm*o.max);segs.push({ja,jb,Lm,T});if(!(T>Lm*1.04+10))continue;
    const nz=Math.round(o.near/DS),mask=j=>Math.min(1,Math.max(0,(Math.min(j-ja,jb-j)-nz)/nz));
    const F=gt=>{let s=0;for(let j=ja;j<jb;j++){const mm=Math.min(o.max+0.6,Math.max(1,G[j]/gt));s+=DS*(1+(mm-1)*mask(j));}return s;};
    let lo=o.minG,hi=2;if(F(lo)<T)hi=lo;else for(let it=0;it<40;it++){const mid=(lo+hi)/2;if(F(mid)>T)lo=mid;else hi=mid;}
    const gt=hi;for(let j=ja;j<jb;j++){const mm=Math.min(o.max+0.6,Math.max(1,G[j]/gt));m[j]=1+(mm-1)*mask(j);}
    segs[segs.length-1].gt=gt;}
  // 平滑 m（±20 m）
  {const cs=new Float64Array(M+1);for(let j=0;j<M;j++)cs[j+1]=cs[j]+m[j];const W=40;for(let j=0;j<M;j++){const a=Math.max(0,j-W),b=Math.min(M,j+W+1);m[j]=(cs[b]-cs[a])/(b-a);}}
  const amp0=new Float64Array(M);for(let j=0;j<M;j++)amp0[j]=m[j]<1.06?0:Math.min(o.amp,ae[j]*Math.sqrt(m[j]*m[j]-1)/2)*okDir[j];
  {const cs=new Float64Array(M+1);for(let j=0;j<M;j++)cs[j+1]=cs[j]+amp0[j];const W=24;for(let j=0;j<M;j++){const a=Math.max(0,j-W),b=Math.min(M,j+W+1);amp0[j]=(cs[b]-cs[a])/(b-a);}}
  // 地形限制：側邊高度差太大（稜線、溪溝、橫切坡）就縮小擺幅；也避開地標與網格邊緣
  const lim=new Float64Array(M);const marks=(opt&&opt.avoid)||[];
  for(let j=0;j<M;j+=4){let A=o.amp;if(m[j]<1.06||okDir[j]<=0){lim[j]=0;continue;}
    for(let t=0;t<14&&A>1;t++){let ok=true;for(const sd of[-1,1])for(const f of[0.5,1]){const x=X[j]+PX[j]*A*f*sd,n=Nn[j]+PN[j]*A*f*sd;
        if(x<DET.x0+60||x>detX1-60||n<DET.n0+60||n>detN1-60){ok=false;break;}
        if(Math.abs(H(x,n)-hc[j])>0.3*A*f+2)ok=false;for(const mk of marks)if((x-mk.x)**2+(n-mk.n)**2<mk.r*mk.r)ok=false;}
      if(ok)break;A*=0.82;}
    lim[j]=A<2?0:A;}
  for(let j=0;j<M;j++)if(j%4){const a=j-j%4,b=Math.min(M-1,a+4);lim[j]=Math.min(lim[a],lim[b]);}
  // 限制也要平滑（取 ±15 m 內最小值再平均），避免擺幅忽大忽小
  {const W=20,tmp=new Float64Array(M);for(let j=0;j<M;j++){let v=1e9;for(let q=Math.max(0,j-W);q<=Math.min(M-1,j+W);q+=3)v=Math.min(v,lim[q]);tmp[j]=v;}
   const cs=new Float64Array(M+1);for(let j=0;j<M;j++)cs[j+1]=cs[j]+tmp[j];for(let j=0;j<M;j++){const a=Math.max(0,j-W),b=Math.min(M,j+W+1);lim[j]=(cs[b]-cs[a])/(b-a);}}
  const scale=new Float64Array(M).fill(1),kill=new Float64Array(M).fill(1);
  const kk=0.985,ak=Math.asin(kk);let QX,QN,QS,AF;
  function build(){QX=new Float64Array(M);QN=new Float64Array(M);QS=new Float64Array(M);
    // 擺幅：小於 4 m 或連續不到一個半腿距的不做，免得出現鋸齒
    AF=new Float64Array(M);for(let j=0;j<M;j++){const A=Math.min(amp0[j]*scale[j],lim[j])*kill[j];AF[j]=A<4?0:A;}
    for(let j=0;j<M;){if(AF[j]<=0){j++;continue;}let e=j;while(e<M&&AF[e]>0)e++;let need=0;for(let q=j;q<e;q++)need+=DS/ae[q];if(need<2.2)for(let q=j;q<e;q++)AF[q]=0;
      else{const r=Math.round(10/DS);for(let q=0;q<r&&j+q<e;q++){const w=q/r;AF[j+q]*=w;AF[e-1-q]*=w;}}j=e;}
    let ph=0;for(let j=0;j<M;j++){const A=AF[j];
      // 相位只在有擺幅的地方前進，每段從 0 開始，路線兩端接回中心線
      if(A>0.3)ph+=Math.PI*DS/ae[j];else ph=Math.round(ph/Math.PI)*Math.PI;
      const off=A*Math.asin(kk*Math.sin(ph))/ak;QX[j]=X[j]+PX[j]*off;QN[j]=Nn[j]+PN[j]*off;}
    for(let j=1;j<M;j++)QS[j]=QS[j-1]+Math.hypot(QX[j]-QX[j-1],QN[j]-QN[j-1]);}
  // 依官方里程調整擺幅，並檢查各段之字坡有沒有互相重疊
  for(let it=0;it<7;it++){build();
    for(const sg of segs){if(!(sg.T>sg.Lm*1.04+10))continue;const L=QS[sg.jb]-QS[sg.ja];const need=sg.T-sg.Lm,got=L-sg.Lm;if(got<1)continue;
      const r=Math.max(0.6,Math.min(1.6,need/got));for(let j=sg.ja;j<sg.jb;j++)scale[j]=Math.min(2.4,scale[j]*Math.sqrt(r));}
  }
  for(let it=0;it<4;it++){build();
    // 重疊：相距 < 3.5 m 但沿路距離 > 25 m 的兩點
    const C=8,hm=new Map();for(let j=0;j<M;j+=4){const k=Math.floor(QX[j]/C)+','+Math.floor(QN[j]/C);(hm.get(k)||hm.set(k,[]).get(k)).push(j);}
    let bad=0;for(let j=0;j<M;j+=4){const cxx=Math.floor(QX[j]/C),cnn=Math.floor(QN[j]/C);
      for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const l=hm.get((cxx+a)+','+(cnn+b));if(!l)continue;
        for(const q of l){if(q<=j)continue;if(QS[q]-QS[j]<25)continue;if((QX[q]-QX[j])**2+(QN[q]-QN[j])**2<3.5*3.5){bad++;for(const z of[j,q])for(let y=Math.max(0,z-60);y<Math.min(M,z+60);y++)kill[y]*=0.97;}}}}
    if(!bad)break;}
  build();
  // 以 2 m 重新取樣
  const out=[],amp=[];const L=QS[M-1];let j=0;
  for(let s=0;s<=L;s+=2){while(j<M-2&&QS[j+1]<s)j++;const u=(s-QS[j])/Math.max(1e-6,QS[j+1]-QS[j]);out.push([QX[j]+(QX[j+1]-QX[j])*u,QN[j]+(QN[j+1]-QN[j])*u]);amp.push(AF[j]);}
  wps.forEach((w,k)=>{const q=wj[k];w.s=QS[Math.min(M-1,q)];w.x=QX[Math.min(M-1,q)];w.n=QN[Math.min(M-1,q)];});
  return{pts:out,amp,segs:segs.map(s=>({Lm:Math.round(s.Lm),T:Math.round(s.T),got:Math.round(QS[s.jb]-QS[s.ja]),gt:s.gt&&+s.gt.toFixed(2)}))};}
