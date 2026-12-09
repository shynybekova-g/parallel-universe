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
int ds[2]={2,n/2},ps[2]={0,1},src,dst;MPI_Comm cart;MPI_Cart_create(w,2,ds,ps,0,&cart);MPI_Cart_shift(cart,1,1,&src,&dst);double x;MPI_Sendrecv(a.data(),1,MPI_DOUBLE,dst,0,&x,1,MPI_DOUBLE,src,0,cart,&st);out={x};MPI_Comm_free(&cart);
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
