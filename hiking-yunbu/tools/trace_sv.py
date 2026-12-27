"""從 Google 地圖截圖（開了街景圖層）抽出深青色街景線，找起點到終點的最短路徑，換成經緯度。
用法：python3 trace_sv.py 截圖 中心lat 中心lon 縮放z 起點x,y 終點x,y [輸出json]
（地圖網址中心在畫面 x=720,y=406）"""
import sys,json,math,heapq
import numpy as np
from PIL import Image
f,clat,clon,z=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
sx,sy=map(int,sys.argv[5].split(',')); ex,ey=map(int,sys.argv[6].split(','))
im=np.asarray(Image.open(f).convert('RGB')).astype(int)
R,G,B=im[:,:,0],im[:,:,1],im[:,:,2]
mask=(R<110)&(G>110)&(G<200)&(B>120)&(B<215)&(B-R>50)
H,W=mask.shape
ys,xs=np.nonzero(mask)
def near(x,y):
    d=(xs-x)**2+(ys-y)**2;i=d.argmin();return int(xs[i]),int(ys[i]),math.sqrt(d[i])
s=near(sx,sy);e=near(ex,ey);print('start snap',s,'end snap',e)
X0=max(0,min(s[0],e[0])-200);X1=min(W,max(s[0],e[0])+200);Y0=max(0,min(s[1],e[1])-250);Y1=min(H,max(s[1],e[1])+250)
dist={(s[0],s[1]):0};prev={};pq=[(0,s[0],s[1])]
while pq:
    d,x,y=heapq.heappop(pq)
    if (x,y)==(e[0],e[1]):break
    if d>dist[(x,y)]:continue
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            if dx==dy==0:continue
            u,v=x+dx,y+dy
            if X0<=u<X1 and Y0<=v<Y1:
                nd=d+math.hypot(dx,dy)*(1 if mask[v,u] else 30)
                if nd<dist.get((u,v),1e18):dist[(u,v)]=nd;prev[(u,v)]=(x,y);heapq.heappush(pq,(nd,u,v))
path=[(e[0],e[1])]
while path[-1]!=(s[0],s[1]):path.append(prev[path[-1]])
path=path[::-1]
mpp=156543.03*math.cos(math.radians(clat))/2**z
KX=111320*math.cos(math.radians(clat));KY=110574
pts=[];acc=0;last=None
for i,(x,y) in enumerate(path):
    if last is None or math.hypot(x-last[0],y-last[1])>=6 or i==len(path)-1:
        pts.append([round(clat-(y-406)*mpp/KY,6),round(clon+(x-720)*mpp/KX,6)]);last=(x,y)
L=sum(math.hypot((pts[i][0]-pts[i-1][0])*KY,(pts[i][1]-pts[i-1][1])*KX) for i in range(1,len(pts)))
gap=sum(1 for x,y in path if not mask[y,x])
print('points',len(pts),'length m',round(L),'px path',len(path),'gap px',gap)
if len(sys.argv)>7:json.dump(pts,open(sys.argv[7],'w'))
