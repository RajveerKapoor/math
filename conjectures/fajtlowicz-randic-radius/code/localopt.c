/* For D* configs: start from several spanning trees (upward forest + greedy connect; BFS trees from each vertex),
   apply 1-swap local search (add non-tree edge, remove a tree edge on the created cycle) to strictly increase #leaves until stuck.
   Check worst locally-optimal tree: I <= 2R'-4 ? Report failures (a failure = some 1-swap-local-optimum violates the bound). */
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
set T[MAXN];
int leaves(){ int L=0; for(int i=0;i<n;i++) if(__builtin_popcount(T[i])==1) L++; return L; }
int path(int s,int t,int *pv){ /* path in tree from s to t; returns length (#vertices) into pv */ int par[MAXN]; for(int i=0;i<n;i++) par[i]=-2; par[s]=-1; int q[MAXN],h=0,e=0; q[e++]=s;
  while(h<e){ int v=q[h++]; if(v==t) break; for(int u=0;u<n;u++) if((T[v]>>u&1)&&par[u]==-2){ par[u]=v; q[e++]=u; } }
  int k=0; for(int v=t;v!=-1;v=par[v]) pv[k++]=v; return k; }
void localsearch(){ int improved=1; while(improved){ improved=0; int L0=leaves();
    for(int i=0;i<n&&!improved;i++) for(int j=i+1;j<n&&!improved;j++) if((adj[i]>>j&1)&&!(T[i]>>j&1)){
      int pv[MAXN]; int k=path(i,j,pv); T[i]|=1u<<j; T[j]|=1u<<i;
      for(int a=0;a+1<k&&!improved;a++){ int x=pv[a],y=pv[a+1]; T[x]&=~(1u<<y); T[y]&=~(1u<<x); if(leaves()>L0){ improved=1; break; } T[x]|=1u<<y; T[y]|=1u<<x; }
      if(!improved){ T[i]&=~(1u<<j); T[j]&=~(1u<<i); } } } }
int main(){ char line[256]; long cnt=0,fails=0; double best=1e9; char bg[64]=""; unsigned bS=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
    int cd[MAXN]; for(int i=0;i<n;i++) cd[i]=__builtin_popcount(adj[i]);
    /* precompute local optima from BFS trees rooted at each vertex (independent of S) */
    int worstI=0; for(int r=0;r<n;r++){ for(int i=0;i<n;i++) T[i]=0; set seen=1u<<r; int q[MAXN],h=0,e=0; q[e++]=r;
        while(h<e){ int v=q[h++]; for(int u=0;u<n;u++) if((adj[v]>>u&1)&&!(seen>>u&1)){ seen|=1u<<u; T[v]|=1u<<u; T[u]|=1u<<v; q[e++]=u; } }
        localsearch(); int I=n-leaves(); if(I>worstI) worstI=I; }
    for(unsigned S=0;S<(1u<<n);S++){
      int d[MAXN]; for(int i=0;i<n;i++) d[i]=cd[i]+((S>>i)&1); int good=1;
      for(int i=0;i<n&&good;i++){ if(S>>i&1) continue; int low=0; for(int j=0;j<n;j++) if((adj[i]>>j&1)&&d[j]<d[i]) low=1; if(!low) good=0; }
      if(!good) continue; cnt++;
      double R=0; for(int i=0;i<n;i++){ if(S>>i&1) R+=1.0/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) R+=1.0/(d[i]>d[j]?d[i]:d[j]); }
      double sl=2*R-4-worstI; if(sl<-1e-9){ fails++; if(fails<=4) printf("FAIL %s S=%x worstLocalOptI=%d 2R'-4=%.4f\n",line,S,worstI,2*R-4);} if(sl<best){best=sl; strcpy(bg,line); bS=S;}
    }
  }
  printf("configs %ld fails(worst 1-swap local optimum violates) %ld min slack %.4f at %s S=%x\n",cnt,fails,best,bg,bS);
}
