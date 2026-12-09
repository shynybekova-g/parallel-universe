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
Task("MPIBegin80");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
readi(2);
MPI_Comm sub;MPI_Comm_split(w,int(a[0]),r,&sub);int k;MPI_Comm_size(sub,&k);int x=a[1];vector<int>b(k);MPI_Allgather(&x,1,MPI_INT,b.data(),1,MPI_INT,sub);out.assign(b.begin(),b.end());MPI_Comm_free(&sub);
for(size_t i=0;i<out.size();i++){if(true)pt<<int(out[i]);else pt<<out[i];}
}
