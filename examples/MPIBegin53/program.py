from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2,3,4],[2,3,4,5],[3,4,5,6],[4,5,6,7]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
b=array('i',[int(x) for x in a]);c=array('i',[0]);comm.Reduce_scatter(b,c,[1]*n,op=MPI.SUM);out=list(c)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
