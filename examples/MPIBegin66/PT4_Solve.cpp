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
Task("MPIBegin66");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r){readi(n);readd(n);}
int bi,bd;MPI_Pack_size(n,MPI_INT,w,&bi);MPI_Pack_size(n,MPI_DOUBLE,w,&bd);vector<char>b(bi+bd,0);vector<int>x(n);vector<double>y(n);int pos=0;if(!r){copy(a.begin(),a.begin()+n,x.begin());copy(a.begin()+n,a.end(),y.begin());MPI_Pack(x.data(),n,MPI_INT,b.data(),b.size(),&pos,w);MPI_Pack(y.data(),n,MPI_DOUBLE,b.data(),b.size(),&pos,w);}MPI_Bcast(b.data(),b.size(),MPI_PACKED,0,w);if(r){pos=0;MPI_Unpack(b.data(),b.size(),&pos,x.data(),n,MPI_INT,w);MPI_Unpack(b.data(),b.size(),&pos,y.data(),n,MPI_DOUBLE,w);out.assign(x.begin(),x.end());out.insert(out.end(),y.begin(),y.end());}
for(size_t i=0;i<out.size();i++){if(i<size_t(n))pt<<int(out[i]);else pt<<out[i];}
}
