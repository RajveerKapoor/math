/* For all connected C (n) and all S: lambda = #core vertices v not in S with no strictly lower-degree core nbr.
   For alpha in a list, compute min over configs of 2R'-4-gamma_c+alpha*lambda. */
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
int connset(set Q){ if(!Q) return 0; int s=__builtin_ctz(Q); set seen=1u<<s, fr=seen; while(fr){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=Q&~seen; seen|=nf; fr=nf;} return seen==Q; }
int main(){ double al[6]={0.5,1.0,1.5,2.0,2.5,3.0}; double best[6]; char bg[6][64]; unsigned bS[6]; for(int k=0;k<6;k++) best[k]=1e9; char line[256];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    set full=(1u<<n)-1, cl[MAXN]; for(int i=0;i<n;i++) cl[i]=adj[i]|(1u<<i); int gc=n;
    for(int k=1;k<=n&&gc==n;k++){ set Q=(1u<<k)-1; while(Q<=full){ set dom=0; for(int i=0;i<n;i++) if(Q>>i&1) dom|=cl[i]; if(dom==full&&connset(Q)){gc=k;break;} set c=Q&-Q, r=Q+c; Q=(((r^Q)>>2)/c)|r; } }
    int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    for(unsigned S=0;S<(1u<<n);S++){
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1); int lam=0;
      for(int i=0;i<n;i++){ if(S>>i&1) continue; int low=0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) low=1; if(!low) lam++; }
      double R=0; for(int i=0;i<n;i++){ if(S>>i&1) R+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(d[i]>d[j]?d[i]:d[j]); }
      for(int k=0;k<6;k++){ double sl=2*R-4-gc+al[k]*lam; if(sl<best[k]){best[k]=sl; strcpy(bg[k],line); bS[k]=S;} }
    }
  }
  for(int k=0;k<6;k++) printf("alpha=%.1f min=%.4f (%s S=%x)\n",al[k],best[k],bg[k],bS[k]);
}
