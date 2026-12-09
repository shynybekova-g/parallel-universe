from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[2,2,0,3],[0,3],[1,2],[1,3]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
ds=comm.bcast([int(x) for x in a[:2]] if r==0 else None,root=0);cart=comm.Create_cart(ds,[False,True],False)
if cart!=MPI.COMM_NULL:
    x,y=map(int,a if r else a[2:]);out=[cart.Get_cart_rank([x,y]) if 0<=x<ds[0] else -1];cart.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
