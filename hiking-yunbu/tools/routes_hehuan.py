#!/usr/bin/env python3
# 把 hehuan_cfg.txt 的兩條合歡山步道換進 routes.js
import sys,os
p=sys.argv[1];s=open(p,encoding='utf8').read();c=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hehuan_cfg.txt'),encoding='utf8').read()
i=s.index("{id:'hehuan-main'");j=s.index("{id:'",s.index("{id:'hehuan-east'")+5)
open(p,'w',encoding='utf8').write(s[:i]+c+s[j:])
