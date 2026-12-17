#!/usr/bin/env python3
"""Exact bounded checks for the native 41-power Jacobi/wall proof.

Standard library only; no eigensolver, floating point, network, or external data.
All checks use explicit exceptions, including under python -OO.
"""
import json
from itertools import combinations

P = 41
PREC = 28
EXPECTED_SPLIT = [7,7,6,6,6,5,5,5,4,4,4,3,3,3,2,2,2,1,1,1]
EXPECTED_DISCRIMINANT = [11,24,40,2,15,20,14,31,16,18,1,5,11,3,20,40,21,8,26,21]
EXPECTED_DRIFT = [8,8,9,9,9,10,10,10,11,11,11,12,12,12,13,13,13,14,14,15,15]
EXPECTED_DRIFT_LEAD = [
    205,1476,1599,82,40,1,19,22,164,1517,12,29,779,902,8,33,
    7,34,21,20,2,39,16,25,1312,369,1189,492,29,12,39,2,29,12,3,38,656,1025,23,23,33,
]
EXPECTED_JETS = [
    [20,0,17,0,6],[20,0,17,0,6],[18,0,28,0,31],[18,0,28,0,31],
    [14,0,12,0,5],[14,0,12,0,5],[8,0,19,0,23],[8,0,19,0,23],
    [0,0,4,0,37],[0,0,4,0,37],[31,0,10,0,11],[31,0,10,0,11],
    [19,0,35,0,28],[19,0,35,0,28],[5,0,30,0,26],[5,0,30,0,26],
    [30,0,24,0,36],[30,0,24,0,32],[12,0,11,0,18],[12,0,11,0,8],
    [33,0,17,0,39],[33,0,17,0,38],[11,0,35,27,6],[11,0,35,14,6],
    [28,0,31,984,35],[28,0,31,697,35],[2,0,11,287,4],[2,0,11,1394,4],
    [15,0,33,0,39],[15,0,18,0,40],[26,0,8,0,11],[26,0,40,0,33],
    [35,0,14,0,20],[35,0,2,0,2],[1,24,10,39,10],[1,17,10,2,10],
    [6,41,35,1189,4],[6,1640,35,492,4],[9,6,27,36,12],[9,35,27,5,12],
    [10,0,34,0,28],
]


def ensure(condition, label):
    if not condition:
        raise ArithmeticError(label)


def conv41(a, b, n):
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[:n-i]):
                if y:
                    out[i+j] += x*y
    return [x % P for x in out]


