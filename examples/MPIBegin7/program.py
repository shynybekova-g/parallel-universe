from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[],[10],[20],[30]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
if r: comm.send(int(a[0]),0,0)
else: out=[comm.recv(source=s,tag=0) for s in range(1,n)]
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
