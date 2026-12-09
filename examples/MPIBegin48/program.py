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
b=array('i',[int(x) for x in a]);c=array('i',[0]*(n+5));comm.Reduce(b,c if r==0 else None,op=MPI.SUM,root=0);out=list(c) if r==0 else []
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
