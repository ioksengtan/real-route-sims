import sys,re
p=sys.argv[1]; s=open(p).read()
new='<meta name="claude:search" content="雲步是一款原創的 3D 登山模擬遊戲，用真實地形走台灣多條步道：玉山主峰線、合歡主峰與東峰、七星山、象山、加里山、馬那邦山、能高越嶺古道、翠峰湖環山步道，也有國外的聖母峰基地營、吉力馬札羅、厄爾布魯士、阿空加瓜和大峽谷，可在標題畫面選路線。手機直向觸控走路，看日出、夕陽、雲海、霧與城市夜景，沿途收集里程點章。類似健行模擬器、步行探索遊戲。">'
s2,n=re.subn(r'<meta name="claude:search" content="[^"]*">',new,s,count=1)
assert n==1; open(p,'w').write(s2); print('ok part8')
