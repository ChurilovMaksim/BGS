import itertools, math, json, numpy as np
from collections import defaultdict
rng=np.random.default_rng(20261231)
checks=defaultdict(int); maxerr=defaultdict(float)
def chk(key,e,tol=1e-10):
    e=float(abs(e)); checks[key]+=1; maxerr[key]=max(maxerr[key],e)
    if e>tol: raise AssertionError((key,e,tol))
def frame(n,d):
    h=rng.normal(size=(d,n))+1j*rng.normal(size=(d,n))
    j,_=np.linalg.qr(h)
    # equal-norm exact frame via random Fourier subcolumns
    rows=np.arange(d)[:,None]; cols=rng.choice(d,n,replace=False)[None,:]
    j=np.exp(2j*np.pi*rows*cols/d)/np.sqrt(d)*np.exp(1j*rng.uniform(0,2*np.pi,(d,1)))
    return j

def poly(w,U,r): return sum(np.linalg.matrix_power(U,j)*w**j/r for j in range(r,2*r))
def unitary(n):
    h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return np.linalg.qr(h)[0]

# exact renewal recurrence, maximum and finite root gap
roots=[]
for r in range(2,31):
    u=[1.0]+[0.0]*600
    for k in range(1,len(u)):
        u[k]=sum(u[k-j] for j in range(r,2*r) if k>=j)/r
        assert u[k]>=0 and u[k]<=1/r+1e-14
        checks['renewal_bound']+=1
    g=np.ones(2*r-1); g[r:]=1-np.arange(1,r)/r
    rho=np.roots(g[::-1]); gap=r*(min(abs(rho))-1); roots.append(gap)
    assert gap>0.1; checks['nontrivial_root_gap']+=1
# Exact expectation multiplier (including singleton invariance and first derivative)
for m in range(1,10):
    for k in range(1,m+1):
        for cuts in itertools.combinations(range(1,m),k-1):
            occ=np.diff([0,*cuts,m]); p=.13; q0=.2+.31j; q=1-p+p*q0
            # brute force limited support (still includes all counted composition patterns)
            if k<=6:
                brute=sum(p**sum(s)*(1-p)**(k-sum(s))*np.prod([q0**int(n*b) for n,b in zip(occ,s)])/q**m for s in itertools.product((0,1), repeat=k))
                target=np.prod(1-p+p*q0**occ)/q**m
                chk('occupancy_expectation',brute-target)
            if k==m: chk('singleton_invariance',np.prod(1-p+p*q0**occ)/q**m-1)
            eps=1e-5; f=lambda q0: np.prod(1-p+p*q0**occ)/(1-p+p*q0)**m
            chk('occupancy_derivative',(f(eps)-f(-eps))/(2*eps)/f(0)-p*(sum(occ==1)-m)/(1-p),2e-8)
