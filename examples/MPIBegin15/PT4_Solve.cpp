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
Task("MPIBegin15");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(r){int q;pt>>q;readd(q);}
if(r){if(!a.empty())MPI_Send(a.data(),a.size(),MPI_DOUBLE,0,0,w);}else{MPI_Probe(MPI_ANY_SOURCE,0,w,&st);int q,s=st.MPI_SOURCE;MPI_Get_count(&st,MPI_DOUBLE,&q);out.resize(q);MPI_Recv(out.data(),q,MPI_DOUBLE,s,0,w,&st);out.push_back(s);}
for(size_t i=0;i<out.size();i++){if(i+1==out.size())pt<<int(out[i]);else pt<<out[i];}
}
