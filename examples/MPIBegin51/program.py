from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2,3,4,5,6,7,1,2],[2,3,4,5,6,7,1,2,3],[3,4,5,6,7,1,2,3,4],[4,5,6,7,1,2,3,4,5]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
b=array('d',a);c=array('d',[0]*(n+5));comm.Allreduce(b,c,op=MPI.PROD);out=list(c)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
