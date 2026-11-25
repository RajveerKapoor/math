/* Enumerate bags: core C = 2-edge-connected graph (input, min deg 2), pendant set S subset of V(C) (each vertex <=1 pendant).
   Bag condition: removing any core edge strictly increases R'(H).  Report min over bags of R'(H) - r(C) - 1. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
typedef unsigned int set;
int n; set adj[MAXN];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj[i]|=1u<<j; adj[j]|=1u<<i;} bit--; } }
int conn(set *a){ set seen=1, fr=1; while(fr){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=a[i]; nf&=~seen; seen|=nf; fr=nf;} return seen==((1u<<n)-1); }
int radius(set *a){ int rad=1000; for(int s=0;s<n;s++){ set seen=1u<<s, fr=1u<<s; int e=0; while(1){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=a[i]; nf&=~seen; if(!nf)break; seen|=nf; fr=nf; e++; } if(e<rad)rad=e; } return rad; }
int main(int argc,char**argv){ char line[256]; long cores=0,bags=0; double best=1e9; char bestg[256]; unsigned bestS=0; int bestr=0; double bestR=0;
  double hist[64]; 
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    /* 2-edge-connected check */
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue; cores++;
    int r=radius(adj); int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    set must=0; for(int i=0;i<n;i++) if(cd[i]==2) must|=1u<<i;
    for(unsigned S=0;S<(1u<<n);S++){ if((S&must)!=must) continue;
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1);
      /* R'(H) */
      double R=0; for(int i=0;i<n;i++){ if(S>>i&1) R+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(d[i]>d[j]?d[i]:d[j]); }
      /* kappa counts */
      int kap[MAXN]; for(int i=0;i<n;i++){ kap[i]=((S>>i)&1)?1:0; /* pendant deg 1 < d */ for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) kap[i]++; }
      int bag=1;
      for(int i=0;i<n&&bag;i++) for(int j=i+1;j<n&&bag;j++) if(adj[i]>>j&1){
        int u=i,v=j; if(d[u]<d[v]){u=j;v=i;} /* d[u]>=d[v] */
        int ku=kap[u]-(d[v]<d[u]), kv=kap[v]-(d[u]<d[v]);
        double dR=-1.0/d[u]+(d[u]>1?(double)ku/(d[u]*(d[u]-1.0)):0)+(d[v]>1?(double)kv/(d[v]*(d[v]-1.0)):0);
        if(dR<=1e-12) bag=0; }
      if(!bag) continue; bags++;
      double sl=R-r-1; if(sl<best){best=sl; strcpy(bestg,line); bestS=S; bestr=r; bestR=R;}
    }
  }
  printf("cores %ld bags %ld min(R'-r(C)-1)=%.6f core %s pendmask %x r=%d R'=%.4f\n",cores,bags,best,bestg,bestS,bestr,bestR);
}
