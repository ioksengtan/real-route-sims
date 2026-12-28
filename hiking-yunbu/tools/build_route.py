"""產生一條（或一組）路線的地形＋步道資料。
用法：python3 build_route.py routes/hehuan.json 圖磚快取資料夾 輸出.js
設定檔欄位：
  id, origin [lon,lat]（區域座標原點）
  detail: {bbox:[lon0,lat0,lon1,lat1], dx:公尺, z:圖磚層級}
  far:    {bbox:[...], dx, z}
  peaks:  [[lon,lat,正確海拔,半徑m]]  ← DEM 削掉山頂時補正（可省略）
  trails: {key:{waypoints:[[名稱,lat,lon,官方K數],...], via:[[lat,lon],...]可省略}}
地形：AWS Open Data Terrain Tiles（terrarium）。步道：里程點之間在 DEM 上依坡度找路（A*）。
"""
import math, json, base64, heapq, sys, os, subprocess
import numpy as np
from PIL import Image
cfg=json.load(open(sys.argv[1])); T=sys.argv[2]; OUT=sys.argv[3]
LON0,LAT0=cfg['origin']
KX=111320*math.cos(math.radians(LAT0)); KY=110574
def tilexy(lon,lat,z):
    n=2**z; return (lon+180)/360*n*256,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n*256
