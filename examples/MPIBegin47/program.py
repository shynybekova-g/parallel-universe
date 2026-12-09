from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2,3,4,5],[2,3,4,5,6],[3,4,5,6,7],[4,5,6,7,1]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
b=array('d',a);c=array('d',[0]*(2*n));comm.Alltoallv([b,[2]*n,list(range(n-1,-1,-1)),MPI.DOUBLE],[c,[2]*n,[2*s for s in range(n)],MPI.DOUBLE]);out=list(c)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
