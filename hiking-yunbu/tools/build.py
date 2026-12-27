import math, json, base64, heapq, sys
import numpy as np
from PIL import Image
T=sys.argv[1]; OUT=sys.argv[2]
LON0,LAT0=120.93,23.47
KX=111320*math.cos(math.radians(LAT0)); KY=110574
def tilexy(lon,lat,z):
    n=2**z; return (lon+180)/360*n*256,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n*256
cache={}
def tile(z,x,y):
    k=(z,x,y)
    if k not in cache:
        a=np.asarray(Image.open(f"{T}/{z}_{x}_{y}.png").convert('RGB')).astype(np.float64)
        cache[k]=a[:,:,0]*256+a[:,:,1]+a[:,:,2]/256-32768
    return cache[k]
def px(z,X,Y):
    return tile(z,X//256,Y//256)[Y%256,X%256]
def elev(z,lon,lat):
    X,Y=tilexy(lon,lat,z); X-=.5;Y-=.5
    x0,y0=int(math.floor(X)),int(math.floor(Y)); fx,fy=X-x0,Y-y0
    return (px(z,x0,y0)*(1-fx)*(1-fy)+px(z,x0+1,y0)*fx*(1-fy)+px(z,x0,y0+1)*(1-fx)*fy+px(z,x0+1,y0+1)*fx*fy)
def toLL(x,n): return LON0+x/KX, LAT0+n/KY
def toXN(lon,lat): return (lon-LON0)*KX,(lat-LAT0)*KY
def grid(z,x0,n0,dx,w,h):
    g=np.zeros((h,w))
    for j in range(h):
        for i in range(w):
            lon,lat=toLL(x0+i*dx,n0+j*dx); g[j,i]=max(0,elev(z,lon,lat))
    return g
# detail: x,n in metres; rows go north->? row j = n0 + j*dx (south to north)
dx=20
xa,na=toXN(120.884,23.444); xb,nb=toXN(120.976,23.496)
w=int((xb-xa)/dx)+1; h=int((nb-na)/dx)+1
D=grid(13,xa,na,dx,w,h)
fdx=300
fxa,fna=toXN(120.56,23.17); fxb,fnb=toXN(121.33,23.78)
fw=int((fxb-fxa)/fdx)+1; fh=int((fnb-fna)/fdx)+1
F=grid(10,fxa,fna,fdx,fw,fh)
sx,sn=toXN(120.95727,23.470018)
cur=elev(13,120.95727,23.470018)
for j in range(h):
    for i in range(w):
        d2=((xa+i*dx-sx)**2+(na+j*dx-sn)**2)
        D[j,i]+= (3952-cur)*math.exp(-d2/(2*70**2))
print('detail',w,h,'far',fw,fh, 'max',D.max())
WP=[("塔塔加登山口",23.475793,120.90017,0),("0.5K",23.473772,120.90500,.5),("1K",23.474370,120.90573,1),("1.5K",23.472763,120.90926,1.5),("2K",23.471086,120.91269,2),("前峰登山口",23.470603,120.91801,2.7),("4K",23.470118,120.92494,4),("4.5K",23.466735,120.92690,4.5),("白木林",23.463969,120.93049,5),("排雲山莊",23.466506,120.94971,8.5),("距主峰1.9K",23.466733,120.95259,9.0),("主南叉路口",23.466868,120.95396,9.5),("距主峰1.4K",23.467393,120.95425,9.5),("距主峰0.9K",23.468668,120.95521,10.0),("距主峰0.4K",23.469624,120.95611,10.5),("風口",23.470395,120.95599,10.7),("玉山主峰",23.470018,120.95727,10.9)]
pts=[]
for name,lat,lon,k in WP:
    x,n=toXN(lon,lat); pts.append(((x-xa)/dx,(n-na)/dx))
def H(i,j): return D[j,i]
def astar(a,b):
    sa=(round(a[0]),round(a[1])); sb=(round(b[0]),round(b[1]))
    dist={sa:0}; prev={}; pq=[(0,sa)]
    lo_i=max(1,min(sa[0],sb[0])-40); hi_i=min(w-2,max(sa[0],sb[0])+40)
    lo_j=max(1,min(sa[1],sb[1])-40); hi_j=min(h-2,max(sa[1],sb[1])+40)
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
                c=L*(1+ (g/0.12)**2*0.6 )
                nd=d+c
                if nd<dist.get(v,1e18): dist[v]=nd; prev[v]=u; heapq.heappush(pq,(nd,v))
    path=[sb]
    while path[-1]!=sa: path.append(prev[path[-1]])
    return path[::-1]
full=[]
for k in range(len(pts)-1):
    p=astar(pts[k],pts[k+1])
    if full: p=p[1:]
    full+=p
P=np.array(full,dtype=float)
# smooth
for _ in range(6):
    Q=P.copy(); Q[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4; P=Q
# metres local
XY=P*dx+np.array([xa,na])
# resample 4 m
seg=np.hypot(*np.diff(XY,axis=0).T); s=np.concatenate([[0],np.cumsum(seg)])
S=np.arange(0,s[-1],4.0); RX=np.interp(S,s,XY[:,0]); RN=np.interp(S,s,XY[:,1])
print('trail length m',s[-1])
# waypoint distance along trail
wpout=[]
for (name,lat,lon,k) in WP:
    x,n=toXN(lon,lat); i=int(np.argmin((RX-x)**2+(RN-n)**2))
    wpout.append({"name":name,"km":k,"s":round(float(S[i]),1),"x":round(float(RX[i]),1),"n":round(float(RN[i]),1)})
    print(name,k,round(S[i]/1000,2), round(float(D[int(round((n-na)/dx)),int(round((x-xa)/dx))])))
def b64(g):
    return base64.b64encode(np.clip(np.round(g*10),0,65535).astype('<u2').tobytes()).decode()
data={"origin":[LON0,LAT0],"detail":{"x0":xa,"n0":na,"dx":dx,"w":w,"h":h,"b64":b64(D)},
"far":{"x0":fxa,"n0":fna,"dx":fdx,"w":fw,"h":fh,"b64":b64(F)},
"trail":[[round(float(a),1),round(float(b),1)] for a,b in zip(RX,RN)],"waypoints":wpout}
open(OUT,'w').write('window.YUSHAN_DATA='+json.dumps(data,separators=(',',':'))+';\n')