cache={}
def tile(z,x,y):
    k=(z,x,y)
    if k not in cache:
        p=f"{T}/{z}_{x}_{y}.png"
        if not os.path.exists(p) or os.path.getsize(p)<100:
            subprocess.run(["curl","-s","-m","60","-o",p,f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"],check=True)
        a=np.asarray(Image.open(p).convert('RGB')).astype(np.float64)
        cache[k]=a[:,:,0]*256+a[:,:,1]+a[:,:,2]/256-32768
    return cache[k]
def px(z,X,Y): return tile(z,X//256,Y//256)[Y%256,X%256]
def elev(z,lon,lat):
    X,Y=tilexy(lon,lat,z); X-=.5;Y-=.5
    x0,y0=int(math.floor(X)),int(math.floor(Y)); fx,fy=X-x0,Y-y0
    return (px(z,x0,y0)*(1-fx)*(1-fy)+px(z,x0+1,y0)*fx*(1-fy)+px(z,x0,y0+1)*(1-fx)*fy+px(z,x0+1,y0+1)*fx*fy)
def toLL(x,n): return LON0+x/KX, LAT0+n/KY
def toXN(lon,lat): return (lon-LON0)*KX,(lat-LAT0)*KY
def mkgrid(g):
    lo0,la0,lo1,la1=g['bbox']; dx=g['dx']; z=g['z']
    xa,na=toXN(lo0,la0); xb,nb=toXN(lo1,la1)
    w=int((xb-xa)/dx)+1; h=int((nb-na)/dx)+1
    A=np.zeros((h,w))
    for j in range(h):
        for i in range(w):
            lon,lat=toLL(xa+i*dx,na+j*dx); A[j,i]=elev(z,lon,lat)
    return dict(x0=xa,n0=na,dx=dx,w=w,h=h,z=z,A=A)
DG=mkgrid(cfg['detail']); FG=mkgrid(cfg['far'])
def despike(A,th):  # 個別圖磚偶爾有整列壞值：和 3x3 中位數差太多的點換成中位數
    P=np.pad(A,1,mode='edge');S=np.stack([P[j:j+A.shape[0],i:i+A.shape[1]] for j in range(3) for i in range(3)]);M=np.median(S,axis=0)
    bad=np.abs(A-M)>th;A[bad]=M[bad];return int(bad.sum())
for G in (DG,FG):
    for _ in range(3):
        nb=despike(G['A'],max(300,8*G['dx']))
        if nb: print('despike',nb)
D=DG['A']; dx=DG['dx']; w,h=DG['w'],DG['h']; xa,na=DG['x0'],DG['n0']
for lon,lat,el,r in cfg.get('peaks',[]):
    sx,sn=toXN(lon,lat); cur=elev(DG['z'],lon,lat)
    for j in range(h):
        for i in range(w):
            d2=(xa+i*dx-sx)**2+(na+j*dx-sn)**2
            D[j,i]+=(el-cur)*math.exp(-d2/(2*r**2))
    print('peak fix',lon,lat,round(cur),'->',el)
for lk in cfg.get('lakes',[]):  # 湖：多邊形內壓低成湖床，遊戲裡在 level 畫水面
    poly=np.array([toXN(lon,lat) for lat,lon in lk['poly']])
    XX,NN=np.meshgrid(xa+np.arange(w)*dx,na+np.arange(h)*dx);inside=np.zeros((h,w),bool)
    for k in range(len(poly)):  # 射線法判斷點在多邊形內
        (x1,y1),(x2,y2)=poly[k],poly[(k+1)%len(poly)]
        cond=((y1>NN)!=(y2>NN))&(XX<(x2-x1)*(NN-y1)/((y2-y1)+1e-12)+x1);inside^=cond
    D[inside]=np.minimum(D[inside],lk['level']-lk.get('depth',3))
    ring=inside.copy()
    for _ in range(3):ring=ring|np.roll(ring,1,0)|np.roll(ring,-1,0)|np.roll(ring,1,1)|np.roll(ring,-1,1)
    for _ in range(3):
        B=(D+np.roll(D,1,0)+np.roll(D,-1,0)+np.roll(D,1,1)+np.roll(D,-1,1))/5;D[ring]=B[ring]
    D[inside]=np.minimum(D[inside],lk['level']-0.5);print('lake cells',int(inside.sum()))
for sm in cfg.get('smooth_high',[]):  # 高處的緩坡（草原、寬稜）：濾掉高程資料的雜訊。[最低海拔, 漸變幾公尺, 半徑幾公尺]
    h0,fade,sg=sm;k=int(3*sg/dx)+1;t=np.arange(-k,k+1)*dx;g=np.exp(-t*t/(2*sg*sg));g/=g.sum()
    P=np.pad(D,k,mode='edge');P=np.apply_along_axis(lambda v:np.convolve(v,g,mode='valid'),1,P);P=np.apply_along_axis(lambda v:np.convolve(v,g,mode='valid'),0,P)
    gy,gx=np.gradient(P,dx);sl=np.hypot(gx,gy);wt=np.clip((D-h0)/fade,0,1)*np.clip((0.95-sl)/0.35,0,1);D[:]=D*(1-wt)+P*wt
    print('smooth_high',sm,'max change',round(float(np.abs((P-D)*1).max()),1))
mn=float(D.min()); OFF=0
if mn<0: OFF=-mn  # 低於海平面（極少見）
print('detail',w,h,'far',FG['w'],FG['h'],'min',round(mn),'max',round(float(D.max())))
def H(i,j): return D[j,i]
def astar(a,b,pad):
    sa=(round(a[0]),round(a[1])); sb=(round(b[0]),round(b[1]))
    dist={sa:0}; prev={}; pq=[(0,sa)]
    lo_i=max(1,min(sa[0],sb[0])-pad); hi_i=min(w-2,max(sa[0],sb[0])+pad)
    lo_j=max(1,min(sa[1],sb[1])-pad); hi_j=min(h-2,max(sa[1],sb[1])+pad)
    while pq:
        d,u=heapq.heappop(pq)
        if u==sb: break
        if d>dist[u]: continue
        for di in(-1,0,1):
            for dj in(-1,0,1):
                if di==dj==0: continue
                v=(u[0]+di,u[1]+dj)
                if not(lo_i<=v[0]<=hi_i and lo_j<=v[1]<=hi_j): continue
                L=math.hypot(di,dj)*dx; g=abs(H(*v)-H(*u))/L
                nd=d+L*(1+(g/0.12)**2*0.6)
                if nd<dist.get(v,1e18): dist[v]=nd; prev[v]=u; heapq.heappush(pq,(nd,v))
    path=[sb]
    while path[-1]!=sa: path.append(prev[path[-1]])
    return path[::-1]
def g2(lat,lon):
    x,n=toXN(lon,lat); return ((x-xa)/dx,(n-na)/dx)
trails={}
for key,tc in cfg['trails'].items():
    WP=tc['waypoints']
    mode=tc.get('mode','astar')
    if mode=='line':  # 直接用給定的點（例如官方軌跡或道路），不找路
        pts=[g2(p[0],p[1]) for p in tc['line']]
        P=np.array(pts,dtype=float)
    else:
        nodes=[]
        for i,wp in enumerate(WP):
            nodes.append(g2(wp[1],wp[2]))
            for v in tc.get('via',{}).get(str(i),[]): nodes.append(g2(v[0],v[1]))
        full=[]
        pad=max(8,int(320/dx))
        for k in range(len(nodes)-1):
            p=astar(nodes[k],nodes[k+1],pad)
            if full: p=p[1:]
            full+=p
        P=np.array(full,dtype=float)
    for _ in range(int(tc.get('smooth',6))):
        Q=P.copy(); Q[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4; P=Q
    XY=P*dx+np.array([xa,na])
    seg=np.hypot(*np.diff(XY,axis=0).T); s=np.concatenate([[0],np.cumsum(seg)])
    STP=float(tc.get("step",4)); S=np.arange(0,s[-1],STP); RX=np.interp(S,s,XY[:,0]); RN=np.interp(S,s,XY[:,1])
    print(key,'trail length m',round(s[-1]))
    wpout=[]; last=0
    for (name,lat,lon,k) in WP:
        x,n=toXN(lon,lat); d=(RX-x)**2+(RN-n)**2; d[:last]=1e18; i=int(np.argmin(d)); last=i
        ii=int(round((n-na)/dx)); jj=int(round((x-xa)/dx))
        wpout.append({"name":name,"km":k,"s":round(float(S[i]),1),"x":round(float(RX[i]),1),"n":round(float(RN[i]),1)})
        print('  ',name,k,'map',round(S[i]/1000,2),'km  dem',round(float(D[min(h-1,max(0,ii)),min(w-1,max(0,jj))])),'snap',round(math.sqrt(d[i])),'m')
    cv=tc.get('carve')  # 地圖解析度描不出之字坡時，沿步道把地形削成平順的坡（像開出的步道路基）
    if cv:
        def bil(x,n):
            i=(x-xa)/dx;j=(n-na)/dx;i0=np.clip(np.floor(i).astype(int),0,w-2);j0=np.clip(np.floor(j).astype(int),0,h-2);fx=i-i0;fy=j-j0
            return D[j0,i0]*(1-fx)*(1-fy)+D[j0,i0+1]*fx*(1-fy)+D[j0+1,i0]*(1-fx)*fy+D[j0+1,i0+1]*fx*fy
        Z=bil(RX,RN);k=max(1,int(cv.get('win',80)/4));ker=np.ones(2*k+1)/(2*k+1)
        Zs=np.convolve(np.pad(Z,k,mode='edge'),ker,mode='valid')
        r0=cv.get('r',3.0);r1=r0+cv.get('blend',10.0)
        XX=xa+np.arange(w)*dx;NN=na+np.arange(h)*dx;GX,GN=np.meshgrid(XX,NN)
        best=np.full((h,w),1e9);bz=np.zeros((h,w))
        for c in range(0,len(RX),200):
            px_,pn_,pz=RX[c:c+200],RN[c:c+200],Zs[c:c+200]
            m=(GX>px_.min()-r1)&(GX<px_.max()+r1)&(GN>pn_.min()-r1)&(GN<pn_.max()+r1)
            if not m.any():continue
            gx,gn=GX[m],GN[m];d=np.hypot(gx[:,None]-px_[None],gn[:,None]-pn_[None]);a=d.argmin(1);dm=d[np.arange(len(a)),a]
            bb=best[m];upd=dm<bb;bb[upd]=dm[upd];best[m]=bb;zz=bz[m];zz[upd]=pz[a[upd]];bz[m]=zz
        wgt=np.clip((r1-best)/(r1-r0),0,1);D[:]=D*(1-wgt)+bz*wgt
        g=np.abs(np.diff(Zs[::5]))/20;print('  carve max grade',round(float(g.max()),2),'mean',round(float(g.mean()),2))
    trails[key]={**({"step":STP} if "step" in tc else {}),"trail":[[round(float(a),1),round(float(b),1)] for a,b in zip(RX,RN)],"waypoints":wpout}
def gout(G,A):  # 每格 16 位元：高度範圍超過 6553 m（例如聖母峰一帶）就降成 0.2 m 或 0.5 m 精度
    A=np.maximum(A,-OFF); rng=float(A.max())+OFF; sc=10 if rng<6550 else (5 if rng<13100 else 2)
    o={"x0":G['x0'],"n0":G['n0'],"dx":G['dx'],"w":G['w'],"h":G['h'],"b64":base64.b64encode(np.clip(np.round((A+OFF)*sc),0,65535).astype('<u2').tobytes()).decode(),"off":OFF}
    if sc!=10: o["sc"]=sc
    return o
data={"origin":[LON0,LAT0],"detail":gout(DG,D),"far":gout(FG,np.maximum(FG['A'],-OFF)),"trails":trails}
open(OUT,'w').write('(window.YUNBU_DATA=window.YUNBU_DATA||{})['+json.dumps(cfg['id'])+']='+json.dumps(data,separators=(',',':'))+';\n')
print('wrote',OUT,os.path.getsize(OUT))
