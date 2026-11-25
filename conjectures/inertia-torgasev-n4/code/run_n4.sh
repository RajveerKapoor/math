#!/bin/bash
# Reproduce the n^-=4 computation.  Requires nauty (geng, labelg) and gcc.
#  gcc -O3 -o extg extg.c -lm ; gcc -O3 -o exinert exinert.c ; gcc -O3 -o inert inert.c -lm ; gcc -O3 -o redf redf.c
# Seed: all reduced graphs on 8 vertices with n- <= 4 and n+ >= 4 (brute force; equals results/seed_N8.g6):
mkdir -p E0; nauty-geng -q 8 | ./redf | ./exinert 4 8 0 2>/dev/null | awk '{print $1}' > E0/8.g6
for N in $(seq 9 20); do
  ./extg 4 < E0/$((N-1)).g6 2>E0/$N.err | nauty-labelg -q 2>/dev/null | sort -u | ./exinert 4 $N 0 > E0/$N.full
  awk '{print $1}' E0/$N.full > E0/$N.g6; echo "N=$N kept=$(wc -l < E0/$N.g6) ambiguous-eigenvalue warnings=$(grep -c AMBIG E0/$N.err)"
  [ -s E0/$N.g6 ] || break
done
# all reduced graphs with n+=11, n-=4 (any nullity): extend from E0/15.g6 keeping exact inertia (11,*,4)