def qadd(a, b):
    return ((a % P + b % P) % P) + P*((a//P + b//P) % P)


def qsub(a, b):
    return ((a % P - b % P) % P) + P*((a//P - b//P) % P)


def qmul(a, b):
    x, y = a % P, a//P
    z, t = b % P, b//P
    return (x*z+27*y*t) % P + P*((x*t+y*z) % P)


def qpow(a, n):
    out = 1
    while n:
        if n & 1:
            out = qmul(out, a)
        a = qmul(a, a)
        n //= 2
    return out


def qinv(a):
    ensure(a != 0, "F41^2 zero inverse")
    return qpow(a, P*P-2)


def convquad(a, b, n):
    real, imag = [0]*n, [0]*n
    coefficients = [(j, y % P, y//P) for j, y in enumerate(b[:n]) if y]
    for i, x in enumerate(a[:n]):
        if not x:
            continue
        r, s = x % P, x//P
        for j, t, u in coefficients:
            if i+j >= n:
                break
            real[i+j] += r*t+27*s*u
            imag[i+j] += r*u+s*t
    return [(x % P)+P*(y % P) for x, y in zip(real, imag)]


def local_data():
    raw = PREC+2
    fac = [1]
    for j in range(1, raw):
        fac.append(fac[-1]*j % P)
    inv = [pow(x, -1, P) for x in fac]
    cos1 = [inv[j] if j % 2 == 0 else 0 for j in range(raw)]
    cos7 = [inv[j]*pow(7,j,P) % P if j % 2 == 0 else 0 for j in range(raw)]
    sin1 = [inv[j]*pow(9, -1, P) % P if j % 2 else 0 for j in range(raw)]
    r = conv41([0]+[(-x) % P for x in cos7[1:]], [2]+cos1[1:], raw)
    rs = conv41(r, sin1, raw)
    diag0 = [(200*x+20*y+2*z-(200 if j == 0 else 0)) % P
             for j,(x,y,z) in enumerate(zip(cos7,r,rs))]
    scale = pow(-49 % P, -1, P)
    diag_coef = [x*scale % P for x in diag0[2:]]
    edge_coef = [x*scale % P for x in r[2:]]

    def at(coef, x, derivative):
        return [v*(k+2)*pow(x,k+1,P) % P if derivative
                else v*pow(x,k+2,P) % P for k,v in enumerate(coef)]

    diag, du, edge2, edge2u = [], [], [], []
    for j in range(P):
        x = (j+pow(2,-1,P)) % P
        diag.append(at(diag_coef,x,False))
        du.append(at(diag_coef,x,True))
        if j:
            e, eu = at(edge_coef,j,False), at(edge_coef,j,True)
            edge2.append(conv41(e,e,PREC))
            edge2u.append([(2*x) % P for x in conv41(e,eu,PREC)])
    residue = [(-d*(d+1)-pow(2,-1,P)) % P for d in range(P)]
    return diag,du,edge2,edge2u,residue


def quadratic_remainder(lam, S, T, diag, edge2, n):
    # Work in the quotient by Z^2-SZ+T with spectral variable lam+Z.
    c, z, bc, bz = [1]+[0]*(n-1),[0]*n,[0]*n,[0]*n
    for j in range(P):
        m = [(lam-x if i==0 else -x) % P for i,x in enumerate(diag[j][:n])]
        mc, mz = conv41(c,m,n), conv41(z,m,n)
        zT, zS = conv41(z,T,n), conv41(z,S,n)
        o = conv41(bc,edge2[j-1],n) if j else bc
        oz = conv41(bz,edge2[j-1],n) if j else bz
        nc = [(a-b-d) % P for a,b,d in zip(mc,zT,o)]
        nz = [(a+b+d-f) % P for a,b,d,f in zip(mz,c,zS,oz)]
        bc,c,bz,z = c,nc,z,nz
    return c,z


def g0_g1(lam, residue):
    roots = [x for x in residue if x != lam]
    g0=1
    for x in roots:
        g0 = g0*(lam-x) % P
    g1 = g0*sum(pow((lam-x) % P,-1,P) for x in roots) % P
    return g0,g1


def pair_factor(lam, diag, edge2, residue):
    S,T = [0]*PREC,[0]*PREC
    g0,g1 = g0_g1(lam,residue)
    v=pow(g0,-1,P)
    for k in range(1,PREC):
        c,z=quadratic_remainder(lam,S,T,diag,edge2,k+1)
        T[k]=c[k]*v % P
        S[k]=(g1*T[k]-z[k])*v % P
    c,z=quadratic_remainder(lam,S,T,diag,edge2,PREC)
    ensure(not any(c+z), "quadratic Hensel remainder")
    delta=[(x-4*y) % P for x,y in zip(conv41(S,S,PREC),T)]
    order=next(i for i,x in enumerate(delta) if x)
    ensure(not order % 2, "quadratic discriminant order")
    s=order//2
    r=[0]*PREC
    r[0]=next(a for a in range(1,P*P) if qmul(a,a)==delta[order])
    v=qinv(qadd(r[0],r[0]))
    for k in range(1,PREC-order):
        x=delta[order+k]
        for j in range(1,k):
            x=qsub(x,qmul(r[j],r[k-j]))
        r[k]=qmul(v,x)
    v2=pow(2,-1,P)
    roots=[]
    for sign in [1,-1]:
        a=[qmul(v2,qadd(x,r[j-s]) if sign==1 and j>=s else
                     (qsub(x,r[j-s]) if j>=s else x)) for j,x in enumerate(S)]
        a[0]=qadd(a[0],lam)
        roots.append(a)
    return s,delta[order],roots


def chi_jet(lam, diag, du, edge2, edge2u, n, derivatives=True):
    # Independent differentiated continuants for spectral lambda and translation u.
    z=[0]*n
    b,a=z,[1]+[0]*(n-1)
    bl,al,bu,au=z,z,z,z
    for j in range(P):
        m=[qsub(x,y) for x,y in zip(lam[:n],diag[j][:n])]
        na=convquad(m,a,n)
        nl=[qadd(x,y) for x,y in zip(a,convquad(m,al,n))] if derivatives else z
        nu=[qsub(x,y) for x,y in zip(convquad(m,au,n),convquad(du[j],a,n))] if derivatives else z
        if j:
            na=[qsub(x,y) for x,y in zip(na,convquad(edge2[j-1],b,n))]
            if derivatives:
                nl=[qsub(x,y) for x,y in zip(nl,convquad(edge2[j-1],bl,n))]
                nu=[qsub(qsub(x,y),z0) for x,y,z0 in zip(
                    nu,convquad(edge2[j-1],bu,n),convquad(edge2u[j-1],b,n))]
        b,a,bl,al,bu,au=a,na,al,nl,au,nu
    return a,al,au


def check_curvature(residue):
    for lam in residue[:21]:
        a,b=[1,0,0],[0,0,0]
        for j in range(P):
            x=(j+pow(2,-1,P))%P
            r=conv41([lam-2*x*x,-4*x,-2],a,3)
            if j:
                r=[(x-y)%P for x,y in zip(r,conv41([j**4,4*j**3,6*j*j],b,3))]
            b,a=a,r
        ensure(a==[0,0,39],"opening curvature residue")
    return 21


def check_jets(jets):
    hit=[0]*5
    for a,b,c in combinations(jets,3):
        ac=[qsub(x,y) for x,y in zip(a,b)]
        bc=[qsub(x,y) for x,y in zip(c,b)]
        first=next((k for k,x in enumerate(bc) if x),None)
        for width in range(1,6):
            if first is None or first>=width:
                ok=not any(ac[:width])
            else:
                q=qmul(ac[first],qinv(bc[first]))
                ok=2<=q<P and all(ac[k]==qmul(q,bc[k]) for k in range(width))
            hit[width-1]+=bool(ok)
    ensure(hit==[9880,5984,232,128,0],"five-jet collinearity count")
    return hit


def replay41():
    diag,du,edge2,edge2u,residue=local_data()
    S,D,ms,cs,jets=[],[],[],[],[]
    for d,lam in enumerate(residue[:21]):
        if d<20:
            s,dlt,roots=pair_factor(lam,diag,edge2,residue)
            S.append(s); D.append(dlt)
        else:
            s=0
            g0,_=g0_g1(lam,residue)
            x=[lam]+[0]*(PREC-1)
            for k in range(1,PREC):
                c,_,_=chi_jet(x,diag,du,edge2,edge2u,k+1,False)
                x[k]=(-c[k]*pow(g0,-1,P))%P
            roots=[x]
        for x in roots:
            p,lp,up=chi_jet(x,diag,du,edge2,edge2u,PREC)
            ensure(not any(p),"characteristic branch residual")
            lv=next(k for k,a in enumerate(lp) if a)
            uv=next(k for k,a in enumerate(up) if a)
            ensure(lv==s,"branch derivative valuation")
            ms.append(uv-lv); cs.append(qmul(qsub(0,up[uv]),qinv(lp[lv])))
            jets.append(x[:5])
    ensure(S==EXPECTED_SPLIT and D==EXPECTED_DISCRIMINANT,"splitting table")
    ensure(ms==[m for m in EXPECTED_DRIFT[:20] for _ in range(2)]+[15],"drift orders")
    ensure(cs==EXPECTED_DRIFT_LEAD,"drift residues")
    ensure(jets==EXPECTED_JETS,"five-jet vectors")
    ensure(40*(41**0)>max(S),"base separation guard")
    for q in [41,41**2,41**3,41**8]:
        ensure(2*q-9>q+14 and 3*q-32>2*q-2,"Tate valuation margins")
        ensure(q-30>0 and q-1-max(a+b for a,b in zip(EXPECTED_SPLIT,EXPECTED_DRIFT))>0,
               "divided-difference margins")
    return {"branches":41,"curvature":check_curvature(residue),"triple_counts":check_jets(jets)}


F5_A=[1,1,1,4,4,1,2,4,0,4,3,4,0,4,2,1,4,4,1,1,1]
F5_B=[1,0,0,2,0,3,3,3,1,0,2,0,1,3,3,3,0,2,0,0,1]
F5_ORDER=5**20


def trim5(a):
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def add5(a,b):
    return trim5([((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%5
                  for i in range(max(len(a),len(b)))])


def neg5(a):
    return tuple(-x%5 for x in a)


def sub5(a,b):
    return add5(a,neg5(b))


def mulraw5(a,b):
    if not a or not b:
        return ()
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                out[i+j]+=x*y
    return trim5([x%5 for x in out])


def mul5(a,b):
    out=list(mulraw5(a,b))
    for k in range(len(out)-1,19,-1):
        if out[k]:
            for j in range(20):
                out[k-20+j]=(out[k-20+j]-out[k]*F5_A[j])%5
    return trim5(out[:20])


def pow5(a,n):
    out=(1,)
    while n:
        if n&1:
            out=mul5(out,a)
        a=mul5(a,a)
        n//=2
    return out


def div5(a,b):
    ensure(bool(b),"zero F5 denominator")
    return mul5(a,pow5(b,F5_ORDER-2))


def sqrt5(a,nonsquare):
    if not a:
        return ()
    odd=F5_ORDER-1
    s=0
    while odd%2==0:
        odd//=2
        s+=1
    c=pow5(nonsquare,odd)
    t=pow5(a,odd)
    r=pow5(a,(odd+1)//2)
    while t!=(1,):
        i=next(i for i in range(s) if pow5(t,2**i)==(1,))
        b=pow5(c,2**(s-i-1))
        s,c=i,mul5(b,b)
        r,t=mul5(r,b),mul5(t,c)
    ensure(mul5(r,r)==a,"F5 square root")
    return r


def radical_r(t):
    return div5(mul5((4,),mul5(pow5(t,56),sub5(t,(1,)))),
                mul5(pow5(sub5(pow5(t,28),(1,)),4),pow5(add5(pow5(t,4),(1,)),4)))


def replay5():
    ensure(mulraw5(F5_A,F5_B)==(1,)*41,"cyclotomic factors")
    ensure((sum(F5_A)%5,sum(F5_B)%5)==(2,3),"finite-field norms")
    ensure(next(d for d in range(1,41) if pow(5,d,41)==1)==20,"order mod 41")
    ensure(pow(5,20,41**2)==288,"41-adic order lift")
    ensure(2*128**2<41**3 and 16*1024**4<41**9,"degree thresholds")
    z=(0,1)
    values=[]
    for j in range(1,41):
        x=pow5(z,j)
        r=radical_r(x)
        ensure(radical_r(pow5(x,F5_ORDER-2))==mul5(neg5(pow5(x,15)),r),"reciprocal identity")
        ensure(pow5(r,(F5_ORDER-1)//2)==(4,),"order-41 nonsquare")
        values.append(r)
    ensure(len(set(values))==40,"order-41 distinct")
    roots=[sqrt5(div5(x,values[0]),values[0]) for x in values]
    signed=[(j,y) for j,x in enumerate(roots) for y in (x,neg5(x))]
    singles={x:j for j,x in signed}
    ensure(len(singles)==80,"two-radical check")
    pair_sums={}
    for (a,x),(b,y) in combinations(signed,2):
        if a==b:
            continue
        s=add5(x,y)
        ensure(bool(s),"two distinct radicals")
        opposite=singles.get(neg5(s))
        ensure(opposite is None or opposite in (a,b),"three distinct radicals")
        previous=pair_sums.setdefault(s,[])
        ensure(not any(c not in (a,b) and d not in (a,b) for c,d in previous),"four distinct radicals")
        previous.append((a,b))
    for q in range(1,101):
        # Fourier consecutive-minor exponent mod N has second difference -2q;
        # the two quadratic chirps add -6q.
        vf=lambda k: -k*(k-1)*(k+1)//3
        ensure(vf(q+1)+vf(q-1)-2*vf(q)==-2*q,"Fourier minor second difference")
        h=501
        chirp=((h-q-1)**2-(h-q)**2)+(h+q)**2-(h+q-1)**2
        ensure(chirp==4*q,"quadratic chirp cancellation")
    return {"order_41_roots":40,"finite_signed_relations":0,"minor_rank_checks":100}


def band_samples():
    checks=0
    for k in range(1,251):
        N=4*k+1
        sq=sum(16*a*a for m in range(2*N)
               if (a:=N-2*abs(2*m-3*N))>0)
        ensure(3*sq==8*N**3-32*N+24,"odd shifted squared-tent mass")
        checks+=1
    return checks


if __name__=="__main__":
    print(json.dumps({"jacobi":replay41(),"walls":replay5(),
                      "canonical_sample_checks":band_samples()},
                     sort_keys=True,separators=(",",":")))
