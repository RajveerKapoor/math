/* D*: all connected C on n vertices, all S such that H = C + leaves at S satisfies LM (every core v not in S has a strictly lower-degree core nbr).
   Test gamma_c(C) <= 2R'(H) - 4. */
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
int main(){ char line[256]; long cnt=0,fails=0; double best=1e9; char bg[64]=""; unsigned bS=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    set full=(1u<<n)-1, cl[MAXN]; for(int i=0;i<n;i++) cl[i]=adj[i]|(1u<<i); int gc=n;
    for(int k=1;k<=n&&gc==n;k++){ set Q=(1u<<k)-1; while(Q<=full){ set dom=0; for(int i=0;i<n;i++) if(Q>>i&1) dom|=cl[i]; if(dom==full&&connset(Q)){gc=k;break;} set c=Q&-Q, r=Q+c; Q=(((r^Q)>>2)/c)|r; } }
    int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    for(unsigned S=0;S<(1u<<n);S++){
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1); int good=1;
      for(int i=0;i<n&&good;i++){ if(S>>i&1) continue; int low=0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) low=1; if(!low) good=0; }
      if(!good) continue; cnt++;
      double R=0; for(int i=0;i<n;i++){ if(S>>i&1) R+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(d[i]>d[j]?d[i]:d[j]); }
      double sl=2*R-4-gc; if(sl<-1e-9) fails++; if(sl<best){best=sl; strcpy(bg,line); bS=S;}
    }
  }
  printf("configs %ld fails %ld min slack %.4f at %s S=%x\n",cnt,fails,best,bg,bS);
}
