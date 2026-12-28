"""Finite exact and floating checks for BGS-TRACE-2072.

Rational half-angle points replay all moment and transverse Vandermonde
minors, the *direct* angle-to-log-amplitude derivative determinant, the
edge/softmax Jacobians and normalization factors. Small floating tests
stress inverse continuation, clock tangent, and the even obstruction.
These are not a proof of global properness or any native limiting law.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


def main():
    from fractions import Fraction as F
    from itertools import combinations
    from math import prod, factorial, comb, pi, sin, cos, tanh, sqrt
    from random import Random
    import cmath

    def det(mat):
        a=[list(r) for r in mat]; out=F(1); n=len(a)
        for k in range(n):
            pivot=next((i for i in range(k,n) if a[i][k]),None)
            if pivot is None: return F(0)
            if pivot!=k: a[k],a[pivot]=a[pivot],a[k]; out=-out
            d=a[k][k]; out*=d
            for i in range(k+1,n):
                h=a[i][k]/d
                for j in range(k+1,n): a[i][j]-=h*a[k][j]
        return out
    def cmul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    def cpow(x,k):
        y=(F(1),F(0))
        for _ in range(k): y=cmul(y,x)
        return y
    def exact(ts):
        n=len(ts); m=(n-1)//2; w=[((1-s*s)/(1+s*s),2*s/(1+s*s)) for s in ts]
        unit=lambda x: x[0]*x[0]+x[1]*x[1]
        assert ts[0]==0 and all(unit(x)==1 for x in w)
        v=[[cmul(x,(y[0],-y[1])) for y in w] for x in w]
        raw=[1/prod(2*abs(v[i][j][1]) for j in range(n) if i!=j) for i in range(n)]
        a=[x/sum(raw) for x in raw]; b=[sum(((-1)**k)*a[(i+1+k)%n] for k in range(n))/2 for i in range(n)]
        assert min(b)>0 and sum(b)==F(1,2)
        assert all(b[i-1]+b[i]==a[i] for i in range(n))
        moments=[]
        for k in range(1,n-1,2):
            zz=[cpow(x,k) for x in w]
            for h in (0,1):
                row=[(-1)**j*z[h] for j,z in enumerate(zz)]; moments.append(row)
                assert sum(x*y for x,y in zip(row,a))==0
        for ex in range(n): assert det([[x for j,x in enumerate(r) if j!=ex] for r in moments])!=0
        mat=[]
        for i in range(n):
            row=[F(0) if j==i else v[i][j][0]/(2*v[i][j][1]) for j in range(n)]
            row[i]=-sum(row); mat.append(row)
        direct=[[a[i]*(mat[i][j]-sum(a[l]*mat[l][j] for l in range(n))) for j in range(1,n)] for i in range(1,n)]
        logjac=[[mat[i][j]-mat[0][j] for j in range(1,n)] for i in range(1,n)]
        C=prod(F(2*r-1,2)**2 for r in range(1,m+1))
        assert abs(det(direct))==C*prod(a) and abs(det(logjac))==C
        c=F(1,2)
        dx=[[b[i]*(int(i==j)-b[j]/c) for j in range(1,n)] for i in range(1,n)]
        assert det(dx)==prod(b)/c
        assert prod(x*x for x in a)/prod(b)**2==prod((b[i-1]+b[i])**2/(b[i-1]*b[i]) for i in range(n))
        L=[[F(int(i==j)+int((i-1)%n==j)) for j in range(n)] for i in range(n)]
        assert abs(det(L))==2
        assert abs(det([[L[i][j]-L[i][0] for j in range(1,n)] for i in range(1,n)]))==1
        assert F(2)**(n-1)*C/factorial(n-1)==F(comb(2*m,m),4**m)

    grid=[F(k,6) for k in (1,2,4,5,7,9,13,22)]
    count=0
    for n in (3,5,7,9):
        for tail in combinations(grid,n-1): exact([F(0)]+list(tail)); count+=1
    exact([F(0),F(1,10**5),F(1,3),F(10001,30000),F(201,400)]); count+=1

    def solve(A,y):
        mat=[r[:]+[v] for r,v in zip(A,y)]; n=len(y)
        for k in range(n):
            ix=max(range(k,n), key=lambda i: abs(mat[i][k])); mat[k],mat[ix]=mat[ix],mat[k]
            assert abs(mat[k][k])>1.e-14
            d=mat[k][k]; mat[k]=[v/d for v in mat[k]]
            for j in range(n):
                if j!=k:
                    h=mat[j][k]; mat[j]=[p-h*q for p,q in zip(mat[j],mat[k])]
        return [r[-1] for r in mat]
    def equations(t,a):
        n=len(t); out=[]; jac=[]
        for k in range(1,n-1,2):
            rr=k/2; signs=[((-1.)**i)*a[i] for i in range(n)]
            out.extend((sum(v*cos(rr*x) for x,v in zip(t,signs)),sum(v*sin(rr*x) for x,v in zip(t,signs))))
            jac.extend(([-rr*v*sin(rr*x) for x,v in zip(t[1:],signs[1:])],[rr*v*cos(rr*x) for x,v in zip(t[1:],signs[1:])]))
        return out,jac
    def inverse(b):
        n=len(b); target=[b[i-1]+b[i] for i in range(n)]; t=[2*pi*i/n for i in range(n)]
        for j in range(1,13):
            a=[(1.-j/12)/n+(j/12)*x for x in target]
            for _ in range(15):
                vals,J=equations(t,a); size=max(map(abs,vals))
                if size<2.e-14: break
                step=solve(J,[-x for x in vals]); damping=1.
                while damping>2**-18:
                    cand=[0.]+[x+damping*y for x,y in zip(t[1:],step)]
                    if all(v>w for v,w in zip(cand[1:]+[2*pi],cand)) and max(map(abs,equations(cand,a)[0]))<size: break
                    damping/=2
                else: raise AssertionError('continuation line search failed')
                t=cand
            else: raise AssertionError('Newton residual did not converge')
        raw=[1/prod(2*abs(sin((x-y)/2)) for j,y in enumerate(t) if i!=j) for i,x in enumerate(t)]
        return max(abs(v/sum(raw)-a) for v,a in zip(raw,target))
    rng=Random(2072); worst=0.; hom=0
    for n in (3,5,7,9,11):
        for _ in range(6):
            b=[.4+rng.random() for j in range(n)]; b=[.5*x/sum(b) for x in b]
            worst=max(worst,inverse(b)); hom+=1
        for k in range(1,n):
            ck=sum(cos(pi*s/n)/sin(pi*s/n)*cmath.exp(-2j*pi*k*s/n) for s in range(1,n))
            assert abs(ck+1j*(n-2*k))<1.e-11
            mu=n*abs(1+cmath.exp(-2j*pi*k/n))/(2*pi*abs(n-2*k))
            assert 1/pi<=mu+1.e-14 and mu<=.5+1.e-14
    assert worst<2.e-12
    print(f'PASS: {count} exact odd rational configurations (all transverse minors, Jacobians, cyclic factors and volumes); {hom} ordered inverse continuations, max amplitude error {worst:.3g}; clock tangent replay passed.')


if __name__ == '__main__':
    main()
