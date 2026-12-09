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
Task("MPIBegin38");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r)readi(n*(n+3)/2);
vector<int> counts(n),disp(n),b(a.begin(),a.end()),c(r+2);for(int i=0;i<n;i++){counts[i]=i+2;disp[i]=i*(i+3)/2;}MPI_Scatterv(b.data(),counts.data(),disp.data(),MPI_INT,c.data(),r+2,MPI_INT,0,w);out.assign(c.begin(),c.end());
for(size_t i=0;i<out.size();i++){if(true)pt<<int(out[i]);else pt<<out[i];}
}
