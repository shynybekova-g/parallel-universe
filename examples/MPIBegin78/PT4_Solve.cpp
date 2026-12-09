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
Task("MPIBegin78");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
readi(1);if(a[0]==1)readd(1);
MPI_Comm sub;MPI_Comm_split(w,a[0]==1?1:MPI_UNDEFINED,r,&sub);if(sub!=MPI_COMM_NULL){int k,s;MPI_Comm_size(sub,&k);MPI_Comm_rank(sub,&s);vector<double>b(k);MPI_Gather(&a[1],1,MPI_DOUBLE,b.data(),1,MPI_DOUBLE,k-1,sub);if(s==k-1)out=b;MPI_Comm_free(&sub);}
for(size_t i=0;i<out.size();i++){if(false)pt<<int(out[i]);else pt<<out[i];}
}
