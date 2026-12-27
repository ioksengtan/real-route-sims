import sys
f=sys.argv[1];s=open(f,encoding='utf8').read()
if 'trailV:' in s:
    a=s.index(" // [玉山實景設定");b=s.index(" credit:'原創作品。地形來自 AWS Open Data Terrain Tiles（SRTM");s=s[:a]+s[b:]
cfg=open(sys.argv[2],encoding='utf8').read().rstrip('\n')+'\n'
k=" credit:'原創作品。地形來自 AWS Open Data Terrain Tiles（SRTM"
assert s.count(k)==1;s=s.replace(k,cfg+k)
s=s.replace("步道在里程點之間依地形推算，實際路線請以國家公園資訊為準。","步道沿 Google 地圖上玉山主峰線的街景路線描出，實際路線請以國家公園資訊為準。")
open(f,'w',encoding='utf8').write(s)
