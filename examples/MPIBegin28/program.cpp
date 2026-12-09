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
vector<vector<double>> data={{0,2,1,1.5,0,4},{},{},{}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
if(!r){for(int s=1;s<n;s++){int t=a[2*s-2];double x=a[2*s-1];if(t){MPI_Send(&x,1,MPI_DOUBLE,s,t,w);}else{int y=x;MPI_Send(&y,1,MPI_INT,s,t,w);}}}else{MPI_Probe(0,MPI_ANY_TAG,w,&st);typ=st.MPI_TAG;if(typ){double x;MPI_Recv(&x,1,MPI_DOUBLE,0,typ,w,&st);out={x};}else{int x;MPI_Recv(&x,1,MPI_INT,0,typ,w,&st);out={double(x)};}}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
