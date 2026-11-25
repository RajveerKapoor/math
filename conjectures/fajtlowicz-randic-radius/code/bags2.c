/* For bags (cores from stdin), track per core-radius r: min R'(H), and min R'(H)-r-1, and print the argmin. */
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
int main(int argc,char**argv){ char line[256]; double best[20]; char bg[20][64]; unsigned bS[20]; long cnt[20];
  for(int i=0;i<20;i++){best[i]=1e9;cnt[i]=0;}
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int ok=1; for(int i=0;i<n&&ok;i++) for(int j=i+1;j<n&&ok;j++) if(adj[i]>>j&1){ adj[i]&=~(1u<<j); adj[j]&=~(1u<<i); if(!conn(adj)) ok=0; adj[i]|=1u<<j; adj[j]|=1u<<i; }
    if(!ok) continue;
    int r=radius(adj); int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    set must=0; for(int i=0;i<n;i++) if(cd[i]==2) must|=1u<<i;
    for(unsigned S=0;S<(1u<<n);S++){ if((S&must)!=must) continue;
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1);
      double R=0; for(int i=0;i<n;i++){ if(S>>i&1) R+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(d[i]>d[j]?d[i]:d[j]); }
      int kap[MAXN]; for(int i=0;i<n;i++){ kap[i]=((S>>i)&1)?1:0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) kap[i]++; }
      int bag=1;
      for(int i=0;i<n&&bag;i++) for(int j=i+1;j<n&&bag;j++) if(adj[i]>>j&1){
        int u=i,v=j; if(d[u]<d[v]){u=j;v=i;}
        int ku=kap[u]-(d[v]<d[u]), kv=kap[v]-(d[u]<d[v]);
        double dR=-1.0/d[u]+(double)ku/(d[u]*(d[u]-1.0))+(double)kv/(d[v]*(d[v]-1.0));
        if(dR<=1e-12) bag=0; }
      if(!bag) continue; cnt[r]++;
      if(R<best[r]){best[r]=R; strcpy(bg[r],line); bS[r]=S;}
    }
  }
  for(int r=0;r<20;r++) if(cnt[r]) printf("r(C)=%d bags %ld minR'=%.4f (R'-r-1=%.4f) core %s S=%x\n",r,cnt[r],best[r],best[r]-r-1,bg[r],bS[r]);
}
