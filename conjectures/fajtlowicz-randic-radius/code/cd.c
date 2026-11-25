/* Test R'(G) >= (gamma_c(G)+1)/2 for connected graphs, n>=3. */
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
int main(){ char line[256]; long cnt=0; double best=1e9; char bg[256]; int bgc=0; double bR=0;
  set closed[MAXN];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); if(n<3) continue; cnt++;
    int deg[MAXN]; for(int i=0;i<n;i++){deg[i]=__builtin_popcount(adj[i]); closed[i]=adj[i]|(1u<<i);}
    double R=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(deg[i]>deg[j]?deg[i]:deg[j]);
    set full=(1u<<n)-1; int gc=n;
    /* iterate subsets by increasing size via Gosper */
    for(int k=1;k<=n && gc==n;k++){
      set Q=(1u<<k)-1;
      while(Q<=full){
        set dom=0; for(int i=0;i<n;i++) if(Q>>i&1) dom|=closed[i];
        if(dom==full && connset(Q)){ gc=k; break; }
        set c=Q&-Q, r=Q+c; Q=(((r^Q)>>2)/c)|r;
      }
    }
    double sl=R-(gc+1)/2.0; if(sl<best){best=sl; strcpy(bg,line); bgc=gc; bR=R;}
  }
  printf("graphs %ld min(R'-(gc+1)/2)=%.6f at %s gc=%d R'=%.4f\n",cnt,best,bg,bgc,bR);
}
