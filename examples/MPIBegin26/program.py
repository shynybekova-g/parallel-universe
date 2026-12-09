from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[],[1.5,3],[2.5,2],[3.5,1]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
if r: comm.send(a[0],0,int(a[1]))
else: out=[comm.recv(source=MPI.ANY_SOURCE,tag=t) for t in range(1,n)]
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
