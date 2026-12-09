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
vector<vector<double>> data={{1,2,3,4,5},{},{},{}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
if(!r){for(int s=1;s<n;s++){int q=s==n-1?a.size()-s+1:1;MPI_Send(a.data()+s-1,q,MPI_DOUBLE,s,0,w);}}else{out.resize(9);MPI_Recv(out.data(),9,MPI_DOUBLE,0,0,w,&st);int q;MPI_Get_count(&st,MPI_DOUBLE,&q);out.resize(q);}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
