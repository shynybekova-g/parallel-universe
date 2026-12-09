from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2],[1],[0],[1]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
sub=comm.Split(1 if r==0 or a[0]==1 else MPI.UNDEFINED,r)
if sub!=MPI.COMM_NULL:
    x=sub.scatter([0]+a if r==0 else None,root=0);out=[x] if r else [];sub.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
