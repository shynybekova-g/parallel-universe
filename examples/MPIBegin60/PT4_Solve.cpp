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
Task("MPIBegin60");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(r)readi(3);
MPI_Datatype t;MPI_Type_contiguous(3,MPI_INT,&t);MPI_Type_commit(&t);vector<int>b(3),c(3*n);if(r)copy(a.begin(),a.end(),b.begin());MPI_Gather(b.data(),1,t,c.data(),1,t,0,w);if(!r)out.assign(c.begin()+3,c.end());MPI_Type_free(&t);
for(size_t i=0;i<out.size();i++){if(true)pt<<int(out[i]);else pt<<out[i];}
}
