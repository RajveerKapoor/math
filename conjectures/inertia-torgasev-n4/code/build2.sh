#!/bin/bash
# build2.sh C NSTART NMAX : pruned R_4 search keeping graphs with n+ >= N-4-C (complete for counterexamples / (10,4)-graphs with n- = 4 and nullity <= C)
C=$1; D=P$C; mkdir -p $D
./inert 4 x < R4/$(( $2 - 1 )).g6 2>/dev/null | awk -v N=$(( $2 - 1 )) -v C=$C '$2>=N-4-C {print $1}' > $D/$(( $2 - 1 )).g6
for N in $(seq $2 $3); do SECONDS=0
  ./ext 4 < $D/$((N-1)).g6 2>/dev/null | nauty-labelg -q 2>/dev/null | sort -u -S 2G | ./inert 4 x 2>/dev/null | awk -v N=$N -v C=$C '$2>=N-4-C' > $D/$N.full
  awk '{print $1}' $D/$N.full > $D/$N.g6
  echo "C=$C N=$N kept=$(wc -l < $D/$N.g6) (${SECONDS}s) maxn+ (n-=4): $(awk '$4==4 && $2>m {m=$2} END{print m+0}' $D/$N.full)  (n+,n0,n-) dist: $(awk '{print "("$2","$3","$4")"}' $D/$N.full | sort | uniq -c | tr -s ' ' | tr '\n' ' ')"
  [ -s $D/$N.g6 ] || break
done
