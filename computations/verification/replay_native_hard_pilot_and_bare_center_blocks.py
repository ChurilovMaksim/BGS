"""Exact integer and modular replay of the bounded N=41 hard pilot."""
from fractions import Fraction
import json
import numpy as np

N, H, Q = 41, 41, 21
WT = np.array([-6, 0, 6, 2, -2], dtype=np.int64)
LABELS = [(d, o) for d in range(N) for o in range(1 if d == 0 else 2)]


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


COEF=np.array([[0,0,0],[15,31,15],[21,12,21],[20,29,20],[26,10,26]], dtype=np.int64)
PTS=np.array([(d,0 if o else d,0,d if o else 0) for d,o in LABELS])
def ph(r,c,p,pp):
    x=COEF[p];y=COEF[pp]
    return (x[0]*(r[...,0]**2-r[...,1]**2)+x[1]*(r[...,0]*c[...,0]-r[...,1]*c[...,1])
        +x[2]*(c[...,0]**2-c[...,1]**2)+y[0]*(r[...,2]**2-r[...,3]**2)
        +y[1]*(r[...,2]*c[...,2]-r[...,3]*c[...,3])
        +y[2]*(c[...,2]**2-c[...,3]**2))%N
D=len(PTS); S=10**17
def root_intervals():
    # Entire verification uses rational arithmetic. Machin with alternating
    # remainder bounds, then Taylor at a fixed rational argument. The
    # first derivative of real sin and cos is bounded by one.
    def atan_bounds(q):
        lo=sum((Fraction((-1)**k,(2*k+1)*q**(2*k+1))
                for k in range(50)),Fraction(0))
        return lo,lo+Fraction(1,101*q**101)
    alo,ahi=atan_bounds(5);blo,bhi=atan_bounds(239)
    plo,phi=16*alo-4*bhi,16*ahi-4*blo
    require(0<plo<phi<Fraction(22,7),"pi enclosure")
    from math import factorial
    rem_c=Fraction(7**63,factorial(63))
    rem_s=Fraction(7**64,factorial(64))
    out=[]
    for k in range(N):
        lo=2*plo*k/N;hi=2*phi*k/N
        x=Fraction((lo*10**32).__floor__(),10**32)
        d=hi-x
        a=Fraction(1);b=x;u=a;v=b
        for j in range(1,32):
            a*=-x*x/Fraction(2*j-1)/Fraction(2*j)
            b*=-x*x/Fraction(2*j)/Fraction(2*j+1)
            u+=a;v+=b
        out.append(((u,d+rem_c),(v,d+rem_s)))
    return out

def chirp():
    require(tuple(COEF[1])==tuple(t%N for t in
            (-3*pow(8,-1,N),2*pow(8,-1,N),-3*pow(8,-1,N))),"start chirp")
    a,b,c=(int(x) for x in COEF[1])
    for n in range(1,4):
        x,y,z=(int(t) for t in COEF[n])
        q=pow((4*(z+a))%N,-1,N)
        require(tuple(COEF[n+1])==((x-y*y*q)%N,(-2*y*b*q)%N,(c-b*b*q)%N),"complete square")
    x,y,z=(int(t) for t in COEF[4])
    require((z+a)%N==0 and (y+b)%N==0 and (x+c)%N==0,"caustic period")
def cert_compressions():
    z=root_intervals()
    Z={}
    for den in (1,N):
        vals=[]
        for pair in z:
            row=[]
            for mid,rad in pair:
                n=round(S*mid/den)
                require(abs(Fraction(n,S)-mid/den)+rad/den<=Fraction(1,S),
                        "root fixed-point enclosure")
                row.append(n)
            vals.append(row)
        Z[den]=np.array(vals,dtype=object)
    out={}; trace={}
    rr=PTS[:,None,:];cc=PTS[None,:,:]
    for p in range(5):
      for pp in range(5):
        if p==pp==0:
            out[p,pp]=(np.eye(D,dtype=object)*S,np.zeros((D,D),dtype=object))
            trace[p,pp]=(D*N*S,0)
            continue
        if p and pp:
            e=ph(rr,cc,p,pp)
            use=(e==ph(rr+1,cc,p,pp)) & (e==ph(rr,cc+1,p,pp))
            den=N
        else:
            t=0 if p==0 else 2
            d=(rr[...,t]-cc[...,t])%N
            zc=cc+d[...,None]
            e=ph(rr,zc,p,pp)
            use=((rr[...,t+1]-zc[...,t+1])%N==0)&(e==ph(rr+1,zc+1,p,pp))
            den=1
        out[p,pp]=tuple(np.where(use,Z[N][e,k],0) for k in range(2))
        e=ph(PTS,PTS,p,pp)
        use=e==ph(PTS+1,PTS+1,p,pp)
        trace[p,pp]=tuple(int(np.sum(np.where(use,Z[den][e,k],0))) for k in range(2))
    return out, trace
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def mul(a,b):
    x,y=a;u,v=b
    return (x@u-y@v,x@v+y@u)
