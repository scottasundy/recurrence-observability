// g++ -O3 -std=c++17 slab.cpp -o slab4 && ./slab4 > slab4.csv
#include <cmath>
#include <vector>
#include <random>
#include <iomanip>
#include <iostream>
using namespace std;
const int M=4,S=M*M,L=16;
const double K=.16,pi=acos(-1.);
void simulate(int d,double drive){
 double a=sqrt(d),H=a*L;
 int mid=int(100*H),J=mid+int(145*H)+1;
 vector<double> U(J),u(S*J),p(S*J),kick(S*J);
 for(int j=0;j<J;j++)U[j]=pi*(1+max(-1.,min(1.,(j-mid)/(4*H))));
 for(int t=0;t<70*L*L;t++){
    for(int j=mid-int(13*H);j<=mid+int(13*H);j++)
      kick[j]=K*(d*(sin(U[j+1]-U[j])+sin(U[j-1]-U[j]))-(sin(U[j])+sin(2*U[j]))/(L*L));
    for(int j=mid-int(13*H);j<=mid+int(13*H);j++) U[j]+=kick[j];
 }
 mt19937 rng(111); normal_distribution<double> noise(0.,1.e-7);
 // Integer coordinates (j,y,z), j=x+[d>=2]y+[d>=3]z. Transverse periods at constant j.
 for(int j=0;j<J;j++)for(int r=0;r<S;r++){
    double q=(j-mid)/H;
    u[j*S+r]=U[j]+.022*q*exp(-q*q/4)+(abs(q)<6?noise(rng):0);
 }
 p=u;
 for(int n=0;n<260*L;n++){
    if(n%8==0){
       double z[3],spread=0;
       for(int k=0;k<3;k++){
          double sum=0,ref=0;
          for(int r=0;r<S;r++){
             int j=mid-15*L; double h=pi*(k+1)/2;
             while(j<J-1 && u[j*S+r]<h)j++;
             double x=(j-mid-1+(h-u[(j-1)*S+r])/(u[j*S+r]-u[(j-1)*S+r]))/a;
             if(r==0)ref=x;
             spread=max(spread,abs(x-ref));sum+=x;
          }
          z[k]=sum/S;
       }
       cout<<d<<","<<drive<<","<<n<<","<<z[1]<<","<<z[2]-z[0]<<","<<spread<<"\n";
    }
    double F=n<60*L?drive*.4*(1-cos(2*pi*n/(60*L)))/(60*L):0;
    fill(kick.begin(),kick.end(),0.);
    for(int j=0;j<J-1;j++)for(int r=0;r<S;r++){
       int i=j*S+r;
       int nb[3]={i+S,i+(d>=2?S:0)+(r%M==M-1?1-M:1),i+(d>=3?S:0)+(r/M==M-1?M-S:M)};
       for(int l:nb){double f=K*sin(u[l]-u[i]);kick[i]+=f;kick[l]-=f;}
    }
    for(int i=S;i<(J-1)*S;i++)
       p[i]=2*u[i]-p[i]+kick[i]-K*(sin(u[i])+sin(2*u[i]))/(L*L)-F*a*.5*(u[i+S]-u[i-S]);
    for(auto &val:p)if(abs(val)<1e-90)val=0; p.swap(u);
 }
}
int main(){
 cout<<setprecision(14)<<"d,drive,step,center,width,spread\n";
 for(int d:{1,2,3}) for(double drive:{0.,.7}) simulate(d,drive);
}
