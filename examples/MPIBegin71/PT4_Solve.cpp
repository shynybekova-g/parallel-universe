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
Task("MPIBegin71");
int flag;MPI_Initialized(&flag);if(!flag)return;
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
auto readi=[&](int k){while(k--){int x;pt>>x;a.push_back(x);}};
auto readd=[&](int k){while(k--){double x;pt>>x;a.push_back(x);}};
if(!r)readi((n+1)/2);
MPI_Group wg,eg;MPI_Comm_group(w,&wg);vector<int> ranks;for(int i=0;i<n;i+=2)ranks.push_back(i);MPI_Group_incl(wg,ranks.size(),ranks.data(),&eg);MPI_Comm sub;MPI_Comm_create(w,eg,&sub);MPI_Group_free(&eg);MPI_Group_free(&wg);if(sub!=MPI_COMM_NULL){vector<int>b(a.begin(),a.end());int x;MPI_Scatter(b.data(),1,MPI_INT,&x,1,MPI_INT,0,sub);out={double(x)};MPI_Comm_free(&sub);}
for(size_t i=0;i<out.size();i++){if(true)pt<<int(out[i]);else pt<<out[i];}
}
