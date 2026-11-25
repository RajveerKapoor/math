/* inertia filter: reads graph6 (n<=40), computes eigenvalues by cyclic Jacobi, prints graphs with n- <= K (argv[1]) and reports n+,n0,n- distribution */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int n; double a[40][40];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) for(j=0;j<n;j++) a[i][j]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){a[i][j]=a[j][i]=1;} bit--; } }
void jacobi(double ev[]){ for(int sweep=0;sweep<60;sweep++){ double off=0; for(int p=0;p<n;p++) for(int q=p+1;q<n;q++) off+=a[p][q]*a[p][q]; if(off<1e-22) break;
    for(int p=0;p<n;p++) for(int q=p+1;q<n;q++){ if(fabs(a[p][q])<1e-300) continue; double th=(a[q][q]-a[p][p])/(2*a[p][q]); double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)); double c=1/sqrt(t*t+1), s=t*c;
      for(int k=0;k<n;k++){ double akp=a[k][p], akq=a[k][q]; a[k][p]=c*akp-s*akq; a[k][q]=s*akp+c*akq; }
      for(int k=0;k<n;k++){ double apk=a[p][k], aqk=a[q][k]; a[p][k]=c*apk-s*aqk; a[q][k]=s*apk+c*aqk; } } }
  for(int i=0;i<n;i++) ev[i]=a[i][i]; }
int main(int argc,char**argv){ int K=atoi(argv[1]); char line[2048]; long tot=0,kept=0; static long dist[41][41]; double ev[40];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line); tot++; jacobi(ev);
    int np=0,nn=0; for(int i=0;i<n;i++){ if(ev[i]>1e-8) np++; else if(ev[i]<-1e-8) nn++; }
    if(nn<=K){ kept++; dist[np][nn]++; if(argc>2) printf("%s %d %d %d\n",line,np,n-np-nn,nn); } }
  fprintf(stderr,"total=%ld with n-<=%d: %ld   (n+,n-) counts:",tot,K,kept); for(int i=0;i<=40;i++) for(int j=0;j<=K;j++) if(dist[i][j]) fprintf(stderr," (%d,%d):%ld",i,j,dist[i][j]); fprintf(stderr,"\n"); }
