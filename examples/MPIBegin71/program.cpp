#define MSMPI_NO_SAL
#include <mpi.h>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cstddef>
#include <iostream>
#include <iomanip>
using namespace std;
int main(int argc,char** argv){
MPI_Init(&argc,&argv);
int r,n,typ=0; MPI_Comm w=MPI_COMM_WORLD; MPI_Status st;
MPI_Comm_rank(w,&r); MPI_Comm_size(w,&n);
vector<double> a,out;
vector<vector<double>> data={{1,2},{},{},{}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
MPI_Group wg,eg;MPI_Comm_group(w,&wg);vector<int> ranks;for(int i=0;i<n;i+=2)ranks.push_back(i);MPI_Group_incl(wg,ranks.size(),ranks.data(),&eg);MPI_Comm sub;MPI_Comm_create(w,eg,&sub);MPI_Group_free(&eg);MPI_Group_free(&wg);if(sub!=MPI_COMM_NULL){vector<int>b(a.begin(),a.end());int x;MPI_Scatter(b.data(),1,MPI_INT,&x,1,MPI_INT,0,sub);out={double(x)};MPI_Comm_free(&sub);}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
