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
Task("MPIBegin23");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
readi(n-1);
out.resize(n-1);for(int s=0;s<n;s++)if(s!=r){int x=a[s-(s>r)],y;if(r<s){MPI_Send(&x,1,MPI_INT,s,0,w);MPI_Recv(&y,1,MPI_INT,s,0,w,&st);}else{MPI_Recv(&y,1,MPI_INT,s,0,w,&st);MPI_Send(&x,1,MPI_INT,s,0,w);}out[s-(s>r)]=y;}
for(size_t i=0;i<out.size();i++){if(true)pt<<int(out[i]);else pt<<out[i];}
}
