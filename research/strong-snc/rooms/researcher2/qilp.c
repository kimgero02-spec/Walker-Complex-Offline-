#include <stdio.h>
int Q[6]={50,56,11,17,36,12}; /* 비트마스크 */
int main(){ int M=40,n[6],best=999,bd=999,bo=999,be=999; int bn[6],dn[6],on[6],en[6];
 Q[0]=(1<<1)|(1<<4)|(1<<5);Q[1]=(1<<3)|(1<<4)|(1<<5);Q[2]=(1<<0)|(1<<1)|(1<<3);
 Q[3]=(1<<0)|(1<<4);Q[4]=(1<<2)|(1<<5);Q[5]=(1<<2)|(1<<3);
 for(long c=0;c<4096000000L;c++){long t=c;int s=0;for(int i=0;i<6;i++){n[i]=t%M+1;t/=M;s+=n[i];}
  int ok=1;
  for(int i=0;i<6&&ok;i++){int f=0;for(int I=Q[i];I&&!f;I=(I-1)&Q[i]){int a=0,u=0,b=0;for(int j=0;j<6;j++)if(I>>j&1){a+=n[j];u|=Q[j];}
     u&=~Q[i];for(int j=0;j<6;j++)if(u>>j&1)b+=n[j]; if(a>b)f=1;} ok=f;}
  if(!ok)continue;
  int out[6],in[6]={0},mo=999,maxo=0;for(int i=0;i<6;i++){out[i]=0;for(int j=0;j<6;j++)if(Q[i]>>j&1){out[i]+=n[j];in[j]+=n[i];}if(out[i]<mo)mo=out[i];if(out[i]>maxo)maxo=out[i];}
  if(s<best){best=s;for(int i=0;i<6;i++)bn[i]=n[i];}
  if(mo<bd){bd=mo;for(int i=0;i<6;i++)dn[i]=n[i];}
  /* out-regular: k 최소 = max_i out_i */
  for(int k=maxo;k<=maxo+25&&k<bo;k++){int g=1;for(int i=0;i<6;i++){int r=k-out[i];if(r>(n[i]-1)/2)g=0;}
     if(g){bo=k;for(int i=0;i<6;i++)on[i]=n[i];
       break;}}
  int eu=1;for(int i=0;i<6;i++)if(in[i]!=out[i])eu=0; if(eu&&s<be){be=s;for(int i=0;i<6;i++)en[i]=n[i];}
 }
 #define P(t,v,a) printf(t " %d :",v);if(v<999)for(int i=0;i<6;i++)printf(" %d",a[i]);puts("");
 P("min order",best,bn) P("min delta+",bd,dn) P("min outreg k",bo,on) P("eulerian order",be,en)}
