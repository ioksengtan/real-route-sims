"""把 z17 街景描線（trace17.json，公尺座標，4 m 一點）換進 data.js：trail 改 2 m 一點、里程點貼到描線上。
用法：python3 -I yushan_trail.py 舊data.js trace17.json 新data.js"""
import sys,json,re,math
src=open(sys.argv[1],encoding='utf8').read();T=[tuple(p) for p in json.load(open(sys.argv[2]))]
i=src.index('{');j=src.rindex('}');D=json.loads(src[i:j+1])
def near(T,x,n,lo):
    b=min(range(lo,len(T)),key=lambda k:(T[k][0]-x)**2+(T[k][1]-n)**2);return b
W=D['waypoints'];a=near(T,W[0]['x'],W[0]['n'],0);T=T[a:]
sm=(W[-1]['x'],W[-1]['n'])
while math.dist(T[-1],sm)<4:T.pop()
T.append(sm)
out=[T[0]];last=T[0]
for q in T[1:]:
    d=math.dist(last,q)
    while d>=2:
        t=2/d;last=(last[0]+(q[0]-last[0])*t,last[1]+(q[1]-last[1])*t);out.append(last);d=math.dist(last,q)
lo=0
for w in W:
    k=near(out,w['x'],w['n'],lo) if w is not W[0] else 0
    if w is W[-1]:k=len(out)-1
    lo=k+1;w['s']=k*2;w['x'],w['n']=round(out[k][0],1),round(out[k][1],1);print(w['name'],w['km'],w['s'])
D['trail']=[[round(x,1),round(n,1)] for x,n in out];D['trailStep']=2
open(sys.argv[3],'w',encoding='utf8').write(src[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+src[j+1:])
print('points',len(out),'length',(len(out)-1)*2)
