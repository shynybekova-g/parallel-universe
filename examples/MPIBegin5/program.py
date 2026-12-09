from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2],[2,3,4],[3,4,5,6],[4,5,6,7,1]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
out=[sum(a)/(len(a) if r%2 else 1)]
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
