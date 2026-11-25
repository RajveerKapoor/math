/* For bags: does there exist x != x' in S with N_C(x) subset of N_C[x'] ?  Report bags without such a pair, split by r_H - r_C and r_C. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 32
typedef unsigned int set;
int n; set adj[MAXN];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj[i]|=1u<<j; adj[j]|=1u<<i;} bit--; } }
int conn(set *a){ set seen=1, fr=1; while(fr){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=a[i]; nf&=~seen; seen|=nf; fr=nf;} return seen==((1u<<n)-1); }
int main(){ char line[256]; long bags=0, nopair[3][20]={{0}}, tot[3][20]={{0}}; char ex[3][20][64]; unsigned exS[3][20];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue;
    int dist[MAXN][MAXN]; for(int s=0;s<n;s++){ for(int t=0;t<n;t++) dist[s][t]=-1; dist[s][s]=0; set seen=1u<<s, fr=1u<<s; int e=0; while(1){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; if(!nf)break; e++; for(int t=0;t<n;t++) if(nf>>t&1) dist[s][t]=e; seen|=nf; fr=nf; } }
    int rC=1000; for(int s=0;s<n;s++){ int e=0; for(int t=0;t<n;t++) if(dist[s][t]>e) e=dist[s][t]; if(e<rC) rC=e; }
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
      int rH=1000; for(int s=0;s<n;s++){ int e=0; for(int t=0;t<n;t++){ int q=dist[s][t]+((S>>t)&1); if(q>e) e=q; } if(e<rH) rH=e; }
      int k=rH-rC; int pair=0;
      for(int x=0;x<n&&!pair;x++) if(S>>x&1) for(int y=0;y<n&&!pair;y++) if(y!=x && (S>>y&1)){ set cl=adj[y]|(1u<<y); if((adj[x]&~cl)==0) pair=1; }
      tot[k][rC]++; if(!pair){ if(!nopair[k][rC]){strcpy(ex[k][rC],line); exS[k][rC]=S;} nopair[k][rC]++; }
    }
  }
  for(int k=0;k<2;k++) for(int r=0;r<20;r++) if(tot[k][r]) printf("rH-rC=%d rC=%d bags %ld without dominated pair %ld %s %x\n",k,r,tot[k][r],nopair[k][r],nopair[k][r]?ex[k][r]:"",nopair[k][r]?exS[k][r]:0);
}
