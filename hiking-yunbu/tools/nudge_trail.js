// 步道微調：DEM 是 20 m 格，描線落在格子上會忽高忽低。沿垂直方向最多移 12 m，讓高度貼近平順的坡度。
// 用法：node nudge_trail.js data.js（直接改寫）
const fs=require('fs');const f=process.argv[2];global.window={};require(f);const D=window.YUSHAN_DATA,g=D.detail,b=Buffer.from(g.b64,'base64'),sc=g.sc||10,off=g.off||0,A=i=>b.readUInt16LE(2*i)/sc-off;
const H=(x,n)=>{const fx=(x-g.x0)/g.dx,fy=(n-g.n0)/g.dx,i=fx|0,j=fy|0,u=fx-i,v=fy-j;return (A(j*g.w+i)*(1-u)+A(j*g.w+i+1)*u)*(1-v)+(A((j+1)*g.w+i)*(1-u)+A((j+1)*g.w+i+1)*u)*v};
const T=D.trail,N=T.length,h=T.map(p=>H(...p));
const sm=(a,w)=>a.map((_,i)=>{let s=0,k=0;for(let j=Math.max(0,i-w);j<=Math.min(N-1,i+w);j++){const q=1-Math.abs(j-i)/(w+1);s+=a[j]*q;k+=q}return s/k});
let tg=sm(h,35);const t2=sm(h,75),gr=a=>a.map((v,i)=>{const p=Math.max(0,i-5),q=Math.min(N-1,i+5);return Math.abs(a[q]-a[p])/((q-p)*2)});
{const g1=sm(gr(tg).map(x=>Math.max(0,Math.min(1,(x-0.4)/0.15))),15);tg=sm(tg.map((v,i)=>v+(t2[i]-v)*Math.min(1,g1[i]*1.5)),10);}
// 兩端固定
for(let i=0;i<40;i++){const u=i/40;tg[i]=h[0]+(tg[i]-h[0])*u;tg[N-1-i]=h[N-1]+(tg[N-1-i]-h[N-1])*u;}
const nm=T.map((_,i)=>{const a=T[Math.max(0,i-8)],c=T[Math.min(N-1,i+8)],l=Math.hypot(c[0]-a[0],c[1]-a[1])||1;return[-(c[1]-a[1])/l,(c[0]-a[0])/l]});
// 之字坡：旁邊有另一段步道時少移一點
const lim=T.map((p,i)=>{let d=99;for(let j=0;j<N;j+=3)if(Math.abs(j-i)>18)d=Math.min(d,Math.hypot(T[j][0]-p[0],T[j][1]-p[1]));return Math.min(12,Math.max(1,(d-5)*0.4))*Math.min(1,i/25,(N-1-i)/25)*(q=>Math.max(0.1,Math.min(1,(q-0.8)/0.15)))((()=>{const a=Math.max(0,i-9),c=Math.min(N-1,i+9);return Math.hypot(T[c][0]-T[a][0],T[c][1]-T[a][1])/((c-a)*2)})())});
const O=[];for(let o=-12;o<=12;o++)O.push(o);const M=O.length;let c=O.map(o=>o?1e9:0);const bk=[];
for(let i=1;i<N;i++){const nc=[],bb=[];for(let k=0;k<M;k++){const o=O[k];let loc=1e9;if(Math.abs(o)<=lim[i]+0.01)loc=Math.pow(H(T[i][0]+nm[i][0]*o,T[i][1]+nm[i][1]*o)-tg[i],2)+0.02*o*o;let m=1e18,mk=k;for(let z=-1;z<=1;z++){const q=k+z;if(q<0||q>=M)continue;const v=c[q]+z*z*12;if(v<m){m=v;mk=q}}nc.push(m+loc);bb.push(mk)}c=nc;bk.push(bb);}
let k=O.indexOf(0);const sh=Array(N);for(let i=N-1;i>=0;i--){sh[i]=O[k];if(i)k=bk[i-1][k];}
const ss=sm(sh,8);let P=T.map((p,i)=>[p[0]+nm[i][0]*ss[i],p[1]+nm[i][1]*ss[i]]);
{const X=sm(P.map(p=>p[0]),4),Y=sm(P.map(p=>p[1]),4);P=P.map((p,i)=>i<5||i>N-6?p:[X[i],Y[i]]);}
// 重新取樣 2 m，里程點用索引比例對回去
const out=[P[0]],map=[0];let last=P[0];const idx=new Array(N).fill(0);for(let i=1;i<N;i++){let d=Math.hypot(P[i][0]-last[0],P[i][1]-last[1]);while(d>=2){const t=2/d;last=[last[0]+(P[i][0]-last[0])*t,last[1]+(P[i][1]-last[1])*t];out.push(last);d=Math.hypot(P[i][0]-last[0],P[i][1]-last[1]);}idx[i]=out.length-1;}
out[out.length-1]=P[N-1];idx[N-1]=out.length-1;
for(const w of D.waypoints){const i=idx[Math.min(N-1,Math.round(w.s/2))];w.s=i*2;w.x=+out[i][0].toFixed(1);w.n=+out[i][1].toFixed(1);}
D.trail=out.map(p=>[+p[0].toFixed(1),+p[1].toFixed(1)]);
const h2=D.trail.map(p=>H(...p));const stat=(a)=>{const s=a.map((_,i)=>{let t=0,k=0;for(let j=Math.max(0,i-15);j<=Math.min(a.length-1,i+15);j++){t+=a[j];k++}return t/k}),G=s.map((v,i)=>i<5?0:Math.abs(v-s[i-5])/10),dv=s.map((v,i)=>v-a[i]);return `max ${Math.max(...G).toFixed(2)} >0.6:${G.filter(x=>x>.6).length} >0.45:${G.filter(x=>x>.45).length} dev ${Math.min(...dv).toFixed(1)}..${Math.max(...dv).toFixed(1)}`};
console.log('前',stat(h));console.log('後',stat(h2),'點數',out.length,'最大位移',Math.max(...ss.map(Math.abs)).toFixed(1),'平均',(ss.reduce((a,b)=>a+Math.abs(b),0)/N).toFixed(1));
fs.writeFileSync(f,'window.YUSHAN_DATA='+JSON.stringify(D)+';');
