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
for s in range(n):
    if s==r: continue
    x=int(a[s-(s>r)])
    if r<s: comm.send(x,s,0);out.append(comm.recv(source=s,tag=0))
    else: out.append(comm.recv(source=s,tag=0));comm.send(x,s,0)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
