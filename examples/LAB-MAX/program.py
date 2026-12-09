from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2,3],[2,3,4],[3,4,5],[4,5,6]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
out=[comm.allreduce(max(a),op=MPI.MAX)]
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
