from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[2],[],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
m=comm.bcast(int(a[0]) if r==0 else None,root=0);cart=comm.Create_cart([m,n//m],[False,False],False)
if cart!=MPI.COMM_NULL: out=cart.Get_coords(r);cart.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
