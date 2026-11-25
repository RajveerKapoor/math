/* For nonsingular A (n<=34) with M = A^{-1} given as a matrix of doubles (file), compute min over nonzero 0/1 vectors b of b^T M b via Gray code.
   If min < 0, adding a vertex with neighbourhood b increases n+ by one (Haynsworth: In(new) = In(A) + In(-b^T A^{-1} b)). */
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"r"); int n=atoi(argv[2]); double M[40][40];
  for(int i=0;i<n;i++) for(int j=0;j<n;j++) fscanf(f,"%lf",&M[i][j]);
  double y[40]={0}; /* y = M b */ double q=0, best=1e18; unsigned long long b=0, bestb=0;
  for(unsigned long long k=1;k<(1ULL<<n);k++){ int i=__builtin_ctzll(k); 
    if(b>>i&1){ /* remove i */ q += -2*y[i] + M[i][i]; for(int j=0;j<n;j++) y[j]-=M[j][i]; b&=~(1ULL<<i); }
    else { q += 2*y[i] + M[i][i]; for(int j=0;j<n;j++) y[j]+=M[j][i]; b|=1ULL<<i; }
    if(q<best){ best=q; bestb=b; } }
  printf("min b^T A^-1 b = %.9f at b=%llx (|b|=%d)\n",best,bestb,__builtin_popcountll(bestb)); }
