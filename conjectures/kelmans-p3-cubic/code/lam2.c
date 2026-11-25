/* For each graph (graph6, n<=64): check traceable (Hamiltonian path), compute whether lambda=floor(n/3) (packing of floor(n/3) 3-vertex paths),
   and if n%3==0 whether every edge lies in some Lambda-factor (z3). Output per graph. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
typedef unsigned long long set;
int n; set adj[MAXN];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj[i]|=1ULL<<j; adj[j]|=1ULL<<i;} bit--; } }
long nodes;
int lfr(set U,int r){ /* cover U by 3-paths leaving at most r vertices uncovered (skipped) */
  if(++nodes>200000000) return -1;
  int c=__builtin_popcountll(U); if(c<=r) return 1; if((c-r)%3!=0 && c<3) return c<=r;
  int v=__builtin_ctzll(U); set N=adj[v]&U;
  for(set P=N;P;P&=P-1){ int a=__builtin_ctzll(P); for(set Q=P&(P-1);Q;Q&=Q-1){ int b=__builtin_ctzll(Q); int t=lfr(U&~(1ULL<<v)&~(1ULL<<a)&~(1ULL<<b),r); if(t) return t; } }
  for(set P=N;P;P&=P-1){ int u=__builtin_ctzll(P); set M=adj[u]&U&~(1ULL<<v); for(;M;M&=M-1){ int w=__builtin_ctzll(M); int t=lfr(U&~(1ULL<<v)&~(1ULL<<u)&~(1ULL<<w),r); if(t) return t; } }
  if(r>0){ int t=lfr(U&~(1ULL<<v),r-1); if(t) return t; }
  return 0; }
/* Hamiltonian path search */
set full; long hn;
int hp(int v,set vis){ if(vis==full) return 1; if(++hn>500000000) return -1;
  /* pruning: unvisited vertex with no unvisited nbrs and not adjacent to v -> dead (unless it's the last) */
  for(set N=adj[v]&~vis;N;N&=N-1){ int u=__builtin_ctzll(N); int t=hp(u,vis|(1ULL<<u)); if(t) return t; } return 0; }
int main(){ char line[512];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line); full=(n==64)?~0ULL:((1ULL<<n)-1);
    int tr=0; hn=0; for(int s=0;s<n&&!tr;s++){ int t=hp(s,1ULL<<s); if(t==1) tr=1; if(t<0){ tr=-1; break; } }
    nodes=0; int lam=lfr(full,n%3);
    int z3=-2; if(n%3==0 && lam==1){ z3=1; set U=full;
      for(int x=0;x<n&&z3==1;x++) for(int y=x+1;y<n&&z3==1;y++) if(adj[x]>>y&1){ int found=0;
        for(int c=0;c<2&&!found;c++){ int ce=c?y:x, en=c?x:y; for(set M=adj[ce]&~(1ULL<<en);M&&!found;M&=M-1){ int w=__builtin_ctzll(M); nodes=0; if(lfr(U&~(1ULL<<ce)&~(1ULL<<en)&~(1ULL<<w),0)==1) found=1; } }
        if(!found){ z3=0; printf("  z3-violating edge %d-%d\n",x,y); } } }
    printf("%s n=%d traceable=%d lambda_ok=%d z3=%d\n",line,n,tr,lam,z3); fflush(stdout);
  }
}
