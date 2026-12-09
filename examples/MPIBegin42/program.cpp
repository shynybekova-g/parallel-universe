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
vector<vector<double>> data={{1,2},{2,3,4},{3,4,5,6},{4,5,6,7,1}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
vector<int> counts(n),disp(n),b(a.begin(),a.end()),c(n*(n+3)/2);for(int i=0;i<n;i++){counts[i]=i+2;disp[i]=i*(i+3)/2;}MPI_Allgatherv(b.data(),r+2,MPI_INT,c.data(),counts.data(),disp.data(),MPI_INT,w);out.assign(c.begin(),c.end());
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
