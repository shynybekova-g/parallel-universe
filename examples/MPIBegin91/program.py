from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1],[2],[3],[4],[5],[6],[7],[8]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
cart=comm.Create_cart([2,2,n//4],[False]*3,False);sub=cart.Sub([False,True,False]);x=sub.reduce(a[0],op=MPI.PROD,root=0);out=[x] if sub.Get_rank()==0 else [];sub.Free();cart.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
