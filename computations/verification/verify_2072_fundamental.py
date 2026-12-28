"""Independent numerical high-precision inverse derivative coordinate checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from random import Random
    import mpmath as mp
    mp.mp.dps=180

    def angles(g):
        n=len(g); s=sum(g); t=[mp.mpf(0)]
        for i in range(n-1): t.append(t[-1]+2*mp.pi*g[i]/s)
        return t

    def source(t):
        n=len(t)
        a=[1/mp.fprod(2*abs(mp.sin((x-y)/2)) for k,y in enumerate(t) if k!=j) for j,x in enumerate(t)]
        tot=sum(a); return [x/tot for x in a]

    def edge(a):
        n=len(a)
        return [sum((1 if j%2==0 else -1)*a[(i+1+j)%n] for j in range(n))/2 for i in range(n)]

    def amp(b): return [b[i-1]+b[i] for i in range(len(b))]

    def j_direct(t,a):
        n=len(t)
        L=mp.matrix(n,n-1)
        for j in range(n):
            for k in range(1,n):
                if k!=j: L[j,k-1]=mp.cot((t[j]-t[k])/2)/2
                else: L[j,k-1]=-sum(mp.cot((t[j]-t[l])/2)/2 for l in range(n) if l!=j)
        return mp.matrix([[a[j]*(L[j,k]-sum(a[i]*L[i,k] for i in range(n))) for k in range(n-1)] for j in range(1,n)])

    def moments(t,a):
        n=len(t); out=[]
        for r in range(1,(n+1)//2):
            h=mp.mpf(r)-mp.mpf('.5')
            out.extend([sum((-1)**j*a[j]*mp.cos(h*t[j]) for j in range(n)),sum((-1)**j*a[j]*mp.sin(h*t[j]) for j in range(n))])
        return out

    def jac_moment(t,a):
        n=len(t); rows=[]
        for r in range(1,(n+1)//2):
            h=mp.mpf(r)-mp.mpf('.5')
            rows.extend([[-h*(-1)**j*a[j]*mp.sin(h*t[j]) for j in range(1,n)],[h*(-1)**j*a[j]*mp.cos(h*t[j]) for j in range(1,n)]])
        return mp.matrix(rows)

    def check(t, near=False):
        n=len(t); a=source(t); b=edge(a)
        tol=mp.mpf('1e-80') if not near else mp.mpf('1e-32')
        assert min(a)>0 and min(b)>0
        assert max(abs(x-y) for x,y in zip(a,amp(b)))<tol
        assert max(map(abs,moments(t,a)))<tol
        J=j_direct(t,a)
        want=mp.fprod(a)*mp.fprod((mp.mpf(r)-mp.mpf('.5'))**2 for r in range(1,(n+1)//2))
        got=abs(mp.det(J))
        assert abs(got/want-1)<tol, (n, got/want)
        # Check same normalized derivative and edge weights after rotating/relabeling all cuts.
        for j in range(n):
            tt=[(t[(j+k)%n]-t[j])%(2*mp.pi) for k in range(n)]
            aa=a[j:]+a[:j]
            assert max(map(abs,moments(tt,aa)))<tol
            bnew=edge(aa)
            assert max(abs(x-y) for x,y in zip(bnew,b[j:]+b[:j]))<tol
        return want

    rng=Random(2072)
    checks=0
    for n in (3,5,7,9,13):
        for _ in range(12):
            g=[mp.mpf(rng.randrange(1,1000)) for i in range(n)]
            check(angles(g)); checks+=1
        check(angles([mp.mpf(1)]*n)); checks+=1
    print('PASS independent direct analytic Jacobian determinant, moments, all cyclic cuts',checks)

    # Near collision: odd clusters separated from one another, seam collapse, all but one gap tiny.
    # 180 digits ensure positive edge and Jacobian signs remain discernible at these scales.
    closechecks=0
    for n in (3,5,7,9):
        for k in (3,7):
            eps=mp.mpf(10)**(-k)
            arrays=[[eps]*(n-1)+[mp.mpf(1)], [mp.mpf(1) if j%3==0 else eps for j in range(n)], [eps if j in (0,n-1) else mp.mpf(1+j) for j in range(n)]]
            for g in arrays:
                check(angles(g),near=True); closechecks+=1
    print('PASS near-boundary determinant and cyclic cuts',closechecks)

    # Explicit analytic N=3 inverse from angle law of cosines. These are arbitrary target edges.
    for _ in range(40):
        raw=[mp.mpf(rng.randrange(1,10000)) for j in range(3)]
        b=[x/(2*sum(raw)) for x in raw]; a=amp(b)
        tri=[]
        for j in range(3):
            x,y=a[(j+1)%3],a[(j+2)%3]
            tri.append(mp.acos((x*x+y*y-a[j]*a[j])/(2*x*y)))
        t=[mp.mpf(0),2*tri[2],2*(tri[2]+tri[0])]
        assert max(abs(x-y) for x,y in zip(source(t),a))<mp.mpf('1e-100')
    print('PASS explicit arbitrary target N=3 inverse 40')

    # Inverse moment equations by homogeneous continuation along straight paths in the positive edge simplex.
    # Each accepted numeric solution is checked against the direct derivative formula, not just its residual.
    mp.mp.dps=70
    count=0
    for n in (5,7,9):
        for _ in range(4):
            raw=[mp.mpf(rng.randrange(1,100)) for j in range(n)]
            b1=[x/(2*sum(raw)) for x in raw]
            b0=[mp.mpf(1)/(2*n)]*n
            t=angles([mp.mpf(1)]*n)
            for k in range(1,21):
                s=mp.mpf(k)/20
                b=[(1-s)*x+s*y for x,y in zip(b0,b1)]; a=amp(b)
                def f(*u): return moments([mp.mpf(0),*u],a)
                def J(*u): return jac_moment([mp.mpf(0),*u],a)
                u=mp.findroot(f,tuple(t[1:]),J=J,tol=mp.mpf('1e-55'),maxsteps=50)
                t=[mp.mpf(0),*u]
                assert all(t[j]<t[j+1] for j in range(n-1)) and t[-1]<2*mp.pi
                assert max(abs(x-y) for x,y in zip(source(t),a))<mp.mpf('1e-45')
                count+=1
    print('PASS nonlinear inverse continuation arbitrary positive edge targets',count)


if __name__ == "__main__":
    main()
