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
Task("MPIBegin28");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r)for(int s=1;s<n;s++){readi(1);if(a.back())readd(1);else readi(1);}
if(!r){for(int s=1;s<n;s++){int t=a[2*s-2];double x=a[2*s-1];if(t){MPI_Send(&x,1,MPI_DOUBLE,s,t,w);}else{int y=x;MPI_Send(&y,1,MPI_INT,s,t,w);}}}else{MPI_Probe(0,MPI_ANY_TAG,w,&st);typ=st.MPI_TAG;if(typ){double x;MPI_Recv(&x,1,MPI_DOUBLE,0,typ,w,&st);out={x};}else{int x;MPI_Recv(&x,1,MPI_INT,0,typ,w,&st);out={double(x)};}}
for(size_t i=0;i<out.size();i++){if(typ==0)pt<<int(out[i]);else pt<<out[i];}
}
