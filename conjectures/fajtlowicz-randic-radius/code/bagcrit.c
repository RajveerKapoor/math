/* Bags H (core from stdin + pendant set) in which every leaf is radius-critical in H. Report min R'(H) - (r(H)-1/2) and min R'(H)-r(C)-1/2. */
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
int main(){ char line[256]; long bags=0,crit=0; double best=1e9, best2=1e9; char bg[64]; unsigned bS=0; int bdist=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue;
    int dist[MAXN][MAXN]; for(int s=0;s<n;s++){ for(int t=0;t<n;t++) dist[s][t]=-1; dist[s][s]=0; set seen=1u<<s, fr=1u<<s; int e=0; while(1){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; if(!nf)break; e++; for(int t=0;t<n;t++) if(nf>>t&1) dist[s][t]=e; seen|=nf; fr=nf; } }
    int eccC[MAXN], rC=1000; for(int s=0;s<n;s++){ eccC[s]=0; for(int t=0;t<n;t++) if(dist[s][t]>eccC[s]) eccC[s]=dist[s][t]; if(eccC[s]<rC) rC=eccC[s]; }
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
      /* eccentricity in H of core vertex s: max over t of dist + [t in S] */
      int eccH[MAXN], rH=1000; for(int s=0;s<n;s++){ eccH[s]=0; for(int t=0;t<n;t++){ int e=dist[s][t]+((S>>t)&1); if(e>eccH[s]) eccH[s]=e; } if(eccH[s]<rH) rH=eccH[s]; }
      /* leaves have ecc >= ecc(base)+... ; radius of H attained at core vertex (leaf ecc = eccH(base)+1 > rH unless... ) */
      /* leaf at w critical iff exists core s with eccH[s]==rH and the unique farthest vertex of s is the leaf at w */
      int allcrit=1;
      for(int w=0;w<n&&allcrit;w++) if(S>>w&1){ int found=0;
        for(int s=0;s<n&&!found;s++) if(eccH[s]==rH){ /* farthest set */
          int cnt=0, isw=0; for(int t=0;t<n;t++){ if(dist[s][t]==rH) cnt++; if((S>>t&1)&&dist[s][t]+1==rH){ cnt++; if(t==w) isw=1; } }
          if(cnt==1&&isw) found=1; }
        if(!found) allcrit=0; }
      if(!allcrit) continue; crit++;
      double R=0; for(int i=0;i<n;i++){ if(S>>i&1) R+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(d[i]>d[j]?d[i]:d[j]); }
      double sl=R-(rH-0.5); if(sl<best){best=sl; strcpy(bg,line); bS=S; bdist=rH;}
      if(R-rC-0.5<best2) best2=R-rC-0.5;
    }
  }
  printf("bags %ld all-leaves-critical %ld min R'-(r(H)-1/2)=%.4f (core %s S=%x rH=%d) min R'-r(C)-1/2=%.4f\n",bags,crit,best,bg,bS,bdist,best2);
}
