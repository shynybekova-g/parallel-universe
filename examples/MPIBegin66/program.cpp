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
vector<vector<double>> data={{1,2,3,4,1.5,2.5,3.5,4.5},{},{},{}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
int bi,bd;MPI_Pack_size(n,MPI_INT,w,&bi);MPI_Pack_size(n,MPI_DOUBLE,w,&bd);vector<char>b(bi+bd,0);vector<int>x(n);vector<double>y(n);int pos=0;if(!r){copy(a.begin(),a.begin()+n,x.begin());copy(a.begin()+n,a.end(),y.begin());MPI_Pack(x.data(),n,MPI_INT,b.data(),b.size(),&pos,w);MPI_Pack(y.data(),n,MPI_DOUBLE,b.data(),b.size(),&pos,w);}MPI_Bcast(b.data(),b.size(),MPI_PACKED,0,w);if(r){pos=0;MPI_Unpack(b.data(),b.size(),&pos,x.data(),n,MPI_INT,w);MPI_Unpack(b.data(),b.size(),&pos,y.data(),n,MPI_DOUBLE,w);out.assign(x.begin(),x.end());out.insert(out.end(),y.begin(),y.end());}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
