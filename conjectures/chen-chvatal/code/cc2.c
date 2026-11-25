/* Chen-Chvatal conjecture for graph metrics: every connected graph either has a universal line or has >= n distinct lines.
   line(a,b) = {x : d(a,x)+d(x,b)=d(a,b) or d(x,a)+d(a,b)=d(x,b) or d(a,b)+d(b,x)=d(a,x)}  (contains a,b).
   Reads graph6 on stdin; prints violations; summary to stderr: per n, count, number with no universal line, min #lines/n among those. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long set;
int n; set adj[64]; int d[64][64];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) adj[i]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){adj[i]|=1ULL<<j; adj[j]|=1ULL<<i;} bit--; } }
int cmp(const void*a,const void*b){ set x=*(set*)a,y=*(set*)b; return x<y?-1:x>y; }
long cnt[65], nouni[65], mindiff[65]; long md[64]; int diamcnt[65][64];
int main(int argc,char**argv){ char line[4096]; set L[2100];
  for(int i=0;i<65;i++) mindiff[i]=1000000; for(int i=0;i<64;i++) md[i]=1000000;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line);
    int diam=0;
    for(int s=0;s<n;s++){ for(int t=0;t<n;t++) d[s][t]=-1; d[s][s]=0; int q[64],h=0,tl=0; q[tl++]=s;
      while(h<tl){ int u=q[h++]; for(set N=adj[u];N;N&=N-1){ int w=__builtin_ctzll(N); if(d[s][w]<0){ d[s][w]=d[s][u]+1; q[tl++]=w; } } }
      if(tl<n) goto next; for(int t=0;t<n;t++) if(d[s][t]>diam) diam=d[s][t]; }
    { set full=(n==64)?~0ULL:((1ULL<<n)-1); int m=0, uni=0;
      for(int a=0;a<n&&!uni;a++) for(int b=a+1;b<n;b++){ set S=0; int dab=d[a][b];
        for(int x=0;x<n;x++) if(d[a][x]+d[x][b]==dab || d[x][a]+dab==d[x][b] || dab+d[b][x]==d[a][x]) S|=1ULL<<x;
        if(S==full){ uni=1; break; } L[m++]=S; }
      cnt[n]++;
      if(!uni){ qsort(L,m,sizeof(set),cmp); int k=0; for(int i=0;i<m;i++) if(i==0||L[i]!=L[i-1]) k++;
        nouni[n]++; diamcnt[n][diam]++; if(k-n<mindiff[n]) mindiff[n]=k-n; if(k-n<md[diam]) md[diam]=k-n;
        if(k<n) { printf("CC VIOLATION %s n=%d lines=%d diam=%d\n",line,n,k,diam); fflush(stdout); }
        if(argc>1 && k-n<=atoi(argv[1])) { printf("tight %s n=%d lines=%d diam=%d\n",line,n,k,diam); } }
    }
    next:;
  }
  for(int i=1;i<65;i++) if(cnt[i]){ fprintf(stderr,"n=%d graphs=%ld no-universal-line=%ld min(lines-n)=%ld  diam-dist:",i,cnt[i],nouni[i],mindiff[i]);
    for(int D=0;D<64;D++) if(diamcnt[i][D]) fprintf(stderr," D%d:%d",D,diamcnt[i][D]); fprintf(stderr,"\n"); }  for(int D=0;D<64;D++) if(md[D]<1000000) fprintf(stderr,"  diam %d: min(lines-n)=%ld\n",D,md[D]);
}
