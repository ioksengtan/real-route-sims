#!/bin/sh
# 把多路線改動套到某一版 index.html：sh apply_all.sh 原始index.html 輸出index.html
set -e
D=$(dirname "$0"); cp "$1" "$2"
for i in 1 2 6 3 4 5 7 8 9 10 11; do python3 "$D/refactor_part$i.py" "$2"; done
