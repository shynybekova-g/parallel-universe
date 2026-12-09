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
vector<vector<double>> data={{1},{2},{3},{4},{5}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
vector<int> idx,edges;for(int i=0;i<n;i++){if(!i){for(int j=1;j<n;j+=2)edges.push_back(j);}else if(i%2){edges.push_back(0);edges.push_back(i+1);}else edges.push_back(i-1);idx.push_back(edges.size());}MPI_Comm graph;MPI_Graph_create(w,n,idx.data(),edges.data(),0,&graph);int k;MPI_Graph_neighbors_count(graph,r,&k);vector<int> ns(k);MPI_Graph_neighbors(graph,r,k,ns.data());sort(ns.begin(),ns.end());int x=a[0],y;for(int s:ns){if(r<s){MPI_Send(&x,1,MPI_INT,s,0,graph);MPI_Recv(&y,1,MPI_INT,s,0,graph,&st);}else{MPI_Recv(&y,1,MPI_INT,s,0,graph,&st);MPI_Send(&x,1,MPI_INT,s,0,graph);}out.push_back(y);}MPI_Comm_free(&graph);
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
