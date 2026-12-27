from fractions import Fraction as F
import itertools, math
A=((3,2),(4,3));S=((3,4),(2,3));L=((3,-4),(-2,3));Id=((1,0),(0,1))
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def mv(a,v):return tuple(sum(x*y for x,y in zip(row,v)) for row in a)
def powm(a,n):
    r=Id
    while n:
        if n&1:r=mm(r,a)
        a=mm(a,a);n//=2
    return r
def ctr(t,p):return (t+p//2)%p-p//2
def tor(v,p):return tuple(x%p for x in v)
def matminusI(a):return tuple(tuple(v-int(k==j) for j,v in enumerate(row)) for k,row in enumerate(a))
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def piN(r):return tor(mv(L,r),41)
# Fully congruence-wrapped coordinate gauges compared by integer phase numerators.
M=173; N=113; h=(19,26); g=0; wraps=0
for t in range(12):
    r=tuple(v%N for v in mv(powm(A,t),h));r1=tuple(v%N for v in mv(A,r))
    if mv(A,r)!=r1:wraps+=1
    s=tor(mv(powm(S,11-t),(13,31)),M);s0=tor(mv(S,s),M)
    for p in itertools.product(range(-2,3),repeat=2):
      for pp in itertools.product(range(-2,3),repeat=2):
        v=tuple(i-j for i,j in zip(pp,mv(A,p)))
        d0=tor(tuple(i+j for i,j in zip(r,p)),N)
        d1=tor(tuple(i+j for i,j in zip(r1,pp)),N)
        assert tuple((b-a)%N for b,a in zip(d1,mv(A,d0)))==tor(v,N)
        assert (dot(v,s)-(dot(pp,s)-dot(p,s0)))%M==0
        g+=1
# Exact cyclic finite-grid and pulse fixture, m divisible by 5.
m=100;H=16;R=10;N=41;B=matminusI(powm(L,m))
ad=((B[1][1],-B[0][1]),(-B[1][0],B[0][0]));det=B[0][0]*B[1][1]-B[0][1]*B[1][0];D=abs(det)
b=(D//41,0); assert D%41==0 and piN(piN(piN(piN(piN((1,0))))))==(1,0)
pulse=list(range(H+2*R,m-2*R+1,R))
roots=set();ent=0;exception=0;maxlen=0;checks=0
for bits in itertools.product(range(2),repeat=len(pulse)):
    Fvec=tuple(sum(bit*mv(powm(L,m-1-j),(1,0))[i] for bit,j in zip(bits,pulse)) for i in range(2))
    raw=mv(ad,Fvec);y0=tuple((-k*(1 if det>0 else -1))%D for k in raw)
    x=tor(tuple(a+b for a,b in zip(b,y0)),D); assert x not in roots;roots.add(x)
    xs=[];near=[];digs=[]
    for i in range(m):
        xs.append(x);z=tuple((N*v+D//2)//D%N for v in x)
        ok=all(abs(ctr(N*v-D*j,D*N))*100<=D*N for v,j in zip(x,z));near.append(z if ok else None)
        v=tuple(ctr(k,D) for k in x);w=mv(L,v);x=tor(w,D)
        digs.append(any(i!=ctr(k,D) for i,k in zip(w,x)))
    assert x==xs[0]
    assert all(near[j]==tor(mv(powm(L,j),(1,0)),N) for j in range(H+1))
    longest=0;cur=0
    for v in digs*2:
        cur=0 if v else cur+1;longest=max(longest,cur)
    maxlen=max(maxlen,longest)
    starts=[];suc=[]
    for j in range(m):
        z=near[j]
        if z in (None,(0,0)):continue
        cur=z;ok=True
        for t in range(1,H+1):
            cur=piN(cur)
            if near[(j+t)%m]!=cur:ok=False;break
        scaled=tuple(ctr(N*v-D*j,D*N) for v,j in zip(xs[j],z))
        endpoint=mv(powm(L,H),scaled)
        endpointok=max(map(abs,scaled))*100<=N*D and max(map(abs,endpoint))*100<=N*D
        assert endpointok==ok;checks+=1
        if ok:
            suc.append(j);prev=near[(j-1)%m]
            if prev is None or piN(prev)!=z:starts.append(j)
    assert suc
    if not starts:
        assert all((N*v)%D==0 for v in x);exception+=1
    if len(starts)>1:
        assert min((t-s)%m for s in starts for t in starts if t!=s)>=H
    ent+=len(starts)
print("exact: gauge cases",g,"wrapped r→Ar steps",wraps,"pulse patterns",len(roots),"entrances",ent,"no-entrance exact roots",exception,"endpoint equivalence tests",checks,"max zero run",maxlen)

