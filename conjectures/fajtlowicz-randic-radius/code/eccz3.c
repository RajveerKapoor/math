/* bags: for EVERY max-degree vertex z: R' - ecc(z) - 1; and BFS-layer weights from z (rho with ties split):
   prefix test  P_i = sum_{j<=i} W_j - (i+1) ; suffix test Q_i = sum_{j>=i} W_j - (e-i+1). Report minima. */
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
int main(){ char line[256]; long bags=0; double wall=1e9, pre=1e9, suf=1e9; char g1[64],g2[64],g3[64]; unsigned s1=0,s2=0,s3=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue;
    int dist[MAXN][MAXN]; for(int s=0;s<n;s++){ for(int t=0;t<n;t++) dist[s][t]=-1; dist[s][s]=0; set seen=1u<<s, fr=1u<<s; int e=0; while(1){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; if(!nf)break; e++; for(int t=0;t<n;t++) if(nf>>t&1) dist[s][t]=e; seen|=nf; fr=nf; } }
    int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    set must=0; for(int i=0;i<n;i++) if(cd[i]==2) must|=1u<<i;
    for(unsigned S=0;S<(1u<<n);S++){ if((S&must)!=must) continue;
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1);
      int kap[MAXN]; for(int i=0;i<n;i++){ kap[i]=((S>>i)&1)?1:0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) kap[i]++; }
      int bag=1; if(getenv("WEAK")){ for(int i=0;i<n&&bag;i++){ int low=(S>>i)&1; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) low=1; if(!low) bag=0; } for(int i=0;i<n&&bag;i++) if(d[i]==3) for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]==3) bag=0; goto skipbag; }
      for(int i=0;i<n&&bag;i++) for(int j=i+1;j<n&&bag;j++) if(adj[i]>>j&1){ int u=i,v=j; if(d[u]<d[v]){u=j;v=i;}
        int ku=kap[u]-(d[v]<d[u]), kv=kap[v]-(d[u]<d[v]); if(-1.0/d[u]+(double)ku/(d[u]*(d[u]-1.0))+(double)kv/(d[v]*(d[v]-1.0))<=1e-12) bag=0; }
      skipbag: if(!bag) continue; bags++;
      double rho[MAXN]; double R=0; for(int i=0;i<n;i++){ rho[i]=((S>>i)&1)?1.0/d[i]:0; for(int j=0;j<n;j++) if(adj[i]>>j&1){ double w=1.0/(d[i]>d[j]?d[i]:d[j]); if(d[i]>d[j]) rho[i]+=w; else if(d[i]==d[j]) rho[i]+=w/2; } R+=rho[i]; }
      int D=0; for(int i=0;i<n;i++) if(d[i]>D) D=d[i];
      for(int z=0;z<n;z++) if(d[z]==D){ int e=0; double W[MAXN]={0}; for(int t=0;t<n;t++){ W[dist[z][t]]+=rho[t]; if(dist[z][t]>e) e=dist[z][t]; }
        double sl=R-e-1; if(sl<wall){wall=sl; strcpy(g1,line); s1=S;}
        double acc=0; for(int i=0;i<=e;i++){ acc+=W[i]; if(acc-(i+1)<pre){pre=acc-(i+1); strcpy(g2,line); s2=S;} }
        acc=0; for(int i=e;i>=0;i--){ acc+=W[i]; if(acc-(e-i+1)<suf){suf=acc-(e-i+1); strcpy(g3,line); s3=S;} } }
    }
  }
  printf("bags %ld | min over ALL maxdeg z of R'-ecc(z)-1 = %.4f (%s %x) | min prefix = %.4f (%s %x) | min suffix = %.4f (%s %x)\n",bags,wall,g1,s1,pre,g2,s2,suf,g3,s3);
}
