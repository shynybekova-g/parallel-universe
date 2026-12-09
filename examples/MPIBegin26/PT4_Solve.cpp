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
Task("MPIBegin26");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(r){readd(1);readi(1);}
if(r){MPI_Send(a.data(),1,MPI_DOUBLE,0,int(a[1]),w);}else for(int t=1;t<n;t++){double x;MPI_Recv(&x,1,MPI_DOUBLE,MPI_ANY_SOURCE,t,w,&st);out.push_back(x);}
for(size_t i=0;i<out.size();i++){if(false)pt<<int(out[i]);else pt<<out[i];}
}
