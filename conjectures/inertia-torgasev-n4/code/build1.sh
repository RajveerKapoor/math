#!/bin/bash
# route (i) only (complete by Bondy's theorem). build1.sh K NMIN NMAX ; requires RK/(NMIN-1).g6
K=$1; mkdir -p R$K; [ -s R$K/1.g6 ] || echo '@' > R$K/1.g6
for N in $(seq $2 $3); do
  SECONDS=0
  ./ext $K < R$K/$((N-1)).g6 2>/dev/null | nauty-labelg -q 2>/dev/null | sort -u -S 2G > R$K/$N.g6
  c=$(wc -l < R$K/$N.g6); echo "K=$K N=$N count=$c (${SECONDS}s)"; ./inert $K < R$K/$N.g6 2>&1 >/dev/null | sed 's/.*counts://' ; [ $c -eq 0 ] && break
done
