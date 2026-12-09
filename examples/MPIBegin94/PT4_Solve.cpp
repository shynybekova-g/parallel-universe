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
Task("MPIBegin94");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r)readi(2);int d[2]={0,0};if(!r){d[0]=a[0];d[1]=a[1];}MPI_Bcast(d,2,MPI_INT,0,w);if(r<d[0]*d[1])readi(2);
int ds[2]={0,0};if(!r){ds[0]=a[0];ds[1]=a[1];}MPI_Bcast(ds,2,MPI_INT,0,w);int ps[2]={0,1};MPI_Comm cart;MPI_Cart_create(w,2,ds,ps,0,&cart);if(cart!=MPI_COMM_NULL){int off=r?0:2,xy[2]={int(a[off]),int(a[off+1])},q=-1;if(xy[0]>=0&&xy[0]<ds[0])MPI_Cart_rank(cart,xy,&q);out={double(q)};MPI_Comm_free(&cart);}
for(size_t i=0;i<out.size();i++){if(true)pt<<int(out[i]);else pt<<out[i];}
}
