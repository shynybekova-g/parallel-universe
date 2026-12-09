from mpi4py import MPI
from array import array
comm=MPI.COMM_WORLD
r=comm.Get_rank(); n=comm.Get_size()
status=MPI.Status()
data=[[1],[2],[3],[4],[5]]
if n!=len(data):
    if r==0: print("Expected",len(data),"processes")
    raise SystemExit(1)
a=data[r];out=[]
ns=[[j for j in range(1,n,2)] if i==0 else [0,i+1] if i%2 else [i-1] for i in range(n)];edges=[v for x in ns for v in x];idx=[sum(len(x) for x in ns[:i+1]) for i in range(n)];graph=comm.Create_graph(idx,edges,False)
for s in sorted(graph.Get_neighbors(r)):
    if r<s: graph.send(int(a[0]),s,0);out.append(graph.recv(source=s,tag=0))
    else: out.append(graph.recv(source=s,tag=0));graph.send(int(a[0]),s,0)
graph.Free()
for i in range(n):
    comm.Barrier()
    if i==r: print(f"P{r}:",*out,flush=True)
