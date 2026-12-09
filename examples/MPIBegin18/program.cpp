#define MSMPI_NO_SAL
#include <mpi.h>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cstddef>
#include <iostream>
#include <iomanip>
using namespace std;
int main(int argc,char** argv){
MPI_Init(&argc,&argv);
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
vector<vector<double>> data={{1},{2},{3},{4}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
int x=a[0],y=0,prev=(r+n-1)%n,next=(r+1)%n; if(r==0){MPI_Send(&x,1,MPI_INT,next,0,w);MPI_Recv(&y,1,MPI_INT,prev,0,w,&st);}else{MPI_Recv(&y,1,MPI_INT,prev,0,w,&st);MPI_Send(&x,1,MPI_INT,next,0,w);}out={double(y)};
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
