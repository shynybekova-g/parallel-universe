#define MSMPI_NO_SAL
#include <mpi.h>
#include <vector>
#include <numeric>
#include <algorithm>
#include <iostream>
#include <cstdlib>
using namespace std;
int main(int argc,char** argv){
 MPI_Init(&argc,&argv);int r,p;MPI_Comm_rank(MPI_COMM_WORLD,&r);MPI_Comm_size(MPI_COMM_WORLD,&p);
 int n=argc>1?atoi(argv[1]):1000,repeat=argc>2?atoi(argv[2]):3;
 if(n<1||n>8000000||repeat<1||repeat>9){MPI_Finalize();return 1;}
 vector<int> count(p),disp(p);for(int i=0;i<p;i++){count[i]=n/p+(i<n%p);disp[i]=i?disp[i-1]+count[i-1]:0;}
 vector<long long> input(r==0?n:0),part(count[r]);if(r==0)iota(input.begin(),input.end(),1LL);
 long long total=0;vector<double> times;
 for(int i=0;i<repeat;i++){MPI_Barrier(MPI_COMM_WORLD);double t=MPI_Wtime();MPI_Scatterv(input.data(),count.data(),disp.data(),MPI_LONG_LONG_INT,part.data(),count[r],MPI_LONG_LONG_INT,0,MPI_COMM_WORLD);long long s=accumulate(part.begin(),part.end(),0LL);MPI_Reduce(&s,&total,1,MPI_LONG_LONG_INT,MPI_SUM,0,MPI_COMM_WORLD);double dt=MPI_Wtime()-t,maxdt;MPI_Reduce(&dt,&maxdt,1,MPI_DOUBLE,MPI_MAX,0,MPI_COMM_WORLD);if(!r)times.push_back(maxdt);}
 if(!r){sort(times.begin(),times.end());double med=(times[(repeat-1)/2]+times[repeat/2])/2;cout<<"Processes: "<<p<<"; N: "<<n<<"; sum: "<<total<<"; median seconds: "<<med<<endl;}
 MPI_Finalize();return 0;
}
