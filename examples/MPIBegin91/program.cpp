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
vector<vector<double>> data={{1},{2},{3},{4},{5},{6},{7},{8}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
int ds[3]={2,2,n/4},ps[3]={0,0,0},keep[3]={0,1,0};MPI_Comm cart,sub;MPI_Cart_create(w,3,ds,ps,0,&cart);MPI_Cart_sub(cart,keep,&sub);int s;MPI_Comm_rank(sub,&s);double x;MPI_Reduce(a.data(),&x,1,MPI_DOUBLE,MPI_PROD,0,sub);if(!s)out={x};MPI_Comm_free(&sub);MPI_Comm_free(&cart);
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
