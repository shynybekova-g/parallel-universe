from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2],[],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
wg=comm.Get_group();eg=wg.Incl(list(range(0,n,2)));sub=comm.Create(eg);eg.Free();wg.Free()
if sub!=MPI.COMM_NULL: out=[sub.scatter([int(v) for v in a] if r==0 else None,root=0)];sub.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
