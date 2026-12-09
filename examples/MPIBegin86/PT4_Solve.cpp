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
Task("MPIBegin86");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(r<2)readd(1);
int ds[2]={n/2,2},ps[2]={0,0},keep[2]={1,0};MPI_Comm cart,sub;MPI_Cart_create(w,2,ds,ps,0,&cart);MPI_Cart_sub(cart,keep,&sub);double x=r<2?a[0]:0;MPI_Bcast(&x,1,MPI_DOUBLE,0,sub);out={x};MPI_Comm_free(&sub);MPI_Comm_free(&cart);
for(size_t i=0;i<out.size();i++){if(false)pt<<int(out[i]);else pt<<out[i];}
}
