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
vector<vector<double>> data={{2},{},{},{}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
int m=r?0:int(a[0]);MPI_Bcast(&m,1,MPI_INT,0,w);int ds[2]={m,n/m},ps[2]={0,0};MPI_Comm cart;MPI_Cart_create(w,2,ds,ps,0,&cart);if(cart!=MPI_COMM_NULL){int xy[2];MPI_Cart_coords(cart,r,2,xy);out={double(xy[0]),double(xy[1])};MPI_Comm_free(&cart);}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
