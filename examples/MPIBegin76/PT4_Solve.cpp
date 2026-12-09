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
Task("MPIBegin76");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r){int q;pt>>q;readd(q);}else readi(1);
MPI_Comm sub;MPI_Comm_split(w,(!r||a[0]==1)?1:MPI_UNDEFINED,r,&sub);if(sub!=MPI_COMM_NULL){double x;if(!r)a.insert(a.begin(),0);MPI_Scatter(a.data(),1,MPI_DOUBLE,&x,1,MPI_DOUBLE,0,sub);if(r)out={x};MPI_Comm_free(&sub);}
for(size_t i=0;i<out.size();i++){if(false)pt<<int(out[i]);else pt<<out[i];}
}
