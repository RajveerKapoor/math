/* For each bag: for each center c of the core, compute BFS layer weights W_i = sum_{v in L_i} rho(v),
   rho(v)= sum over edges at v of w(e)*share (share 1 if v strictly higher degree, 1/2 tie, 0 lower), pendant edges owned by core vertex.
   Report: min over bags of max over centers of min_i W_i ; and min over bags of min over centers of min_i W_i; also min of W_i+W_{i+1}. */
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
int main(){ char line[256]; double worstBest=1e9, worstAny=1e9, worstPair=1e9, worstLast=1e9, worstFirst=1e9; char g1[64],g2[64],g3[64]; unsigned s1=0,s2=0,s3=0; long bags=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue;
    int dist[MAXN][MAXN]; for(int s=0;s<n;s++){ for(int t=0;t<n;t++) dist[s][t]=-1; dist[s][s]=0; set seen=1u<<s, fr=1u<<s; int e=0; while(1){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; if(!nf)break; e++; for(int t=0;t<n;t++) if(nf>>t&1) dist[s][t]=e; seen|=nf; fr=nf; } }
    int ecc[MAXN], r=1000; for(int s=0;s<n;s++){ ecc[s]=0; for(int t=0;t<n;t++) if(dist[s][t]>ecc[s]) ecc[s]=dist[s][t]; if(ecc[s]<r) r=ecc[s]; }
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
      double rho[MAXN]; for(int i=0;i<n;i++){ rho[i]=((S>>i)&1)?1.0/d[i]:0; for(int j=0;j<n;j++) if(adj[i]>>j&1){ double w=1.0/(d[i]>d[j]?d[i]:d[j]); if(d[i]>d[j]) rho[i]+=w; else if(d[i]==d[j]) rho[i]+=w/2; } }
      double bestc=-1e9;
      for(int c=0;c<n;c++) if(ecc[c]==r){ double W[MAXN]={0}; for(int t=0;t<n;t++) W[dist[c][t]]+=rho[t];
        double mn=1e9, mnp=1e9; for(int i=0;i<=r;i++){ if(W[i]<mn) mn=W[i]; if(i<r && W[i]+W[i+1]<mnp) mnp=W[i]+W[i+1]; }
        if(mn>bestc) bestc=mn; if(mn<worstAny){worstAny=mn; strcpy(g2,line); s2=S;} if(mnp<worstPair){worstPair=mnp; strcpy(g3,line); s3=S;}
        if(W[r]<worstLast) worstLast=W[r]; if(W[0]<worstFirst) worstFirst=W[0]; }
      if(bestc<worstBest){worstBest=bestc; strcpy(g1,line); s1=S;}
    }
  }
  printf("bags %ld | min_bag max_center min_layer W = %.4f (%s S=%x) | min over all centers = %.4f (%s S=%x) | min W_i+W_{i+1} = %.4f (%s S=%x) | min W_last %.4f min W_0 %.4f\n",bags,worstBest,g1,s1,worstAny,g2,s2,worstPair,g3,s3,worstLast,worstFirst);
}
