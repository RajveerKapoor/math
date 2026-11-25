/* D* configs (connected C, S with LM). Construction: upward forest F (each v with a strictly higher-degree core nbr points to its
   highest-degree nbr, ties -> smallest label). Then greedily connect components: repeatedly pick the cross-component edge minimizing
   the number of endpoints that are currently leaves-or-isolated (becoming internal). Count internal vertices I of final tree
   (vertices of tree-degree >= 2). Test I <= 2R'-4. Report failures and min slack. */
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
int comp[MAXN];
int findc(int x){ while(comp[x]!=x) x=comp[x]=comp[comp[x]]; return x; }
int main(int argc,char**argv){ char line[256]; long cnt=0,fails=0; double best=1e9; char bg[64]=""; unsigned bS=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    for(unsigned S=0;S<(1u<<n);S++){
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1); int good=1;
      for(int i=0;i<n&&good;i++){ if(S>>i&1) continue; int low=0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) low=1; if(!low) good=0; }
      if(!good) continue; cnt++;
      double R=0; for(int i=0;i<n;i++){ if(S>>i&1) R+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(d[i]>d[j]?d[i]:d[j]); }
      int tdeg[MAXN]={0}; for(int i=0;i<n;i++) comp[i]=i;
      for(int v=0;v<n;v++){ int p=-1; for(int u=0;u<n;u++) if((adj[v]>>u&1)&&d[u]>d[v]){ if(p<0||d[u]>d[p]||(d[u]==d[p]&&u<p)) p=u; }
        if(p>=0){ tdeg[v]++; tdeg[p]++; comp[findc(v)]=findc(p); } }
      while(1){ int bi=-1,bj=-1,bc=99; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if((adj[i]>>j&1)&&findc(i)!=findc(j)){ int c=(tdeg[i]<=1)+(tdeg[j]<=1); /* tdeg 0 isolated stays leaf after 1 edge: becomes leaf, not internal */
            c=(tdeg[i]==1)+(tdeg[j]==1); if(c<bc){bc=c;bi=i;bj=j;} }
        if(bi<0) break; tdeg[bi]++; tdeg[bj]++; comp[findc(bi)]=findc(bj); }
      int I=0; for(int i=0;i<n;i++) if(tdeg[i]>=2) I++;
      double sl=2*R-4-I; if(sl<-1e-9){ fails++; if(fails<=5) printf("FAIL %s S=%x I=%d R'=%.4f slack=%.4f\n",line,S,I,R,sl);} if(sl<best){best=sl; strcpy(bg,line); bS=S;}
    }
  }
  printf("configs %ld fails %ld min slack %.4f at %s S=%x\n",cnt,fails,best,bg,bS);
}
