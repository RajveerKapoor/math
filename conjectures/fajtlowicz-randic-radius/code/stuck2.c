/* State: vertex subset + edge set. Moves (all keep connectivity, R' nonincreasing, radius nondecreasing):
   (a) delete a non-bridge edge; (b) delete a vertex.  Goal: reach D >= 2r-1.  Greedy DFS with limited backtracking. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
typedef unsigned int set;
int n0; set adj0[MAXN];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n0=p[0]-63; p++;
  for(i=0;i<n0;i++) adj0[i]=0; int x=p[0]-63;
  for(j=1;j<n0;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj0[i]|=1u<<j; adj0[j]|=1u<<i;} bit--; } }
/* graph given by vertex mask V and adjacency a (restricted to V) */
int connected(set V, set *a){ if(!V) return 1; int s=__builtin_ctz(V); set seen=1u<<s, fr=seen; while(fr){ set nf=0; for(int i=0;i<n0;i++) if(fr>>i&1) nf|=a[i]; nf&=V&~seen; seen|=nf; fr=nf;} return seen==V; }
void radd(set V,set *a,int *rad,int *dia){ *rad=1000;*dia=0; for(int s=0;s<n0;s++) if(V>>s&1){ set seen=1u<<s, fr=1u<<s; int e=0;
  while(1){ set nf=0; for(int i=0;i<n0;i++) if(fr>>i&1) nf|=a[i]; nf&=V&~seen; if(!nf)break; seen|=nf; fr=nf; e++; }
  if(e<*rad)*rad=e; if(e>*dia)*dia=e; } }
double Rp(set V,set *a){ int deg[MAXN]; for(int i=0;i<n0;i++) deg[i]=(V>>i&1)?__builtin_popcount(a[i]&V):0; double R=0;
  for(int i=0;i<n0;i++) if(V>>i&1) for(int j=i+1;j<n0;j++) if((V>>j&1)&&(a[i]>>j&1)) R+=1.0/(deg[i]>deg[j]?deg[i]:deg[j]); return R; }
long nodes; int budget;
int solve(set V, set *a, double R0, int r0){
  int r,D; radd(V,a,&r,&D); if(D>=2*r-1) return 1;
  if(++nodes>budget) return 0;
  /* edge moves */
  for(int i=0;i<n0;i++) if(V>>i&1) for(int j=i+1;j<n0;j++) if((V>>j&1)&&(a[i]>>j&1)){
     set b[MAXN]; memcpy(b,a,sizeof(set)*n0); b[i]&=~(1u<<j); b[j]&=~(1u<<i);
     if(!connected(V,b)) continue; if(Rp(V,b)>R0+1e-12) continue; int r1,D1; radd(V,b,&r1,&D1); if(r1<r0) continue;
     if(solve(V,b,R0,r0)) return 1; }
  /* vertex moves */
  for(int v=0;v<n0;v++) if(V>>v&1){ set W=V&~(1u<<v); if(__builtin_popcount(W)<2) continue;
     if(!connected(W,a)) continue; if(Rp(W,a)>R0+1e-12) continue; int r1,D1; radd(W,a,&r1,&D1); if(r1<r0) continue;
     if(solve(W,a,R0,r0)) return 1; }
  return 0;
}
int main(int argc,char**argv){ budget=argc>1?atoi(argv[1]):2000; char line[256]; long cnt=0, fail=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); cnt++;
    set V=(n0==32)?0xffffffffu:((1u<<n0)-1); int r,D; radd(V,adj0,&r,&D); double R0=Rp(V,adj0);
    nodes=0; if(!solve(V,adj0,R0,r)){ fail++; printf("FAIL %s r=%d D=%d R'=%.4f nodes=%ld\n",line,r,D,R0,nodes); fflush(stdout);} }
  fprintf(stderr,"graphs %ld fail %ld\n",cnt,fail);
}
