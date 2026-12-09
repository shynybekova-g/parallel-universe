from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[],[1.5,2],[2.5,3,4],[3.5,4,5,6]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
b=bytearray(MPI.INT.Pack_size(n,comm)+MPI.DOUBLE.Pack_size(1,comm))
if r:
    y=array('d',[a[0]]);x=array('i',[int(v) for v in a[1:]]);p=MPI.DOUBLE.Pack(y,b,0,comm);p=MPI.INT.Pack(x,b,p,comm);comm.Send([b,p,MPI.PACKED],0,0)
else:
    for s in range(1,n):
        comm.Recv([b,MPI.PACKED],s,0,status);y=array('d',[0]);x=array('i',[0]*s);p=MPI.DOUBLE.Unpack(b,0,y,comm);MPI.INT.Unpack(b,p,x,comm);out.extend(list(y)+list(x))
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
