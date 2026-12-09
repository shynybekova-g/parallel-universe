from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1],[2],[3],[4]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
cart=comm.Create_cart([2,n//2],[False,True],False);src,dst=cart.Shift(1,1);out=[cart.sendrecv(a[0],dst,0,source=src,recvtag=0)];cart.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
