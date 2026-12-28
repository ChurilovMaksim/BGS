"""Exact rational-circle tests for sharp fixed-shape half-prefix reconstruction.
The rank and local/global injectivity proofs are analytic; these tests exercise
odd critical ambiguity, nonregular even two-branch ambiguity incl N=2,
regular exception, cross-shape ranks and exact positivity of alternative weights.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import product, combinations

ONE=(F(1),F(0))


def circle(t):
    t=F(t);return ((1-t*t)/(1+t*t),2*t/(1+t*t))


def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])


def conj(x):return (x[0],-x[1])


def feature(z,k):
    row=[F(1)];power=ONE
    for _ in range(k):
        power=mul(power,z);row.extend(power)
    return row


def deriv_feature(z,k):
    row=[F(0)];power=ONE
    for j in range(1,k+1):
        power=mul(power,z);row.extend((-j*power[1],j*power[0]))
    return row


def matrix(nodes,k):return [list(col) for col in zip(*(feature(z,k) for z in nodes))]


def rref(a):
    a=[[F(x) for x in row] for row in a]
    m=len(a);n=len(a[0]);i=0;piv=[]
    for j in range(n):
        pos=next((k for k in range(i,m) if a[k][j]),None)
        if pos is None:continue
        a[i],a[pos]=a[pos],a[i]
        h=a[i][j];a[i]=[x/h for x in a[i]]
        for k in range(m):
            if k!=i and a[k][j]:
                h=a[k][j];a[k]=[x-h*y for x,y in zip(a[k],a[i])]
        piv.append(j);i+=1
        if i==m:break
    return a,piv


def rank(a):return len(rref(a)[1])


def solve(a,b):
    aug,piv=rref([row+[x] for row,x in zip(a,b)])
    n=len(a[0])
    if n in piv or len(piv)!=n:return None
    return [aug[j][-1] for j in range(n)]


def normal(nodes,k):
    a=[feature(x,k) for x in nodes]
    rr,piv=rref(a);n=len(a[0])
    assert len(piv)==n-1
    free=next(j for j in range(n) if j not in piv)
    result=[F(0)]*n;result[free]=F(1)
    for i,j in enumerate(piv):result[j]=-rr[i][free]
    assert all(dot(f,result)==0 for f in a)
    return result


def dot(x,y):return sum(a*b for a,b in zip(x,y))


def mv(a,p):return [dot(row,p) for row in a]


def rotated(nodes,u):return [mul(x,u) for x in nodes]


def sample_nodes(n,shift=0):
    # Nonregular rational circle points, all in one chart. Unique points.
    return [circle(F(j+shift,3)) for j in range(n)]


def rank_tests():
    checks=0
    universe=[circle(F(j,5)) for j in range(-4,8)]
    for k in range(0,5):
        d=2*k+1
        for n in range(1,11):
            assert rank(matrix(universe[:n],k))==min(n,d)
            checks+=1
    for n in range(2,9):
        k=n//2+1;D=2*k+1
        z=universe[:n]
        for m in range(1,n+1):
            w=universe[-m:]
            for angle in [ONE,circle(F(1,7)),mul(z[0],conj(w[-1]))]:
                ws=rotated(w,angle);r=len(set(z)&set(ws))
                a,b=matrix(z,k),matrix(ws,k)
                joint=[row+[-x for x in row2] for row,row2 in zip(a,b)]
                assert n+m-rank(joint)==max(r,n+m-D)
                if r==0:assert n+m-rank(joint)<=n-2
                elif r<n:assert n+m-rank(joint)<=n-1
                checks+=1
    print(f"PASS {checks} exact rational Fourier/Vandermonde ranks, cross-shape partial and disjoint dimensions")


def odd_ambiguity():
    ncases=0
    for n in (3,5,7,9):
        k=n//2;z=sample_nodes(n)
        mat=matrix(z,k)
        for raw in [[1]*n,list(range(1,n+1)),list(range(n,0,-1))]:
            p=[F(v,sum(raw)) for v in raw];mom=mv(mat,p)
            for exp in range(1,8):
                ws=rotated(z,circle(F(1,10**exp)))
                q=solve(matrix(ws,k),mom)
                if q is not None and min(q)>0 and not set(z)&set(ws):break
            else:raise AssertionError("positive odd alternate not found")
            assert sum(q)==1 and mv(matrix(ws,k),q)==mom
            ncases+=1
    print(f"PASS {ncases} odd critical K=(N−1)/2 exact positive alternative measures; distinct supports")


def even_ambiguity():
    count=0
    for n in (2,4,6,8,10):
        k=n//2;z=sample_nodes(n);f=normal(z,k)
        deriv=[dot(f,deriv_feature(x,k)) for x in z]
        assert min(deriv)<0<max(deriv) and all(deriv)
        for sign in (-1,1):
            for exp in range(1,9):
                u=circle(F(sign,10**exp));ws=rotated(z,u)
                if set(ws)&set(z):continue
                l=[dot(f,feature(mul(x,conj(u)),k)) for x in z]
                i=next((j for j,v in enumerate(l) if v>0),None)
                j=next((j for j,v in enumerate(l) if v<0),None)
                if i is None or j is None:continue
                for small in (100,1000,10000):
                    p=[F(1,n*small)]*n
                    others=[x for x in range(n) if x not in (i,j)]
                    mass=1-sum(p[x] for x in others)
                    goal=-sum(p[x]*l[x] for x in others)
                    p[i]=(goal-mass*l[j])/(l[i]-l[j]);p[j]=mass-p[i]
                    if min(p)<=0:continue
                    mom=mv(matrix(z,k),p)
                    q=solve(matrix(ws,k),mom)
                    if q is not None and min(q)>0 and dot(p,deriv)!=0 and dot(q,deriv)!=0:break
                else:continue
                break
            else:raise AssertionError("positive regular even branches not found")
            assert sum(p)==sum(q)==1
            assert mv(matrix(z,k),p)==mv(matrix(ws,k),q)
            assert dot(l,p)==0 and dot(p,deriv)!=0 and dot(q,deriv)!=0
            # At the competing branch derivative of F is exactly −q·f'.
            assert sum(p[i]*dot(f,deriv_feature(mul(z[i],conj(u)),k)) for i in range(n))==dot(q,deriv)
            count+=1
    print(f"PASS {count} nonregular even critical K=N/2 exact positive competing regular branches, incl N=2")


def regular_exception():
    checks=0
    for z in [[ONE,(-F(1),F(0))],[ONE,(F(0),F(1)),(-F(1),F(0)),(F(0),-F(1))]]:
        n=len(z);k=n//2
        p=[F(i+1,n*(n+1)//2) for i in range(n)]
        assert sum((-1)**i*p[i] for i in range(n))!=0
        mom=mv(matrix(z,k),p)
        for u in z+[circle(F(j,7)) for j in range(1,8)]:
            ws=rotated(z,u);q=solve(matrix(ws,k),mom)
            if set(ws)==set(z):assert q is not None and min(q)>0
            else:assert q is None
            checks+=1
    print(f"PASS {checks} exact antipodal/square critical-prefix regular exceptions and rotation symmetry")


if __name__=="__main__":
    rank_tests();odd_ambiguity();even_ambiguity();regular_exception()
    print("Finite exact rational tests; smooth-chart dimension, IFT sharpness and asymptotic BGS are not proved by these cases.")
