from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1],[2],[3],[4]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
prev=(r+n-1)%n; nxt=(r+1)%n
if r==0:
    comm.send(int(a[0]),nxt,0); out=[comm.recv(source=prev,tag=0)]
else:
    out=[comm.recv(source=prev,tag=0)];comm.send(int(a[0]),nxt,0)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
