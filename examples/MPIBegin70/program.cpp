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
vector<vector<double>> data={{},{1.5,2},{2.5,3,4},{3.5,4,5,6}};
if(n!=int(data.size())){if(!r)cerr<<"Expected "<<data.size()<<" processes\n";MPI_Finalize();return 1;}
a=data[r];
int bi,bd;MPI_Pack_size(n,MPI_INT,w,&bi);MPI_Pack_size(1,MPI_DOUBLE,w,&bd);vector<char>b(bi+bd);int pos=0;if(r){vector<int>x(a.begin()+1,a.end());MPI_Pack(a.data(),1,MPI_DOUBLE,b.data(),b.size(),&pos,w);MPI_Pack(x.data(),r,MPI_INT,b.data(),b.size(),&pos,w);MPI_Send(b.data(),pos,MPI_PACKED,0,0,w);}else for(int s=1;s<n;s++){MPI_Recv(b.data(),b.size(),MPI_PACKED,s,0,w,&st);int q;MPI_Get_count(&st,MPI_PACKED,&q);pos=0;double y;vector<int>x(s);MPI_Unpack(b.data(),q,&pos,&y,1,MPI_DOUBLE,w);MPI_Unpack(b.data(),q,&pos,x.data(),s,MPI_INT,w);out.push_back(y);out.insert(out.end(),x.begin(),x.end());}
for(int i=0;i<n;i++){MPI_Barrier(w);if(i==r){cout<<"P"<<r<<":";for(double x:out)cout<<" "<<setprecision(15)<<x;cout<<endl;}}
MPI_Finalize();return 0;
}
