/* k점 sink 없는 유향 단순 그래프의 동형 대표 출력 (out 비트마스크) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int c,char**v){int k=atoi(v[1]);int m=k*(k-1)/2;long N=1;for(int i=0;i<m;i++)N*=3;
 char*seen=calloc(N,1);int E[21][2],e=0,id[8][8];for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){E[e][0]=i;E[e][1]=j;id[i][j]=e;e++;}
 long pw[22]={1};for(int i=1;i<22;i++)pw[i]=pw[i-1]*3;
 static int P[5040][8];int np=0,p[8];int tot=1;for(int i=0;i<k;i++)tot*=k;
 for(int x=0;x<tot;x++){int t=x,u=0,ok=1;for(int i=0;i<k;i++){p[i]=t%k;t/=k;if(u>>p[i]&1)ok=0;u|=1<<p[i];}if(ok){memcpy(P[np++],p,sizeof p);}}
 for(long g=0;g<N;g++){if(seen[g])continue;int d[21];long t=g;for(int i=0;i<m;i++){d[i]=t%3;t/=3;}
  for(int q=0;q<np;q++){long h=0;for(int i=0;i<m;i++){if(!d[i])continue;int a=P[q][E[i][0]],b=P[q][E[i][1]],x=d[i];if(a>b){int s=a;a=b;b=s;x=3-x;}h+=x*pw[id[a][b]];}seen[h]=1;}
  int out[8]={0};for(int i=0;i<m;i++){if(d[i]==1)out[E[i][0]]|=1<<E[i][1];if(d[i]==2)out[E[i][1]]|=1<<E[i][0];}
  int ok=1;for(int i=0;i<k;i++)if(!out[i])ok=0;if(ok){for(int i=0;i<k;i++)printf("%d ",out[i]);puts("");}}}
