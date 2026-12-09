from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2,3,4,1.5,2.5,3.5,4.5],[],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
x=array('i',[int(v) for v in a[:n]] if r==0 else [0]*n);y=array('d',a[n:] if r==0 else [0]*n);b=bytearray(MPI.INT.Pack_size(n,comm)+MPI.DOUBLE.Pack_size(n,comm))
if r==0:
    p=MPI.INT.Pack(x,b,0,comm);MPI.DOUBLE.Pack(y,b,p,comm)
comm.Bcast([b,MPI.PACKED],root=0)
if r:
    p=MPI.INT.Unpack(b,0,x,comm);MPI.DOUBLE.Unpack(b,p,y,comm);out=list(x)+list(y)
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
