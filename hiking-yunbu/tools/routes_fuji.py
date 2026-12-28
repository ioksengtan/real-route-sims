#!/usr/bin/env python3
# 把 fuji_cfg.txt 的富士山吉田路線放進 routes.js（國外・經典的第一條）；已經有就換掉
import sys,os
p=sys.argv[1];s=open(p,encoding='utf8').read();c=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fuji_cfg.txt'),encoding='utf8').read()
if "{id:'fuji'" in s:
    i=s.index("{id:'fuji'");j=s.index("{id:'",i+5);s=s[:i]+s[j:]
i=min(s.index("{id:'"+k+"'") for k in ('ebc','kili','elbrus','aconcagua','grandcanyon'))
open(p,'w',encoding='utf8').write(s[:i]+c+s[i:])
