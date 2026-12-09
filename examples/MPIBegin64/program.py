from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1,0.5,2],[2,1.5,3],[3,2.5,4],[4,3.5,5]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
import ctypes as ct
class Item(ct.Structure):
    _fields_=[('x',ct.c_int),('y',ct.c_double),('z',ct.c_int)]
raw=MPI.Datatype.Create_struct([1,1,1],[Item.x.offset,Item.y.offset,Item.z.offset],[MPI.INT,MPI.DOUBLE,MPI.INT]);t=raw.Create_resized(0,ct.sizeof(Item));t.Commit();raw.Free()
q=Item(int(a[0]),a[1],int(a[2]));b=(Item*n)();comm.Allgather([memoryview(q).cast('B'),1,t],[memoryview(b).cast('B'),1,t]);out=[v for x in b for v in [x.x,x.y,x.z]];t.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
