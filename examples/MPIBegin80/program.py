from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,10],[2,11],[1,12],[2,13]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
sub=comm.Split(int(a[0]),r);out=sub.allgather(int(a[1]));sub.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
