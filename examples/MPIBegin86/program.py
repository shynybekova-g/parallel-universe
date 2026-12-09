from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1.5],[2.5],[],[]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
cart=comm.Create_cart([n//2,2],[False,False],False);sub=cart.Sub([True,False]);out=[sub.bcast(a[0] if r<2 else None,root=0)];sub.Free();cart.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
