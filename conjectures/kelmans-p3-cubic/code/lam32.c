/* For each graph6 (n<=64): lambda_ok = exists packing of floor(n/3) 3-vertex paths; for n%6==2 check (t2): G-{x,y} has a P3-factor for every edge xy;
   for n%6==4 check (f1): G-x has a P3-factor for every vertex x; for n%3==0 check (z3). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long set; int n; set adj[64];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj[i]|=1ULL<<j; adj[j]|=1ULL<<i;} bit--; } }
int lfr(set U,int r){ int c=__builtin_popcountll(U); if(c<=r) return 1;
  int v=__builtin_ctzll(U); set N=adj[v]&U;
  for(set P=N;P;P&=P-1){ int a=__builtin_ctzll(P); for(set Q=P&(P-1);Q;Q&=Q-1){ int b=__builtin_ctzll(Q); if(lfr(U&~(1ULL<<v)&~(1ULL<<a)&~(1ULL<<b),r)) return 1; } }
  for(set P=N;P;P&=P-1){ int u=__builtin_ctzll(P); set M=adj[u]&U&~(1ULL<<v); for(;M;M&=M-1){ int w=__builtin_ctzll(M); if(lfr(U&~(1ULL<<v)&~(1ULL<<u)&~(1ULL<<w),r)) return 1; } }
  if(r>0 && lfr(U&~(1ULL<<v),r-1)) return 1;
  return 0; }
int main(){ char line[512]; long tot=0,bad=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]||line[0]=='#') continue; parse(line); tot++;
    set full=(n==64)?~0ULL:((1ULL<<n)-1); int lam=lfr(full,n%3), strong=1; const char*nm="-";
    if(n%6==2){ nm="t2"; for(int x=0;x<n&&strong;x++) for(set M=adj[x]&~((2ULL<<x)-1);M&&strong;M&=M-1){ int y=__builtin_ctzll(M); if(!lfr(full&~(1ULL<<x)&~(1ULL<<y),0)) strong=0; } }
    if(n%6==4){ nm="f1"; for(int x=0;x<n&&strong;x++) if(!lfr(full&~(1ULL<<x),0)) strong=0; }
    if(n%3==0){ nm="z3"; for(int x=0;x<n&&strong;x++) for(set M=adj[x]&~((2ULL<<x)-1);M&&strong;M&=M-1){ int y=__builtin_ctzll(M), found=0;
        for(int c=0;c<2&&!found;c++){ int ce=c?y:x,en=c?x:y; for(set W=adj[ce]&~(1ULL<<en);W&&!found;W&=W-1){ int w=__builtin_ctzll(W); if(lfr(full&~(1ULL<<ce)&~(1ULL<<en)&~(1ULL<<w),0)) found=1; } }
        if(!found) strong=0; } }
    if(!lam||!strong) bad++;
    printf("%s n=%d lambda_ok=%d %s=%d\n",line,n,lam,nm,strong); fflush(stdout); }
  fprintf(stderr,"graphs=%ld failures=%ld\n",tot,bad); }