def scale(a,k):
    return tuple(k*x for x in a)
def tr(a):
    return tuple(np.trace(x) for x in a)
def trmult(a,b):
    x,y=a;u,v=b
    return (np.sum(x*u.T-y*v.T), np.sum(x*v.T+y*u.T))
def normupper(a):
    # maximum row/column ℓ1 of |Re|+|Im| bounds spectral norm.
    w=abs(a[0])+abs(a[1])
    return int(max(np.max(w.sum(axis=0)),np.max(w.sum(axis=1))))
def fixed_recurrence(C):
    """Choose and check a rational candidate without numerical dependencies."""
    f = [C[0]]
    res = 0
    nearest = np.frompyfunc(lambda x: (S//2-int(x))//S, 1, 1)
    for j in range(1, H):
        Rj = (np.zeros((D, D), dtype=object), np.zeros((D, D), dtype=object))
        for t in range(1, min(4, j)+1):
            Rj = add(Rj, mul(C[t], f[j-t]))
        f.append(tuple(nearest(x) for x in Rj))
        res = max(res, normupper(add(Rj, scale(f[-1], S))))
    return f, res


def cert():
    raw_window=[(51+j,j*(9-abs(j))) for j in range(-8,9)]
    reduced=[sum(w for p,w in raw_window if p%5==j) for j in range(5)]
    require(reduced==list(WT) and sum(abs(w) for p,w in raw_window)==240 and
            sum(abs(p*w) for p,w in raw_window)==51*240,"literal clock and weight guard")
    chirp()
    matrices,trace=cert_compressions()
    C=[matrices[r,r] for r in range(5)]
    f,res=fixed_recurrence(C)
    ident=matrices[0,0]
    require(all(np.array_equal(a,b) for a,b in zip(f[0],ident)),"constant coefficient")
    maxf=max(normupper(a) for a in f)
    G=[sub(f[j],f[j-5]) if j>=5 else f[j] for j in range(H)]
    maxg=max(normupper(a) for a in G)
    # Each root component rounded on scale S. Bound by 1/S per real
    # component and hence each matrix error by 2D/S in spectral norm.
    epsC=Fraction(2*D,S)
    eps_res=Fraction(res,S*S)+4*epsC*Fraction(maxf,S)
    # Exact Toeplitz with Re>=1/2, and row/column sum across its h blocks.
    eps_inv=2*H*eps_res
    err_uniform_operator=2*H*D*eps_inv
    # Terminal coefficients have ℓ1≤2; per compressed residue block error epsC.
    err_uniform_terminal=Fraction(maxg,S)* (2*epsC) * D*H*(H+1)/2
    # Full residue trace error ≤2D/S and uniform trace ≤D epsC.
    err_nonuniform=5*(Fraction(4*D,S)+2*D*epsC)
    # Upper bound from telescoping the exact literal hard product and terminal.
    delta = Fraction(2*N,10**80)
    rank = D*N
    eps_native = 16*rank*H*(H-1)*delta + 4*rank*H*(102+Q+4)*delta
    require(eps_native < Fraction(1,10**68), "literal transfer guard")
    err=err_uniform_operator+err_uniform_terminal+err_nonuniform+eps_native
    def term(j,n,data):
        t=(0,0)
        for p in range(5):
            for pp in range(5):
                coeff=int(WT[p]*WT[pp])
                if coeff:
                    t=add(t,scale(add(data[(p+j-n)%5,(pp-n)%5],data[(p-n)%5,(pp+j-n)%5]),coeff))
        return t
    raw={}
    for j in range(5):
        b=[term(j,d,matrices) for d in range(5)]
        u=(0,0)
        for d in range(H):
            u=add(u,scale(trmult(G[d],b[d%5]),H-d))
        u=add(u,scale(sub(term(j,0,trace),tr(b[0])),5*S))
        raw[j]=tuple(Fraction(int(x),S*S*57600) for x in u)
    require(err<Fraction(1,100000),"pilot interval wider than requested")
    def bound(x,up):
        n=x.numerator*10**10
        d=x.denominator
        k=(-(-n//d)) if up else n//d
        return f"{chr(45) if k<0 else chr(43)}{abs(k)//10**10}.{abs(k)%10**10:010d}"
    out=[raw[(Q+t)%5] for t in range(-4,5)]
    e=[];o=[]
    for t in range(-4,5):
        a,b=out[t+4],out[4-t]
        e.append(tuple((a[c]+b[c])/2 for c in range(2)))
        o.append(tuple((a[c]-b[c])/2 for c in range(2)))
    def energy(x):return sum(Fraction(5-abs(t),25)*(a*a+b*b) for t,(a,b) in zip(range(-4,5),x))
    def energy_interval(x):
        E=energy(x)
        cap=max(abs(a)+abs(b) for a,b in x)
        delta=2*err*cap+err*err
        return [bound(E-delta,False),bound(E+delta,True)]
    result={'norm_error_raw_upper':bound(err,True),'exact_residual_max':str(res),
            'scale':S,'bare_to_literal_error_cap':str(eps_native),
            'sample_real_intervals':[[bound(x[0]-err,False),bound(x[0]+err,True)] for x in out],
            'sample_imag_intervals':[[bound(x[1]-err,False),bound(x[1]+err,True)] for x in out],
            'even_mean_square':energy_interval(e),'odd_mean_square':energy_interval(o)}
    for lo,hi in zip(result['sample_real_intervals'],
                     [('-6.750','-6.749'),('-20.246','-20.245'),
                      ('0.00069','0.00070'),('20.246','20.247'),
                      ('6.74860974','6.74860979'),('-6.750','-6.749'),
                      ('-20.246','-20.245'),('0.00069','0.00070'),
                      ('20.246','20.247')]):
        require(Fraction(hi[0]) <= Fraction(lo[0]) <= Fraction(lo[1]) <= Fraction(hi[1]),
                "published interval guard")
    return result


def modular_literal_check(root):
    P = 83
    require(pow(root,N,P)==1 and root!=1 and 37**2%P==N,"field embedding")
    phase = np.array([pow(root,x,P) for x in range(N)],dtype=np.int64)
    field_eye = np.eye(D,dtype=np.int64)
    Hm = {}
    rr=PTS[:,None,:]; cc=PTS[None,:,:]
    for p in range(5):
      for pp in range(5):
        if p==pp==0:
            Hm[p,pp]=field_eye
            continue
        if p and pp:
            e=ph(rr,cc,p,pp)
            use=(e==ph(rr+1,cc,p,pp)) & (e==ph(rr,cc+1,p,pp))
        else:
            leg=0 if p==0 else 2
            d=(rr[...,leg]-cc[...,leg])%N
            zc=cc+d[...,None]
            e=ph(rr,zc,p,pp)
            use=((rr[...,leg+1]-zc[...,leg+1])%N==0)&(e==ph(rr+1,zc+1,p,pp))
        Hm[p,pp]=np.where(use,phase[e]*pow(N,-1,P),0)%P
    C=[Hm[n,n] for n in range(5)]
    f=[field_eye]
    for n in range(1,H):
        f.append((-sum(C[r]@f[n-r] for r in range(1,min(4,n)+1)))%P)
    G=[(f[n]-(f[n-5] if n>=5 else 0))%P for n in range(H)]
    # Literal ordered hard projections on the bare uniform orbit span.
    # Vectors need not be independent; only their exact Gram enters.
    K=np.block([[C[(r-s)%5] for s in range(5)] for r in range(5)])
    E=np.zeros_like(K)
    for n in range(H):
        start=(n%5)*D
        ss=slice(start,start+D)
        E[ss,:]=(E[ss,:]-K[ss,:]@E)%P
        E[ss,ss]=(E[ss,ss]+field_eye)%P
    def term(j,n):
        return pow(57600,-1,P)*sum(
            int(WT[p]*WT[pp])*(Hm[(p+j-n)%5,(pp-n)%5]+Hm[(p-n)%5,(pp+j-n)%5])
            for p in range(5) for pp in range(5) if WT[p]*WT[pp])%P
    values=[]
    for j in range(5):
        b=[term(j,d) for d in range(5)]
        u=sum((H-n)*int(np.sum(G[n]*b[n%5].T)) for n in range(H))%P
        KH=np.block([[b[(s-r)%5] for s in range(5)] for r in range(5)])
        require(u==int(np.sum(KH*E.T))%P,"literal product vs Toeplitz")
        values.append(u)
    return values


def conductor_guard():
    checks=0
    for n in range(1,13):
        M=41**n
        a,b,c,d=1,0,0,1
        for t in range(1,2401):
            a,b,c,d=(3*a+2*b)%M,(4*a+3*b)%M,(3*c+2*d)%M,(4*c+3*d)%M
            g=1
            if t%5==0:
                u=t//5
                g=41
                while u%41==0 and g<M:
                    u//=41
                    g*=41
            from math import gcd
            require(g==gcd(b,M) and (a-1)%g==0 and (d-1)%g==0,"conductor")
            checks+=1
    return checks


from functools import lru_cache
from math import gcd

def bmul(A,B,N):
    a,b,c,d=A; e,f,g,h=B
    return ((a*e+b*g)%N,(a*f+b*h)%N,(c*e+d*g)%N,(c*f+d*h)%N)

@lru_cache(None)
def power(m,N):
    A=(3,4,2,3); B=(1,0,0,1)
    while m:
        if m%2:B=bmul(B,A,N)
        m//=2
        if m:A=bmul(A,A,N)
    return B

@lru_cache(None)
def data(p,s,N):
    T=5*N//41
    p%=T
    if not p:
        return (N,0,0) if not s else (0,0,0)
    a,b,c,_=power(p,N)
    ai=pow(a,-1,N)
    ell=c*ai%N
    r=b*ai%N
    d=gcd(r,N)
    if not (d<N and (ai-1)%d==0 and s%d==0):
        raise ValueError("outside supported subgroup probe")
    j=pow(2*(r//d),-1,N//d)
    u=(ai-1)//d
    v=ai*s//d
    c2=-(ell*pow(2,-1,N)+d*j*u*u)%N
    c1=-(ell*s+2*d*j*u*v)%N
    return d,c2,c1

def N_trace(p,pp,s,N):
    d,a,b=data(p,s,N)
    f,c,e=data(pp,s,N)
    if not d*f:return 0
    g=gcd(a-c,N)
    return d*f*(N-1+(g if (b-e)%g==0 else 0))

def samples(n):
    N=41**n; T=5*N//41
    if power(T,N)!=(1,0,0,1):
        raise ValueError("period")
    anchor=(5*N-1)//4
    q=(N+1)//2
    W=tuple((anchor+s,s*(9-abs(s))) for s in range(-8,9) if s)
    def run(j):
        a=[]
        for l in range(41):
            s=l*(N//41)
            z=sum(w*v*(N_trace(p+j,pp,s,N)+N_trace(p,pp+j,s,N))
                  for p,w in W for pp,v in W)
            a.append(z)
        return Fraction(T*(41*a[0]-sum(a)),41*N*240**2)
    return [run(q+t) for t in range(-4,5)]

def main():
    exact=cert()
    mod=[modular_literal_check(3),modular_literal_check(28)]
    require(mod[0]==mod[1],"conjugate embeddings")
    print(json.dumps({"pilot":exact,"uniform_mod83":mod,"conductor_checks":conductor_guard(),
                      "max_conductor_n41":[str(x) for x in samples(1)]},
                     sort_keys=True))


if __name__=="__main__":
    main()
