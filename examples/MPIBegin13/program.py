from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2,3,4,5],[],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
if r==0:
    for s in range(1,n): comm.Send(array('d',a[s-1:] if s==n-1 else a[s-1:s]),s,0)
else:
    b=array('d',[0]*9); comm.Recv(b,0,0,status); out=list(b[:status.Get_count(MPI.DOUBLE)])
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
