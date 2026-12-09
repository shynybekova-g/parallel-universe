from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[],[2,3,4],[3,4,5],[4,5,6]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
t=MPI.INT.Create_contiguous(3);t.Commit();b=array('i',[int(x) for x in a] if r else [0]*3);c=array('i',[0]*(3*n));comm.Gather([b,1,t],[c,1,t] if r==0 else None,root=0);out=list(c[3:]) if r==0 else [];t.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
