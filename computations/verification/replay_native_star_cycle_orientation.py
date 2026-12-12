#!/usr/bin/env python3
"""Directed standard-library checks for star-cycle orientation.
No asymptotic uniformity is inferred from the finite fixtures.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product, permutations
from math import factorial, comb, isqrt

def mul(a, b):
    x, y = a
    r, s = b
    return x*r-y*s, x*s+y*r


def laurent(a, b):
    c = {}
    for (i, j), u in a.items():
        for (p, q), v in b.items():
            z = i+p, j+q
            r, s = c.get(z, (0, 0))
            x, y = mul(u, v)
            c[z] = r+x, s+y
    return c


def symbol():
    # Raw Fourier weights, scaled by 4000.
    a = {(0, 0):(2,0), (0, 7):(-1,0), (0,-7):(-1,0)}
    b = {(0, 0):(2,0), (0, 1):(1,0), (0,-1):(1,0)}
    c = {(0, 0):(100,0), (0, 1):(0,-5), (0,-1):(0,5),
         (1, 0):(-3,-4), (-1,0):(-3,4)}
    d = laurent(laurent(a, b), c)
    assert d.pop((0, 0)) == (400, 0)
    for j in [-7, 7]:
        x, y = d[0, j]
        d[0, j] = x+2000, y
    d = {v:w for v,w in d.items() if w != (0, 0)}
    assert len(d) == 32 and sum(abs(x)+abs(y) for x,y in d.values()) == 4744
    assert all(d[-i,-j] == (x,-y) for (i,j),(x,y) in d.items())
    return d


def step(v, n):
    x, y = v
    sign = -1 if n < 0 else 1
    for _ in range(abs(n)):
        x, y = 3*x+sign*4*y, sign*2*x+3*y
    return x, y


def det(a, b):
    return a[0]*b[1]-b[0]*a[1]



V = Q(1650797,4000000)
B2 = -Q(39956993,10**6)
B3 = Q(4583591,10**7)


def check_atoms():
    raw = symbol()
    g = {(i,j):mul(((-1)**((i*j)%2), 0), a) for (i,j),a in raw.items()}
    def norm(u):
        return u[0]**2-2*u[1]**2
    T = {i:{step(v,i):z for v,z in g.items()} for i in range(-6,7)}
    D2 = D3 = n2 = n3 = j2 = j3 = 0
    for u,p in g.items():
        for i in T:
            nu = -u[0],-u[1]
            if nu in T[i]:
                n2 += 1
                x,y = mul(p,T[i][nu])
                D2 += 2*norm(u)*x
                j2 += 2*norm(u)*y
            for j in T:
                a,b,c = sorted([0,i,j])
                if max(b-a,c-b) > 3:
                    continue
                for v,r in T[i].items():
                    w = -u[0]-v[0],-u[1]-v[1]
                    if w in T[j]:
                        n3 += 1
                        x,y = mul(mul(p,r),T[j][w])
                        s = norm(u)+norm(v)+norm(w)
                        D3 += x*s
                        j3 += y*s
    assert (n2,n3)==(36,630) and j2==j3==0
    assert Q(D2,2*4000**2)==B2 and Q(D3,6*4000**3)==B3
    print("integer anchored pairs/triples and B2,B3:", n2,n3,B2,B3)


def check_directed_cycles():
    seen = 0
    for R in (5,7,9,11):
        # Enumerate anchored ordered cycles with all starts distinct.
        for k in range(3,min(7,R)+1):
            admissible = 0
            for t in permutations(range(1,R),k-1):
                seen += 1
                gaps = [(v-u)%R for u,v in zip((0,)+t,t+(0,))]
                assert sum(gaps)%R==0
                w = sum(gaps)//R
                charge = sum(abs(2*d-R) for d in gaps)
                assert charge>=abs(2*w-k)*R
                if 2*w!=k and charge==R:
                    assert k%2 and abs(2*w-k)==1
                    if 2*w<k:
                        assert all(2*d<R for d in gaps)
                        admissible += 1
                    else:
                        assert all(2*d>R for d in gaps)
            expected = comb((R+k-2)//2,k-1) if k%2 else 0
            assert admissible==expected
    print("directed anchored cycle orders checked:",seen)


def cyclic(a,b):
    q = len(a)
    return [sum(a[j]*b[(i-j)%q] for j in range(q)) for i in range(q)]


def check_turn_marks():
    # First rows of q^2 P H_c P in exact integers.
    n = 0
    for q in range(1,32):
        def center(c):
            h = [[int((j-c)%q<i) for j in range(q)] for i in range(q)]
            rows = list(map(sum,h))
            cols = list(map(sum,zip(*h)))
            total = sum(rows)
            a = [[q*q*h[i][j]-q*(rows[i]+cols[j])+total for j in range(q)]
                 for i in range(q)]
            assert all(a[i][j]==a[0][(j-i)%q] for i in range(q) for j in range(q))
            return a[0]
        a,b = center(0),center(1)
        # Green kernel on q-cycle scaled by 12q: eigenvalues
        # 12q/(4 sin^2(pi*j/q)) on nonconstant Fourier modes.
        g = [q*q-1-6*j*(q-j) for j in range(q)]
        assert not sum(g)
        assert all(2*g[j]-g[j-1]-g[(j+1)%q]==12*(q*int(j==0)-1) for j in range(q))
        krow, power = a,[1]+[0]*(q-1)
        for p in range(1,9):
            n += 1
            k = 2*p+1
            krow = cyclic(cyclic(krow,a),b)
            power = cyclic(power,g)
            z = Q(q*krow[0],q**(3*k))
            y = Q((-1)**(p+1)*q*power[0],2*q**k*(12*q)**p)
            assert z==y
            if p==1:
                assert z==Q(q*q-1,24*q**3)
            if p==2:
                assert z==-Q((q*q-1)*(q*q+11),1440*q**5)
    print("projected mark traces versus cyclic Green powers:",n)


def samples(n,D):
    # Directed binary powering: (1-u/B)^B <= exp(-u) <= (1+u/B)^(-B).
    B=1<<80
    W=B*B
    row=[]
    for j in range(n):
        h=n*n-j*j
        u=n*n
        if u>=80*h:
            row.append(0)
            continue
        lo=W*(B*h-u)//(B*h)
        hi=(W*B*h+B*h+u-1)//(B*h+u)
        for _ in range(80):
            lo=(lo*lo)//W
            hi=(hi*hi+W-1)//W
        x=lo*D//W
        assert 0<=x<=D and x*W<=D*lo<=D*hi<=(x+2)*W
        row.append(x)
    return row[:0:-1]+row


def moments(n=4096):
    D=1<<60
    f=samples(n,D)
    assert len(f)==2*n-1
    # Positive coefficient Kronecker square with no base carry.
    k=((2*n*D*D).bit_length()+7)//8
    assert (1<<(8*k))>2*n*D*D
    F=int.from_bytes(b''.join(x.to_bytes(k,'little') for x in f),'little')
    raw=(F*F).to_bytes(k*(4*n-3),'little')
    c=[int.from_bytes(raw[i:i+k],'little') for i in range(0,len(raw),k)]
    assert c==c[::-1] and sum(c)==sum(f)**2
    for z in [0,1,n-1,n,2*n-2,2*n-1,3*n-2,4*n-4]:
        assert c[z]==sum(f[j]*f[z-j] for j in range(len(f)) if 0<=z-j<len(f))
    B8=40320*32**8
    e=Q(4*B8,(6*n)**8)
    eI=2*e+Q(4,D)
    eF=18*e+Q(8,D)
    eS=2*45*4*4*e+32*eF
    I=Q(sum(f),n*D)
    assert Q(1,4)<I-eI<I+eI<Q(1,2)
    ans=[]
    for j in range(25):
        # Integral of w(r)*r^2*(r/2)^(2j), 0<=r<=2.
        q=2*j+2
        S=Q(sum((i-2*n+2)**q*x*x for i,x in enumerate(c)),2*n**(3+q)*D**4*2**(q-2))
        l=max(Q(0),(S-eS)/(4*(I+eI)**4))
        h=(S+eS)/(4*(I-eI)**4)
        assert l<h and h-l<Q(1,10**12)
        ans.append((l,h))
    return ans


def constants():
    def atan(d):
        x=sum(Q((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(40))
        return x,x+Q(1,81*d**81)
    a,b=atan(5)
    c,d=atan(239)
    L,H=16*a-4*d,16*b-4*c
    D=10**36
    s=isqrt(2*D*D)
    assert s*s<2*D*D<(s+1)**2
    pref=L*B3*D/(s+1),H*B3*D/s
    alpha=Q(291,10**5)*L,Q(291,10**5)*H
    assert 0<alpha[0]<alpha[1]<Q(1,100)
    assert 1<pref[0]<pref[1]<Q(11,10)
    zeta=[]
    M=10**5
    for j in range(1,9):
        # Integral-test bounds on zeta(2j), with downward rounded partial sum.
        k=2*j
        p=Q(sum(D//n**k for n in range(1,M+1)),D)
        lo=p+Q(1,(k-1)*(M+1)**(k-1))
        hi=p+Q(M,D)+Q(1,(k-1)*M**(k-1))
        assert 1<lo<hi<2
        zeta.append((lo,hi))
    assert zeta[0][0]<L**2/6<H**2/6<zeta[0][1]
    c=B2**2/8
    q0=Q(22,100)
    assert c*q0**4<Q(1,2) and V*q0**2<Q(1,50)
    tail=Q(22,10)*Q(1,2)**9*2/factorial(18)
    assert tail+3*Q(1,50)**9/factorial(9)<Q(1,10**17)
    return alpha,pref,zeta


def times(a,b):
    p = [x*y for x in a for y in b]
    return min(p),max(p)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def polynomial(x,con):
    # Polynomial in y=(r/2)^2, x=2*kappa. x alone for the G zero.
    alpha,pref,zeta=con
    assert abs(x)<=Q(22,100)
    g=[(Q(0),Q(0)) for _ in range(17)]
    g[0]=(-alpha[1],-alpha[0])
    for j in range(1,9):
        p=(B2**2*x**4/8)**j/factorial(2*j)
        g[2*j]=times(times(pref,zeta[j-1]),(p,p))
    return g


def certify(kind,k,con,M):
    tail=Q(1,10**17)
    if kind=="G":
        l,h=(-tail,tail)
        for c in polynomial(k,con):
            l,h=add((l,h),c)
        return l,h
    g=polynomial(2*k,con)
    out=(Q(0),Q(0))
    for i in range(9):
        a=(-V*(2*k)**2)**i/factorial(i)
        for j,c in enumerate(g):
            out=add(out,times(times(c,(a,a)),M[i+j]))
    err=tail*M[0][1]
    return add(out,(-err,err))


def main():
    check_atoms()
    check_directed_cycles()
    check_turn_marks()
    con=constants()
    w=moments()
    L,H=times(w[0],tuple(4*x for x in con[0]))
    assert Q(40025135797,10**14)<L<H<Q(40025135800,10**14)
    raw=[(x,x) for j in range(25) if (x:=Q(8,2*j+3)*(1-Q(1,2**(2*j+3))))]
    for tag,a,b,m in (("G","0.085986852","0.085986853",None),
                      ("raw","0.051497391","0.051497392",raw),
                      ("canonical","0.108972084","0.108972085",w)):
        lo=certify(tag,Q(a),con,m)
        hi=certify(tag,Q(b),con,m)
        assert lo[1]<0<hi[0]
        print(tag,"strict root bracket",a,b,"signed margins",
              float(lo[1]),float(hi[0]))
    assert certify("raw",Q(2,25),con,raw)[0]>0
    assert certify("canonical",Q(2,25),con,w)[1]<0


if __name__=="__main__":
    main()
