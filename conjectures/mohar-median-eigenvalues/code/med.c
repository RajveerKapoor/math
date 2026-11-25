/* For each graph6 (n<=40): count eigenvalues < -a (a=sqrt(d-1), d=argv[1]); violation of lower Mohar if count >= floor((n+1)/2).
   Report violations and the max fraction count/n, and near-ties |lambda + a| < 1e-7. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int n; double A[64][64];
void parse(char *s){ int i,j,bit=5; unsigned char *p=(unsigned char*)s; n=p[0]-63; p++;
  for(i=0;i<n;i++) for(j=0;j<n;j++) A[i][j]=0; int x=p[0]-63;
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit<0){p++; x=p[0]-63; bit=5;} if(x&(1<<bit)){A[i][j]=A[j][i]=1;} bit--; } }
void jacobi(double *ev){ for(int sweep=0;sweep<100;sweep++){ double off=0; for(int p=0;p<n;p++) for(int q=p+1;q<n;q++) off+=A[p][q]*A[p][q]; if(off<1e-24) break;
    for(int p=0;p<n;p++) for(int q=p+1;q<n;q++){ if(fabs(A[p][q])<1e-300) continue; double th=(A[q][q]-A[p][p])/(2*A[p][q]); double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)); double c=1/sqrt(t*t+1), s=t*c;
      for(int k=0;k<n;k++){ double akp=A[k][p], akq=A[k][q]; A[k][p]=c*akp-s*akq; A[k][q]=s*akp+c*akq; }
      for(int k=0;k<n;k++){ double apk=A[p][k], aqk=A[q][k]; A[p][k]=c*apk-s*aqk; A[q][k]=s*apk+c*aqk; } } }
  for(int i=0;i<n;i++) ev[i]=A[i][i]; }
int main(int argc,char**argv){ int d=atoi(argv[1]); double a=sqrt(d-1); char line[1024]; long tot=0,viol=0,ties=0; double best=0; char bestg[1024]="";
  double ev[64];
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; parse(line); tot++; jacobi(ev);
    int cnt=0, tie=0; for(int i=0;i<n;i++){ if(ev[i]< -a-1e-7) cnt++; else if(fabs(ev[i]+a)<=1e-7) tie=1; }
    if(tie) ties++;
    double fr=(double)cnt/n; if(fr>best){ best=fr; strcpy(bestg,line); }
    if(cnt>=(n+1)/2){ viol++; printf("VIOLATION d=%d %s n=%d count=%d\n",d,line,n,cnt); fflush(stdout); } }
  fprintf(stderr,"d=%d graphs=%ld violations=%ld near-ties=%ld max fraction below -sqrt(d-1) = %.4f (%s)\n",d,tot,viol,ties,best,bestg); }
