/* Replace L_max by B2 = 2 + max over 2-packings P (pairwise dist>=3) of sum (c_v-2); test (dagger) with B2. Hypotheses LM + A33 (env BAG=1 to require bag edge conditions instead). */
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
int main(){ int BAG=getenv("BAG")!=NULL; char line[256]; long cnt=0,fails=0; double best=1e9; char bg[64]=""; unsigned bS=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue;
    set ball2[MAXN]; for(int v=0;v<n;v++){ set b=adj[v]|(1u<<v); set b2=b; for(int u=0;u<n;u++) if(b>>u&1) b2|=adj[u]; ball2[v]=b2; }
    int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    /* max weight 2-packing by brute force over subsets (n<=10) */
    int bestP=0; for(unsigned P=1;P<(1u<<n);P++){ int okp=1,w=0; for(int v=0;v<n&&okp;v++) if(P>>v&1){ if((ball2[v]&P)!=(1u<<v)) okp=0; w+=cd[v]-2; } if(okp&&w>bestP) bestP=w; }
    double B2=2+bestP;
    set must=0; for(int i=0;i<n;i++) if(cd[i]==2) must|=1u<<i;
    for(unsigned S=0;S<(1u<<n);S++){ if((S&must)!=must) continue;
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1); int good=1;
      if(!BAG){ for(int i=0;i<n&&good;i++){ int low=(S>>i)&1; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) low=1; if(!low) good=0; }
        for(int i=0;i<n&&good;i++) if(d[i]==3) for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]==3) good=0; }
      else { int kap[MAXN]; for(int i=0;i<n;i++){ kap[i]=((S>>i)&1)?1:0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) kap[i]++; }
        for(int i=0;i<n&&good;i++) for(int j=i+1;j<n&&good;j++) if(adj[i]>>j&1){ int u=i,v=j; if(d[u]<d[v]){u=j;v=i;}
          int ku=kap[u]-(d[v]<d[u]), kv=kap[v]-(d[u]<d[v]); if(-1.0/d[u]+(double)ku/(d[u]*(d[u]-1.0))+(double)kv/(d[v]*(d[v]-1.0))<=1e-12) good=0; } }
      if(!good) continue; cnt++;
      double lhs=B2, rhs=4; for(int i=0;i<n;i++){ if(S>>i&1) lhs+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) rhs+=fabs(1.0/d[i]-1.0/d[j]); }
      double sl=lhs-rhs; if(sl<-1e-9) fails++; if(sl<best){best=sl; strcpy(bg,line); bS=S;}
    }
  }
  printf("configs %ld fails %ld min slack %.4f at %s S=%x\n",cnt,fails,best,bg,bS);
}
