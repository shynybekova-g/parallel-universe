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
vector<vector<double>> data={{1,2,3},{2,3,4},{3,4,5},{4,5,6}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
out.resize(n-1);for(int s=0;s<n;s++)if(s!=r){int x=a[s-(s>r)],y;if(r<s){MPI_Send(&x,1,MPI_INT,s,0,w);MPI_Recv(&y,1,MPI_INT,s,0,w,&st);}else{MPI_Recv(&y,1,MPI_INT,s,0,w,&st);MPI_Send(&x,1,MPI_INT,s,0,w);}out[s-(s>r)]=y;}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
