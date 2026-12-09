"""Native MPI benchmark: timer includes scatter, local sum, reduce; excludes launch."""
from mpi4py import MPI
from array import array
import sys, json, statistics
comm = MPI.COMM_WORLD
r, p = comm.Get_rank(), comm.Get_size()
n = int(sys.argv[1]) if len(sys.argv)>1 else 1000
repeat = int(sys.argv[2]) if len(sys.argv)>2 else 3
counts = [n//p+(i<n%p) for i in range(p)]
displs = [sum(counts[:i]) for i in range(p)]
source = array('q',range(1,n+1)) if r==0 else None
part = array('q',[0])*counts[r]
times=[]
for _ in range(repeat):
    comm.Barrier()
    t=MPI.Wtime()
    comm.Scatterv([source,counts,displs,MPI.LONG_LONG] if r==0 else None,part,root=0)
    total=comm.reduce(sum(part),op=MPI.SUM,root=0)
    elapsed=comm.reduce(MPI.Wtime()-t,op=MPI.MAX,root=0)
    if r==0: times.append(elapsed)
if r==0:
    print(json.dumps({'p':p,'n':n,'seconds':statistics.median(times),'samples':times,'sum':total,'correct':total==n*(n+1)//2}))
