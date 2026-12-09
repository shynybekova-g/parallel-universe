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
counts=[s+2 for s in range(n)];disp=[s*(s+3)//2 for s in range(n)];b=array('i',[int(x) for x in a]);c=array('i',[0]*(n*(n+3)//2));comm.Allgatherv(b,[c,counts,disp,MPI.INT]);out=list(c)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
