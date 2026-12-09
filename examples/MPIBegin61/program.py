from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,2,0.5,2,3,1.5,3,4,2.5],[],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
import ctypes as ct
class Item(ct.Structure):
    _fields_=[('x',ct.c_int),('y',ct.c_int),('z',ct.c_double)]
raw=MPI.Datatype.Create_struct([1,1,1],[Item.x.offset,Item.y.offset,Item.z.offset],[MPI.INT,MPI.INT,MPI.DOUBLE]);t=raw.Create_resized(0,ct.sizeof(Item));t.Commit();raw.Free()
b=(Item*n)();q=Item()
if r==0:
    for i in range(1,n): b[i]=Item(int(a[3*i-3]),int(a[3*i-2]),a[3*i-1])
comm.Scatter([memoryview(b).cast('B'),1,t] if r==0 else None,[memoryview(q).cast('B'),1,t],root=0);out=[q.x,q.y,q.z] if r else [];t.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
