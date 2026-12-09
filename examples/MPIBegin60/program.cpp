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
vector<vector<double>> data={{},{2,3,4},{3,4,5},{4,5,6}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
MPI_Datatype t;MPI_Type_contiguous(3,MPI_INT,&t);MPI_Type_commit(&t);vector<int>b(3),c(3*n);if(r)copy(a.begin(),a.end(),b.begin());MPI_Gather(b.data(),1,t,c.data(),1,t,0,w);if(!r)out.assign(c.begin()+3,c.end());MPI_Type_free(&t);
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
