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
Task("MPIBegin84");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r)readi(1);
int m=r?0:int(a[0]);MPI_Bcast(&m,1,MPI_INT,0,w);int ds[2]={m,n/m},ps[2]={0,0};MPI_Comm cart;MPI_Cart_create(w,2,ds,ps,0,&cart);if(cart!=MPI_COMM_NULL){int xy[2];MPI_Cart_coords(cart,r,2,xy);out={double(xy[0]),double(xy[1])};MPI_Comm_free(&cart);}
for(size_t i=0;i<out.size();i++){if(true)pt<<int(out[i]);else pt<<out[i];}
}
