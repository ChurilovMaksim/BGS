from itertools import product, permutations
from fractions import Fraction as F
from collections import Counter,defaultdict
from math import factorial,prod,ceil,log,isqrt
import sys
counts=Counter()
def ck(c,k):
    if not c: raise ArithmeticError(k)
    counts[k]+=1
def parity(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2
def pats(n):return [tuple(x) for x in product(range(3),repeat=n) if list(x)==sorted(x)]
# Orbits with arbitrary sign subgroups: enumerate image sets once, then combine per-character reachable sign sets.
block={}
for n in (3,4,5):
    ps=list(permutations(range(n)))
    for u in pats(n)+[tuple(range(n))]:
        images=defaultdict(set)
        for p in ps:images[tuple(u[i] for i in p)].add(parity(p))
        D=factorial(n)//prod(factorial(v) for v in Counter(u).values())
        ck(len(images)==D,'2045_multinomial')
        ck(all(len(v)==(1 if len(set(u))==n else 2) for v in images.values()),'2045_sign_fibre')
        block[n,u]=images
H=[set(x for x in product((0,1),repeat=3) if all(sum(a*b for a,b in zip(x,l))%2==0 for l in constraints)) for constraints in [[],[(1,1,0)],[(1,0,1)],[(1,1,1)],[(1,0,0),(0,1,0)],[(1,1,0),(0,1,1)],[(1,0,0),(0,1,0),(0,0,1)]]]
for u,v,w in product(*[[tuple(range(n)),(0,)*(n-1)+(1,),tuple(i//2 for i in range(n))] for n in (3,4,5)]):
    ims=[block[n,p] for n,p in zip((3,4,5),(u,v,w))]
    J=[i for i,p in enumerate((u,v,w)) if len(set(p))==len(p)]
    for h in H:
        got=sum(bool(any(s in h for s in product(*(m[t] for m,t in zip(ims,img))))) for img in product(*ims))
        want=prod(map(len,ims))*len({tuple(s[i] for i in J) for s in h})//2**len(J)
        ck(got==want,'2045_joint_degree')
# Actual cat modulo odd N; exact recurrence, nonzero character and no-wrap threshold.
def C(a,b):return (3*a+4*b,2*a+3*b)
def center(x,h):return (x+h//2)%h-h//2
for h in (3,5,9,15,21,35,41,55,63,81,123):
    B=ceil(8*log(2*h))
    for a,b in product(range(h),repeat=2):
        if not(a or b):continue
        x,y=center(b,h),center(4*a+3*b,h);hit=False
        for j in range(B):
            if abs(x)*16>=h:hit=True;break
            x,y=y,center(6*y-x,h)
        ck(hit,'2046_escape')
# exact integer dynamic counts; split high/low sums checked versus physical phase enumeration.
for N,K in ((3,3),(5,1),(9,3),(15,5),(21,7),(25,5),(45,9),(15,15)):
    h=N//K
    def conv(d,physical):
        out={(0,0):1}
        for j in range(d):
            nxt=Counter()
            b0=(h-1 if j%2 else 0)
            for (x,y),p in out.items():
                X,Y=C(x,y)
                for b in physical(b0):nxt[X%N,(Y+b)%N]+=p
            out=nxt
        return out
    vals=lambda b0:[(b0+h*u+e)%N for u in range(K) for e in (0,1)]
    for d in (2,3,5,8):
        direct=conv(d,vals)
        split=conv(d,lambda b0:[(b0+h*u+e)%N for e in (0,1) for u in range(K)])
        ck(direct==split and sum(direct.values())==(2*K)**d,'2046_convolution')
        if h==1:ck(len(direct)==N*N and len(set(direct.values()))==1,'2046_exact_uniform')
    ck(len(set(vals(h-1)))==(2*K if h>1 else K),'2046_seam')
# Genuinely independent checks of angular stretch and symplectic bracket generation.
for q,p in product(range(-25,26),repeat=2):
    if not(q or p):continue
    for t in (F(3,2),F(2),F(5,3)):
        ck((abs(p/t)<=abs(q*t))==(abs(p)<=t*t*abs(q)),'2047_stretch')
# integer Fourier Lie generation via explicit path construction, not closure iteration.
def det(k,l):return k[0]*l[1]-k[1]*l[0]
def move(k,l):
    if det(k,l)==0:raise ArithmeticError('parallel')
    return tuple(a+b for a,b in zip(k,l))
for m,n in product(range(-20,21),repeat=2):
    if not(m or n):continue
    if m==0:
        k=(1,0)
        for _ in range(abs(n)): k=move(k,(0,1 if n>0 else -1))
        k=move(k,(-1,0))
    else:
        j=1 if n>=0 else -1;k=(0,j)
        for _ in range(abs(m)):k=move(k,(1 if m>0 else -1,0))
        for _ in range(abs(n-j)):k=move(k,(0,1 if n>j else -1))
    ck(k==(m,n),'2047_Lie_path')
# Alias formula in finite cyclotomic residue field. Direct individual geometric sums exact.
for N in (3,5,7,9,15,21,41,55):
    p=2*N+1
    while any(p%d==0 for d in range(2,isqrt(p)+1)):p+=2*N
    root=next(g for g in range(2,p) if pow(g,N,p)==1 and len({pow(g,j,p) for j in range(N)})==N)
    sums={k:sum(pow(root,k*j,p) for j in range(N))*pow(N,-1,p)%p for k in range(N)}
    for w in range(-N//2+1,N//2+1):
        for ell in range(-3*N,3*N+1):
            ck(sums[(ell-w)%N]==int((ell-w)%N==0),'2048_alias')
        for k in range(-30,31):
            if k:ck(2*abs(w+N*k)>=N*abs(k),'2048_centered')
# rank-one orthogonal projections, rational unit vectors (Pythagorean circle).
vec=[(F(1),F(0)),(F(0),F(1))]+[(F(1-t*t,1+t*t),F(2*t,1+t*t)) for t in range(-6,7)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def scal(x,a):return tuple(a*b for b in x)
def sq(x):return dot(x,x)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def P(x,v):return scal(v,dot(x,v))
for u,v,x in product(vec,repeat=3):
    q=abs(dot(u,v));Px=P(x,u);Qx=P(x,v)
    ck(sq(Px)+sq(Qx)<=1+q,'2048_two_projection')
    loss=1-sq(P(u,v));Tu=scal(tuple(a+b for a,b in zip(u,P(u,v))),F(1,2))
    ck(sq(sub(u,Tu))==loss/4,'2048_loss')
print(dict(sorted(counts.items())),sum(counts.values()))
