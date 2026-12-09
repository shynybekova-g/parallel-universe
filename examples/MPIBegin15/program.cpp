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
vector<vector<double>> data={{},{2.5,4.5,7},{},{}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
if(r){if(!a.empty())MPI_Send(a.data(),a.size(),MPI_DOUBLE,0,0,w);}else{MPI_Probe(MPI_ANY_SOURCE,0,w,&st);int q,s=st.MPI_SOURCE;MPI_Get_count(&st,MPI_DOUBLE,&q);out.resize(q);MPI_Recv(out.data(),q,MPI_DOUBLE,s,0,w,&st);out.push_back(s);}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
