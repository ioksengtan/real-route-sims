#!/usr/bin/env python3
# 把 jiaming_cfg.txt 放進 routes.js（雪山之後）；已經有的話就換成新的
import sys,re
p=sys.argv[1];s=open(p,encoding='utf8').read();c=open(sys.argv[2],encoding='utf8').read()
if "{id:'jiaming'" in s:
    i=s.index("{id:'jiaming'");j=s.index("{id:'",i+5);s=s[:i]+s[j:]
k=s.index("{id:'qixing'");s=s[:k]+c+s[k:];open(p,'w',encoding='utf8').write(s)
