from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[0,2,1,1.5,0,4],[],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
if r==0:
    for s in range(1,n):
        t=int(a[2*s-2]); x=a[2*s-1]; comm.Send(array('d' if t else 'i',[x if t else int(x)]),s,t)
else:
    comm.Probe(0,MPI.ANY_TAG,status); t=status.Get_tag();b=array('d' if t else 'i',[0]);comm.Recv(b,0,t);out=list(b)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
