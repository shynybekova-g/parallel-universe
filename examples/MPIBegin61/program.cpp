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
vector<vector<double>> data={{1,2,0.5,2,3,1.5,3,4,2.5},{},{},{}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
struct Item{int x,y;double z;};Item q{};MPI_Datatype raw,t;int bl[3]={1,1,1};MPI_Aint ds[3]={offsetof(Item,x),offsetof(Item,y),offsetof(Item,z)};MPI_Datatype ty[3]={MPI_INT,MPI_INT,MPI_DOUBLE};MPI_Type_create_struct(3,bl,ds,ty,&raw);MPI_Type_create_resized(raw,0,sizeof(Item),&t);MPI_Type_commit(&t);MPI_Type_free(&raw);vector<Item>b(n);if(!r)for(int i=1;i<n;i++)b[i]={int(a[3*i-3]),int(a[3*i-2]),a[3*i-1]};MPI_Scatter(b.data(),1,t,&q,1,t,0,w);if(r)out={double(q.x),double(q.y),q.z};MPI_Type_free(&t);
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
