from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,0.5],[0],[1,2.5],[0]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
sub=comm.Split(1 if a[0]==1 else MPI.UNDEFINED,r)
if sub!=MPI.COMM_NULL:
    k=sub.Get_size();b=sub.gather(a[1],root=k-1);out=b if b is not None else [];sub.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
