/* Test (dagger): Lmax(C) + sum_{w in S} 1/d_w >= 4 + sum_{uv in E(C)} |1/d_u - 1/d_v|  for bags. Lmax = |C| - gamma_c(C). */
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
int connset(set Q){ if(!Q) return 0; int s=__builtin_ctz(Q); set seen=1u<<s, fr=seen; while(fr){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=Q&~seen; seen|=nf; fr=nf;} return seen==Q; }
int main(){ char line[256]; long bags=0, fails=0; double best=1e9; char bg[64]; unsigned bS=0; double bestRad=1e9;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue;
    /* gamma_c */
    set full=(1u<<n)-1, cl[MAXN]; for(int i=0;i<n;i++) cl[i]=adj[i]|(1u<<i); int gc=n;
    for(int k=1;k<=n&&gc==n;k++){ set Q=(1u<<k)-1; while(Q<=full){ set dom=0; for(int i=0;i<n;i++) if(Q>>i&1) dom|=cl[i]; if(dom==full&&connset(Q)){gc=k;break;} set c=Q&-Q, r=Q+c; Q=(((r^Q)>>2)/c)|r; } }
    int L=n-gc;
    int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    set must=0; for(int i=0;i<n;i++) if(cd[i]==2) must|=1u<<i;
    for(unsigned S=0;S<(1u<<n);S++){ if((S&must)!=must) continue;
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1);
      int kap[MAXN]; for(int i=0;i<n;i++){ kap[i]=((S>>i)&1)?1:0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) kap[i]++; }
      int bag=1;
      for(int i=0;i<n&&bag;i++) for(int j=i+1;j<n&&bag;j++) if(adj[i]>>j&1){
        int u=i,v=j; if(d[u]<d[v]){u=j;v=i;}
        int ku=kap[u]-(d[v]<d[u]), kv=kap[v]-(d[u]<d[v]);
        double dR=-1.0/d[u]+(double)ku/(d[u]*(d[u]-1.0))+(double)kv/(d[v]*(d[v]-1.0));
        if(dR<=1e-12) bag=0; }
      if(!bag) continue; bags++;
      double lhs=L, rhs=4; for(int i=0;i<n;i++){ if(S>>i&1) lhs+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) rhs+=fabs(1.0/d[i]-1.0/d[j]); }
      double sl=lhs-rhs; if(sl<-1e-9) fails++; if(sl<best){best=sl; strcpy(bg,line); bS=S;}
    }
  }
  printf("bags %ld dagger-fails %ld min slack %.4f at %s S=%x\n",bags,fails,best,bg,bS);
}
