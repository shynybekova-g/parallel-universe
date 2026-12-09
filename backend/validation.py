import math

def checked(task,n,a):
    if type(n) is not int or not 2<=n<=16 or not isinstance(a,list) or len(a)!=n:
        raise ValueError('Process count must be an integer from 2 to 16; one row per rank.')
    if not all(isinstance(x,list) and len(x)<=200 and all(type(v) in (int,float) and math.isfinite(v) and abs(v)<=100000 for v in x) for x in a):
        raise ValueError('Only finite numeric rows (max 200 elements, magnitude 100000).')
    def shape(f): return all(len(x)==(f(i) if callable(f) else f) for i,x in enumerate(a))
    def root(l): return len(a[0])==l and all(not x for x in a[1:])
    def ints(x): return all(int(v)==v for v in x)
    def allints(): return all(ints(x) for x in a)
    t=str(task); ok=False
    if t=='3':ok=shape(1) and all(ints(x) for i,x in enumerate(a) if i%2==0)
    elif t in ('5','SUM','MAX'):ok=all(a)
    elif t=='DOT':ok=shape(2)
    elif t=='7':ok=shape(lambda r:1 if r else 0) and allints()
    elif t=='13':ok=n-1<=len(a[0])<10 and root(len(a[0]))
    elif t=='15':ok=not a[0] and sum(bool(x) for x in a[1:])==1
    elif t=='18':ok=shape(1) and allints()
    elif t=='23':ok=shape(n-1) and allints()
    elif t=='24':ok=n%2==0 and all(1<=len(x)<=4 for x in a)
    elif t=='26':ok=shape(lambda r:2 if r else 0) and sorted(x[1] for x in a[1:])==list(range(1,n))
    elif t=='28':ok=root(2*(n-1)) and all(a[0][2*i] in (0,1) and (a[0][2*i] or ints([a[0][2*i+1]])) for i in range(n-1))
    elif t=='31':ok=root(5)
    elif t=='36':ok=root(3*n)
    elif t=='38':ok=root(n*(n+3)//2) and allints()
    elif t=='42':ok=shape(lambda r:r+2) and allints()
    elif t=='43':ok=shape(n)
    elif t=='47':ok=shape(n+1)
    elif t in ('48','57'):ok=shape(n+5) and allints()
    elif t=='51':ok=shape(n+5)
    elif t=='53':ok=shape(n) and allints()
    elif t=='60':ok=shape(lambda r:3 if r else 0) and allints()
    elif t=='61':ok=root(3*(n-1)) and all(ints(a[0][i:i+2]) for i in range(0,len(a[0]),3))
    elif t=='64':ok=shape(3) and all(ints([x[0],x[2]]) for x in a)
    elif t=='66':ok=root(2*n) and ints(a[0][:n])
    elif t=='70':ok=shape(lambda r:r+1 if r else 0) and all(ints(x[1:]) for x in a)
    elif t=='71':ok=root((n+1)//2) and allints()
    elif t=='74':ok=shape(lambda r:0 if r%2 else 3)
    elif t=='76':ok=all(len(x)==1 and x[0] in (0,1) for x in a[1:]) and len(a[0])==sum(x[0] for x in a[1:])
    elif t=='78':ok=all(x and x[0] in (0,1) and len(x)==(2 if x[0] else 1) for x in a) and any(x[0]==1 for x in a)
    elif t=='80':ok=shape(2) and allints() and {x[0] for x in a}=={1,2}
    elif t=='84':ok=root(1) and ints(a[0]) and 1<a[0][0]<=n
    elif t=='86':ok=n>=4 and n%2==0 and shape(lambda r:1 if r<2 else 0)
    elif t=='91':ok=n in (8,12) and shape(1)
    elif t=='94':
        if len(a[0])==4 and allints():
            m,k=a[0][:2];ok=m>0 and k>0 and m*k<=n and shape(lambda r:4 if r==0 else 2 if r<m*k else 0)
    elif t=='96':ok=n>=4 and n%2==0 and shape(1)
    elif t=='98':ok=n in (5,7,9) and shape(1) and allints()
    if not ok:raise ValueError('Task-specific input constraints are not satisfied.')
    return t
