/* For each cubic graph (graph6): skip unless 3-edge-connected. Then test Kelmans' equivalent claims:
   n%6==0: (z1) Lambda-factor exists; (z3) every edge in some Lambda-factor; (z8) G-L has Lambda-factor for every 3-vertex path L;
           (z7) G-X has Lambda-factor for every 2-edge set X (spanning: same vertex set, fewer edges).
   n%6==4: (f1) G-x has Lambda-factor for all x; (f2) G-x-e for all vertex x, edge e.
   n%6==2: (t2) G-{x,y} has Lambda-factor for every edge xy.
   Lambda-factor = partition of the vertex set W into 3-vertex paths in the graph (adjacency a restricted to W). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 40
typedef unsigned long long set;
int n; set adj[MAXN];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj[i]|=1ULL<<j; adj[j]|=1ULL<<i;} bit--; } }
static set A[MAXN]; /* current adjacency */
int lf(set U){ /* U = uncovered vertices; can U be partitioned into 3-paths? */
  if(!U) return 1; if(__builtin_popcountll(U)%3) return 0;
  int v=__builtin_ctzll(U); set N=A[v]&U;
  /* v as center: choose two nbrs */
  for(set P=N;P;P&=P-1){ int a=__builtin_ctzll(P); for(set Q=P&(P-1);Q;Q&=Q-1){ int b=__builtin_ctzll(Q); if(lf(U&~(1ULL<<v)&~(1ULL<<a)&~(1ULL<<b))) return 1; } }
  /* v as end: center u in N, other end w in A[u]&U, w!=v */
  for(set P=N;P;P&=P-1){ int u=__builtin_ctzll(P); set M=A[u]&U&~(1ULL<<v); for(;M;M&=M-1){ int w=__builtin_ctzll(M); if(lf(U&~(1ULL<<v)&~(1ULL<<u)&~(1ULL<<w))) return 1; } }
  return 0; }
int conn(set W){ if(!W) return 1; int s=__builtin_ctzll(W); set seen=1ULL<<s, fr=seen; while(fr){ set nf=0; for(set J=fr;J;J&=J-1) nf|=A[__builtin_ctzll(J)]; nf&=W&~seen; seen|=nf; fr=nf; } return seen==W; }
int eu[80],ev[80],m;
int main(){ char line[256]; long tot=0,tc=0; long viol[8]={0}; const char*nm[8]={"z1","z3","z8","z7","f1","f2","t2",""};
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); tot++;
    set V=(n==64)?~0ULL:((1ULL<<n)-1); m=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(adj[i]>>j&1){eu[m]=i;ev[m]=j;m++;}
    memcpy(A,adj,sizeof(set)*n);
    /* 3-edge-connectivity */
    int ok=1; for(int e=0;e<m&&ok;e++) for(int f=e;f<m&&ok;f++){ A[eu[e]]&=~(1ULL<<ev[e]); A[ev[e]]&=~(1ULL<<eu[e]); A[eu[f]]&=~(1ULL<<ev[f]); A[ev[f]]&=~(1ULL<<eu[f]); if(!conn(V)) ok=0; memcpy(A,adj,sizeof(set)*n); }
    if(!ok) continue; tc++;
    if(n%6==0){
      if(!lf(V)){ viol[0]++; printf("VIOL z1 %s\n",line); fflush(stdout); }
      for(int e=0;e<m;e++){ /* (z3): Lambda-factor containing edge e: e is in a path either as center-edge; enumerate paths containing e */
        int x=eu[e],y=ev[e],found=0;
        for(int c=0;c<2&&!found;c++){ int ce= c?y:x, en= c?x:y; /* center ce, one end en, other end w in adj[ce] */
          for(set M=adj[ce]&~(1ULL<<en);M&&!found;M&=M-1){ int w=__builtin_ctzll(M); if(lf(V&~(1ULL<<ce)&~(1ULL<<en)&~(1ULL<<w))) found=1; } }
        if(!found){ viol[1]++; printf("VIOL z3 %s edge %d-%d\n",line,x,y); fflush(stdout); } }
      for(int c=0;c<n;c++){ for(set P=adj[c];P;P&=P-1){ int a=__builtin_ctzll(P); for(set Q=P&(P-1);Q;Q&=Q-1){ int b=__builtin_ctzll(Q); set L=(1ULL<<c)|(1ULL<<a)|(1ULL<<b);
            /* (z8): G-L must have a Lambda factor (on V\L) */ if(!lf(V&~L)){ viol[2]++; printf("VIOL z8 %s path %d-%d-%d\n",line,a,c,b); fflush(stdout); } } } }
      for(int e=0;e<m;e++) for(int f=e+1;f<m;f++){ A[eu[e]]&=~(1ULL<<ev[e]); A[ev[e]]&=~(1ULL<<eu[e]); A[eu[f]]&=~(1ULL<<ev[f]); A[ev[f]]&=~(1ULL<<eu[f]);
          if(!lf(V)){ viol[3]++; printf("VIOL z7 %s edges %d-%d %d-%d\n",line,eu[e],ev[e],eu[f],ev[f]); fflush(stdout); } memcpy(A,adj,sizeof(set)*n); }
    } else if(n%6==4){
      for(int x=0;x<n;x++){ if(!lf(V&~(1ULL<<x))){ viol[4]++; printf("VIOL f1 %s x=%d\n",line,x); fflush(stdout); }
        if(!getenv("F2")) continue; for(int e=0;e<m;e++){ if(eu[e]==x||ev[e]==x) continue; A[eu[e]]&=~(1ULL<<ev[e]); A[ev[e]]&=~(1ULL<<eu[e]); if(!lf(V&~(1ULL<<x))){ viol[5]++; printf("VIOL f2 %s x=%d e=%d-%d\n",line,x,eu[e],ev[e]); fflush(stdout);} memcpy(A,adj,sizeof(set)*n); } }
    } else {
      for(int e=0;e<m;e++){ if(!lf(V&~(1ULL<<eu[e])&~(1ULL<<ev[e]))){ viol[6]++; printf("VIOL t2 %s edge %d-%d\n",line,eu[e],ev[e]); fflush(stdout); } }
    }
  }
  fprintf(stderr,"cubic %ld, 3-connected %ld; violations:",tot,tc); for(int k=0;k<7;k++) fprintf(stderr," %s=%ld",nm[k],viol[k]); fprintf(stderr,"\n");
}
