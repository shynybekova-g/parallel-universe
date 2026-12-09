#define MSMPI_NO_SAL
#include <windows.h>
#include "pt4.h"
#include "mpi.h"
#include <vector>
#include <algorithm>
#include <numeric>
#include <cstddef>
#include <iostream>
#include <iomanip>
using namespace std;
void Solve(){
Task("MPIBegin61");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r)for(int i=1;i<n;i++){readi(2);readd(1);}
struct Item{int x,y;double z;};Item q{};MPI_Datatype raw,t;int bl[3]={1,1,1};MPI_Aint ds[3]={offsetof(Item,x),offsetof(Item,y),offsetof(Item,z)};MPI_Datatype ty[3]={MPI_INT,MPI_INT,MPI_DOUBLE};MPI_Type_create_struct(3,bl,ds,ty,&raw);MPI_Type_create_resized(raw,0,sizeof(Item),&t);MPI_Type_commit(&t);MPI_Type_free(&raw);vector<Item>b(n);if(!r)for(int i=1;i<n;i++)b[i]={int(a[3*i-3]),int(a[3*i-2]),a[3*i-1]};MPI_Scatter(b.data(),1,t,&q,1,t,0,w);if(r)out={double(q.x),double(q.y),q.z};MPI_Type_free(&t);
for(size_t i=0;i<out.size();i++){if(i%3<2)pt<<int(out[i]);else pt<<out[i];}
}
