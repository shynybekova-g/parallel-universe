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
vector<vector<double>> data={{1,0.5},{0},{1,2.5},{0}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
MPI_Comm sub;MPI_Comm_split(w,a[0]==1?1:MPI_UNDEFINED,r,&sub);if(sub!=MPI_COMM_NULL){int k,s;MPI_Comm_size(sub,&k);MPI_Comm_rank(sub,&s);vector<double>b(k);MPI_Gather(&a[1],1,MPI_DOUBLE,b.data(),1,MPI_DOUBLE,k-1,sub);if(s==k-1)out=b;MPI_Comm_free(&sub);}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
