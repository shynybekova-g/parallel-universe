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
vector<vector<double>> data={{1,2,3,4,5},{2,3,4,5,6},{3,4,5,6,7},{4,5,6,7,1}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
vector<int> count(n,2),sd(n),rd(n);for(int i=0;i<n;i++){sd[i]=n-1-i;rd[i]=2*i;}out.resize(2*n);MPI_Alltoallv(a.data(),count.data(),sd.data(),MPI_DOUBLE,out.data(),count.data(),rd.data(),MPI_DOUBLE,w);
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
