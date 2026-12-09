from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[],[2.5,4.5,7],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
if r:
    if a: comm.send(a,0,0)
else:
    out=comm.recv(source=MPI.ANY_SOURCE,tag=0,status=status);out.append(status.Get_source())
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