# Actual determinant ratio from frame vs physical and exact rank-one update, completion loop log.
for n in (2,3,4):
    d=n*n
    for r in (2,4,7):
        for _ in range(12):
            U=unitary(n); J=frame(n,d); E=[np.outer(row.conj(),row) for row in J]
            chk('frame_tight',np.linalg.norm(sum(E)-np.eye(n)))
            S=rng.choice(d,size=max(1,d//3),replace=False); B=sum(E[x] for x in S)
            A=.65; C=.81; z=.73*np.exp(1j*rng.uniform(0,2*np.pi)); p=.08; Q=.51*np.exp(1j*rng.uniform(0,2*np.pi)); t=1-Q; q=1-p*t
            def D(w,B,Q):
                t=1-Q; q=1-p*t
                return np.linalg.det(np.eye(n)-poly(w,U,r)@(np.eye(n)-t*B)/q)
            F=lambda B,Q: D(C*z,B,Q)/D(A*z,B,Q)
            x=next(x for x in range(d) if x not in S); u=.37
            al=[]
            for s in (A,C):
                V=poly(s*z,U,r)@(np.eye(n)-t*B)/q; G=np.linalg.inv(np.eye(n)-V)
                al.append(t*np.trace((G-np.eye(n))@np.linalg.inv(np.eye(n)-t*B)@E[x]))
            chk('rank_one_ratio',F(B+u*E[x],Q)-F(B,Q)*(1+u*al[1])/(1+u*al[0]))
            for s in (A,C):
                phy=D(s*z,B,Q)
                diag=np.ones(d,dtype=complex); diag[S]=Q
                frm=np.linalg.det(np.eye(d)-J@poly(s*z,U,r)@J.conj().T@np.diag(diag)/q)
                chk('determinant_sylvester',phy-frm)
            def R(w):
                P=poly(w,U,r); return P@np.linalg.inv(np.eye(n)-P)
            RA,RC=R(A*z),R(C*z)
            macro=np.linalg.det(np.eye(n)-poly(C*z,U,r))/np.linalg.det(np.eye(n)-poly(A*z,U,r))
            cut=np.linalg.det(np.eye(n)-poly(C*z,U,r)@(np.eye(n)-B))/np.linalg.det(np.eye(n)-poly(A*z,U,r)@(np.eye(n)-B))
            quotient=np.linalg.det(np.eye(n)+RC@B)/np.linalg.det(np.eye(n)+RA@B)
            chk('exact_completion',cut-macro*quotient)
            terms=[]
            for j in range(1,60):
                XC,XA=RC@B,RA@B
                direct=np.trace(np.linalg.matrix_power(XC,j)-np.linalg.matrix_power(XA,j))
                tel=sum(np.trace(np.linalg.matrix_power(XC,k)@(XC-XA)@np.linalg.matrix_power(XA,j-1-k)) for k in range(j))
                chk('loop_telescope',direct-tel)
                terms.append((-1)**(j+1)*direct/j)
            chk('loop_exponential',np.exp(sum(terms))-quotient)
            # Wrong-order determinant ratio control (dropping denominator factor) should differ typically.
            if abs(quotient-np.linalg.det(np.eye(n)+RC@B))>1e-7: checks['wrong_completion_rejected']+=1
# Colored complete coefficient using direct multivariate determinant ratio for two vertices.
# 2x2 determinant: 1 - (x+y) - (u+v) + (x+y)(u+v) - (s+t)(w+z)
from fractions import Fraction as F
names=8; zero=(0,)*names; one=[tuple(int(i==j) for i in range(names)) for j in range(names)]
def mul(a,b,cap):
    c=defaultdict(F)
    for e,x in a.items():
        for f,y in b.items():
            ef=tuple(i+j for i,j in zip(e,f))
            if sum(ef)<=cap:c[ef]+=x*y
    return {k:v for k,v in c.items() if v}
def det2(weights):
    a={one[i]:weights[i] for i in (0,1)}; d={one[i]:weights[i] for i in (2,3)}; b={one[i]:weights[i] for i in (4,5)}; c={one[i]:weights[i] for i in (6,7)}
    out=defaultdict(F,{zero:F(1)})
    for D,sign in ((a,-1),(d,-1),(mul(a,d,2),1),(mul(b,c,2),-1)):
        for k,v in D.items():out[k]+=sign*v
    return dict(out)
cap=6; vs=(F(7,5),F(11,7),F(7,5),F(11,7),F(7,5),F(11,7),F(7,5),F(11,7))
den=det2([F(1)]*8); num=det2(vs); L={k:-v for k,v in den.items() if k!=zero}; power={zero:F(1)}; inv=defaultdict(F,power)
for d in range(1,cap+1):
    power=mul(power,L,cap)
    for k,v in power.items():inv[k]+=v
ratio=mul(num,inv,cap)
for e in itertools.product(range(cap+1),repeat=8):
    if sum(e)>cap or e[4]+e[5]!=e[6]+e[7] or not sum(e):continue
    n0=sum(e[i] for i in (0,1,4,5)); n1=sum(e[i] for i in (2,3,6,7))
    c=F(math.factorial(n0)*math.factorial(n1),math.prod(math.factorial(i) for i in e));
    p00=sum(vs[i]*e[i] for i in (0,1))/n0 if n0 else 0; p01=sum(vs[i]*e[i] for i in (4,5))/n0 if n0 else 0
    p11=sum(vs[i]*e[i] for i in (2,3))/n1 if n1 else 0; p10=sum(vs[i]*e[i] for i in (6,7))/n1 if n1 else 0
    target=c*((1-p00)*(1-p11)-p01*p10)
    assert ratio.get(e,0)==target,(e,ratio.get(e,0),target); checks['colored_complete_coefficient_exact']+=1
print(json.dumps({'checks':dict(checks),'maximum_absolute_error':dict(maxerr),'minimum_r_root_gap':min(roots),'scope':'finite algebra and numerical sanity checks; not asymptotic proof or BGS closure'},indent=2,sort_keys=True))
