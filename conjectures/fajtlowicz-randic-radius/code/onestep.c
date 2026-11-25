/* For graphs with D <= 2r-2: does a safe move exist?  Safe edge move: non-bridge edge, R' nonincreasing (radius auto nondecreasing).
   Safe vertex move: non-cut vertex, R' nonincreasing, radius nondecreasing. Also record whether a safe move of the restricted
   kinds exists: E0 = edge with locally-minimal lower endpoint; V0 = non-radius-critical leaf. */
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
int connected(set V, set *a){ if(!V) return 1; int s=__builtin_ctz(V); set seen=1u<<s, fr=seen; while(fr){ set nf=0; for(int i=0;i<n0;i++) if(fr>>i&1) nf|=a[i]; nf&=V&~seen; seen|=nf; fr=nf;} return seen==V; }
void radd(set V,set *a,int *rad,int *dia){ *rad=1000;*dia=0; for(int s=0;s<n0;s++) if(V>>s&1){ set seen=1u<<s, fr=1u<<s; int e=0;
  while(1){ set nf=0; for(int i=0;i<n0;i++) if(fr>>i&1) nf|=a[i]; nf&=V&~seen; if(!nf)break; seen|=nf; fr=nf; e++; }
  if(e<*rad)*rad=e; if(e>*dia)*dia=e; } }
double Rp(set V,set *a){ int deg[MAXN]; for(int i=0;i<n0;i++) deg[i]=(V>>i&1)?__builtin_popcount(a[i]&V):0; double R=0;
  for(int i=0;i<n0;i++) if(V>>i&1) for(int j=i+1;j<n0;j++) if((V>>j&1)&&(a[i]>>j&1)) R+=1.0/(deg[i]>deg[j]?deg[i]:deg[j]); return R; }
int main(){ char line[256]; long cnt=0, cand=0, none=0, noE0V0=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); cnt++;
    set V=(n0==32)?0xffffffffu:((1u<<n0)-1); int r,D; radd(V,adj0,&r,&D); if(D>2*r-2) continue; cand++;
    double R0=Rp(V,adj0); int deg[MAXN]; for(int i=0;i<n0;i++) deg[i]=__builtin_popcount(adj0[i]);
    int any=0, any0=0;
    for(int i=0;i<n0;i++) for(int j=i+1;j<n0;j++) if(adj0[i]>>j&1){ set b[MAXN]; memcpy(b,adj0,sizeof(set)*n0); b[i]&=~(1u<<j); b[j]&=~(1u<<i);
        if(!connected(V,b)) continue; if(Rp(V,b)<=R0+1e-12) any=1;
        int lo=deg[i]<=deg[j]?i:j, hi=lo==i?j:i; int lm=1; for(int x=0;x<n0;x++) if((adj0[lo]>>x&1)&&deg[x]<deg[lo]) lm=0; if(deg[i]==deg[j]){int lm2=1; for(int x=0;x<n0;x++) if((adj0[hi]>>x&1)&&deg[x]<deg[hi]) lm2=0; lm=lm||lm2;} if(lm) any0=1; }
    for(int v=0;v<n0;v++){ set W=V&~(1u<<v); if(!connected(W,adj0)) continue; if(Rp(W,adj0)>R0+1e-12) continue; int r1,D1; radd(W,adj0,&r1,&D1); if(r1<r) continue; any=1; if(deg[v]==1) any0=1; }
    if(!any){ none++; printf("NONE %s r=%d D=%d R'=%.4f\n",line,r,D,R0); }
    if(!any0){ noE0V0++; if(noE0V0<=20) printf("noE0V0 %s r=%d D=%d R'=%.4f\n",line,r,D,R0); }
  }
  fprintf(stderr,"graphs %ld with D<=2r-2: %ld, no safe move: %ld, no E0/V0 move: %ld\n",cnt,cand,none,noE0V0);
}
