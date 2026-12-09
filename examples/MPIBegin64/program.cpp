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
vector<vector<double>> data={{1,0.5,2},{2,1.5,3},{3,2.5,4},{4,3.5,5}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
struct Item{int x;double y;int z;};Item q{int(a[0]),a[1],int(a[2])};MPI_Datatype raw,t;int bl[3]={1,1,1};MPI_Aint ds[3]={offsetof(Item,x),offsetof(Item,y),offsetof(Item,z)};MPI_Datatype ty[3]={MPI_INT,MPI_DOUBLE,MPI_INT};MPI_Type_create_struct(3,bl,ds,ty,&raw);MPI_Type_create_resized(raw,0,sizeof(Item),&t);MPI_Type_commit(&t);MPI_Type_free(&raw);vector<Item>b(n);MPI_Allgather(&q,1,t,b.data(),1,t,w);for(auto x:b){out.push_back(x.x);out.push_back(x.y);out.push_back(x.z);}MPI_Type_free(&t);
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
