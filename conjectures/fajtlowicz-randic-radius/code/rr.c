#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
typedef unsigned int set;
int n; set adj[MAXN];
int parse(char *s){ /* graph6, n<=62 */
  int i,j,k=0,bit=5; unsigned char *p=(unsigned char*)s;
  n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0;
  int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){
    if(bit<0){p++; x=p[0]-63; bit=5;}
    if(x&(1<<bit)){adj[i]|=1u<<j; adj[j]|=1u<<i;}
    bit--;
  }
  return n;
}
int main(int argc,char**argv){
  char line[256]; double best[MAXN][2*MAXN]; char bestg[MAXN][2*MAXN][80];
  double bestM[MAXN][2*MAXN];
  for(int a=0;a<MAXN;a++)for(int b=0;b<2*MAXN;b++){best[a][b]=1e9;bestM[a][b]=1e9;bestg[a][b][0]=0;}
  long cnt=0;
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\n")]=0; parse(line); cnt++;
    int deg[MAXN]; for(int i=0;i<n;i++) deg[i]=__builtin_popcount(adj[i]);
    int rad=1000,dia=0;
    for(int s=0;s<n;s++){
      set seen=1u<<s, fr=1u<<s; int e=0;
      while(1){ set nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~seen; if(!nf)break; seen|=nf; fr=nf; e++; }
      if(e<rad)rad=e; if(e>dia)dia=e;
    }
    double R=0,M=0;
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(adj[i]>>j&1){ R+=1.0/sqrt((double)deg[i]*deg[j]); M+=1.0/(deg[i]>deg[j]?deg[i]:deg[j]); }
    double sl=R-rad;
    if(sl<best[rad][dia]){best[rad][dia]=sl; strcpy(bestg[rad][dia],line);}
    if(M-rad<bestM[rad][dia]) bestM[rad][dia]=M-rad;
  }
  fprintf(stderr,"graphs %ld\n",cnt);
  for(int a=1;a<MAXN;a++)for(int b=0;b<2*MAXN;b++) if(best[a][b]<1e8) printf("r=%d D=%d min(R-r)=%.6f min(M-r)=%.6f %s\n",a,b,best[a][b],bestM[a][b],bestg[a][b]);
}
