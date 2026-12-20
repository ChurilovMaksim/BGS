"""Exact Gaussian-integer fixture for terminal-Hardy visit and clock algebra.

A two-state test unitary U0/5 is used only to replay finite identities; no
numerical model of the native map or verification of asymptotic rates.
"""
from itertools import product
from math import lcm
import json

O=(0,0)
ONE=(1,0)
I=(0,1)
def need(p):
    if not p:
        raise ArithmeticError('failed exact Gaussian-integer check')
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def scale(a,n):
    return (a[0]*n,a[1]*n)
def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):
    return (a[0],-a[1])
def sq(a):
    return a[0]*a[0]+a[1]*a[1]
def total(vals):
    s=O
    for v in vals:s=add(s,v)
    return s
def eye(n):
    return [[ONE if i==j else O for j in range(n)] for i in range(n)]
def mm(a,b):
    return [[total(mul(x,y) for x,y in zip(row,col) if x!=O and y!=O)
              for col in zip(*b)] for row in a]
def mp(a,k):
    r=eye(len(a))
    for _ in range(k):r=mm(r,a)
    return r
def ma(a,b):
    return [[add(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]
def ms(a,t):
    return [[scale(x,t) for x in r] for r in a]
def trace(a):
    return total(a[j][j] for j in range(len(a)))
def sub(a,rows,cols):
    return [[a[i][j] for j in cols] for i in rows]
def conjmat(a):
    return [[conj(x) for x in r] for r in a]
def tensor(*factors):
    m=[[ONE]]
    for a in factors:
        m=[[mul(x,y) for x in row for y in ar] for row in m for ar in a]
    return m
def stash(out,k,v):
    out[k]=ma(out[k],v) if k in out else v
def wm(X,Q):
    return {0:[[v if j not in Q else O for j,v in enumerate(row)] for row in X],
            1:[[v if j in Q else O for j,v in enumerate(row)] for row in X]}
def times_w(p,q):
    out={}
    for i,a in p.items():
        for j,b in q.items():stash(out,i+j,mm(a,b))
    return out
def wt_powers(X,h,Q):
    p={0:eye(len(X))}; A=wm(X,Q)
    for _ in range(h):p=times_w(p,A)
    return p
def w_derivative(X,A1,h,Q):
    n=len(X); p={0:eye(n)}; dp={}
    X=wm(X,Q); W=wm(A1,Q)
    for _ in range(h):
        q=times_w(dp,X)
        for k,a in times_w(p,W).items(): stash(q,k,a)
        p=times_w(p,X); dp=q
    return {k:trace(v) for k,v in dp.items()}

N=2
U0=[[(3,0),(0,4)],[(0,4),(3,0)]]
B0=mp(U0,5)
V=tensor(B0,B0,conjmat(B0),conjmat(B0))
A_SCALE=5**20
labels=list(product(range(N),repeat=4))
Q={i for i,(a,b,c,d) in enumerate(labels) if (a,b) in ((c,d),(d,c))}
P=[i for i in range(len(V)) if i not in Q]
Qj=sorted(Q)
S=[[V[i][j] if i in Q and j in Q and labels[i][0]==labels[j][0] else O
    for j in range(len(V))] for i in range(len(V))]
R=ma(V,ms(S,-1))
H=ms(eye(len(V)),0)
q0,p0=Qj[1],P[2]
H[q0][p0]=(1,2)
H[p0][q0]=(1,-2)
H[q0][q0]=(2,0)
H[P[1]][Qj[3]]=(0,3)
H[Qj[3]][P[1]]=(0,-3)
dV=[[mul(I,v) for v in row] for row in mm(H,V)]
VQ=sub(V,Qj,Qj)
SQ=sub(S,Qj,Qj)
B1=sub(V,Qj,P)
C1=sub(V,P,Qj)
D1=sub(V,P,P)
HQ=sub(H,Qj,Qj)
HP=sub(H,P,Qj)
HMAX=5
F={1:VQ}
EH={0:HQ}
for j in range(1,HMAX+1):
    F[j+1]=mm(mm(B1,mp(D1,j-1)),C1)
    EH[j]=mm(mm(B1,mp(D1,j-1)),HP)
FS=F.copy(); FS[1]=ma(FS[1],ms(SQ,-1))
def times_z(p,q):
    out={}
    for i,a in p.items():
        for j,b in q.items():
            if i+j<=HMAX:
                stash(out,i+j,mm(a,b))
    return out
def all_z_powers(base):
    out=[{0:eye(len(Qj))}]
    for _ in range(HMAX):
        out.append(times_z(out[-1],base))
    return out
Fp=all_z_powers(F)
FSp=all_z_powers(FS)
def tr_at(p,j):
    return trace(p[j]) if j in p else O

d_count=root_count=root_nonzero=0
for h in range(1,HMAX+1):
    fA=w_derivative(V,dV,h,Q)
    fB=w_derivative(R,dV,h,Q)
    vP=wt_powers(V,h,Q); rP=wt_powers(R,h,Q); W=wt_powers(R,h-1,Q)
    HS=mm(H,S)
    for r in range(1,h+1):
        twisted=add(trace(mm(H,vP[r])),scale(trace(mm(H,rP[r])),-1))
        exposed=trace(mm(HS,W[r-1]))
        f=add(fA[r],scale(fB[r],-1))
        need(f==mul((0,h),add(twisted,scale(exposed,-1))))
        d_count+=1
        e=tr_at(times_z({0:SQ},times_z(FSp[r-1],EH)),h-1)
        need(e==exposed)
        root_count+=1
        root_nonzero+=(e!=O)
need(root_nonzero>0)

def all_w_amplitude_powers(h):
    left=wm(V,Q); sx=wm(ms(S,-1),Q)
    p={(0,0):eye(len(V))}
    for _ in range(h):
        out={}
        for (r,q),x in p.items():
            for j,y in left.items():stash(out,(r+j,q),mm(x,y))
            for j,y in sx.items():stash(out,(r+j,q+1),mm(x,y))
        p=out
    return p
def comps(a,k):
    if k==1:
        yield (a,)
    else:
        for i in range(a+1):
            for t in comps(a-i,k-1):yield (i,)+t

dirichlet_gap_count=gap_nonzero=0
for h in range(2,HMAX+1):
    g=all_w_amplitude_powers(h)
    for r in range(2,h+1):
        for q in range(2,r+1):
            signed=scale(trace(g[(r,q)]),-1)
            total_gap=O
            for ss in comps(r-q,q):
                pol={0:eye(len(Qj))}
                for s in ss:
                    pol=times_z(pol,times_z({0:SQ},Fp[s]))
                total_gap=add(total_gap,tr_at(pol,h-q))
            need(scale(signed,q)==scale(total_gap,h*(1 if q%2 else -1)))
            dirichlet_gap_count+=1
            gap_nonzero+=(signed!=O)
need(gap_nonzero>0)

# Coefficient identity underlying the broad compression estimate, for both
# a unitary and a contraction obtained by an initial coordinate deletion.
broad_count=0
for remove in [None,P[-1]]:
    keep=[j for j in range(len(V)) if j!=remove]
    Ap=[i for i in P if i!=remove]
    VA=sub(V,keep,keep)
    DA=sub(V,Ap,Ap)
    Bc=sub(V,Qj,Ap); Cc=sub(V,Ap,Qj)
    Fc={1:VQ}
    for j in range(2,HMAX+1):
        Fc[j]=mm(mm(Bc,mp(DA,j-2)),Cc)
    zpow=all_z_powers(Fc)
    for h in range(1,HMAX+1):
        den=lcm(*range(1,h+1))
        loss=add(trace(mp(VA,h)),scale(trace(mp(DA,h)),-1))
        log_coeff=total(scale(tr_at(zpow[r],h),den//r) for r in range(1,h+1))
        need(scale(loss,den)==scale(log_coeff,h))
        broad_count+=1

# Exact column energy telescope for the exit Hardy E_H, after clearing denominators.
energy_count=0
for v in range(len(Qj)):
    for t in range(1,HMAX+1):
        X=mm(mp(D1,t),HP)
        e=sum(A_SCALE**(2*(t-j))*sum(sq(row[v]) for row in EH[j]) for j in range(t+1))
        e+=sum(sq(row[v]) for row in X)
        e0=A_SCALE**(2*t)*(sum(sq(row[v]) for row in HQ)+sum(sq(row[v]) for row in HP))
        need(e==e0)
        energy_count+=1

# Actual clock-factorization algebra, no arithmetic relation between mock q and N required.
mixed_count=0
qshift=2
P1=tensor(mp(U0,qshift),eye(N),conjmat(mp(U0,qshift)),eye(N))
P2=tensor(eye(N),mp(U0,qshift),eye(N),conjmat(mp(U0,qshift)))
J=ms(eye(len(V)),5**(2*qshift))
for m,mp1 in [(16,21),(11,19),(21,16)]:
    h=min(m//5,mp1//5)
    x,y=mp(U0,m-5*h),mp(U0,mp1-5*h)
    G=mm(mm(tensor(x,y,conjmat(x),conjmat(y)),ma(J,ms(P1,-1))),ma(J,ms(P2,-1)))
    a0=lambda k: 5**(2*qshift)*sq(trace(mp(U0,k)))-sq(trace(mp(U0,k+qshift)))
    need(trace(mm(mp(V,h),G))==(a0(m)*a0(mp1),0))
    mixed_count+=1
print(json.dumps(dict(derivative_coefficients=d_count,exposed_coefficients=root_count,
    nonzero_exposed=root_nonzero,cyclic_mark_coefficients=dirichlet_gap_count,
    nonzero_cyclic_mark=gap_nonzero,broad_coefficients=broad_count,
    exit_energy_checks=energy_count,mixed_clock_checks=mixed_count),sort_keys=True))

# Reflected and unguarded original-clock grouping, including h=0.
# Before projection, compare each translated fourfold term with the two
# separately evaluated physical trace powers; regroup compression losses.
from functools import lru_cache

Udag = conjmat(list(map(list, zip(*U0))))
@lru_cache(None)
def power_u(k):
    return mp(U0 if k >= 0 else Udag, abs(k))
@lru_cache(None)
def term_tensor(a,b):
    X,Y=power_u(a),power_u(b)
    return tensor(X,Y,conjmat(X),conjmat(Y))
@lru_cache(None)
def phase_energy(k):
    return sq(trace(power_u(k)))
def dot_trace(A,B):
    return total(mul(x,y) for row,col in zip(A,zip(*B))
                 for x,y in zip(row,col) if x!=O and y!=O)
VP={h:mp(V,h) for h in range(3)}
DP={h:mp(sub(V,P,P),h) for h in range(3)}
DEN=100
SHIFT=3
def translate_term(h,p,p1,s,s1,a,b):
    aa,bb=p+a*s*SHIFT,p1+b*s1*SHIFT
    G=term_tensor(aa,bb)
    den=20*h+2*(abs(aa)+abs(bb))
    full=scale(dot_trace(VP[h],G),5**(DEN-den))
    compressed=scale(dot_trace(DP[h],sub(G,P,P)),5**(DEN-den))
    return full, add(full,scale(compressed,-1))

groups={}
direct=O
full_aggregate=O
translated_checks=0
opposite_sign_pairs=0
zero_prefix_pairs=0
for m in range(-11,12):
    for m1 in range(-10,13):
        n,n1=abs(m),abs(m1)
        s,s1=(-1 if m<0 else 1),(-1 if m1<0 else 1)
        h=min(n//5,n1//5)
        p,p1=n-5*h,n1-5*h
        weight=((m+30)*(m1+18))%17-8
        g=(s,s1,n1-n,n%5)
        pos,ww=groups.setdefault(g,((p,p1),{}))
        need(pos==(p,p1))
        ww[h]=ww.get(h,0)+weight
        for a,b in product(range(2),repeat=2):
            u,v=m+a*SHIFT,m1+b*SHIFT
            predicted=5**(DEN-2*(abs(u)+abs(v)))*phase_energy(u)*phase_energy(v)
            full,delta=translate_term(h,p,p1,s,s1,a,b)
            need(full==(predicted,0))
            sign=(-1)**(a+b)
            direct=add(direct,scale(delta,weight*sign))
            full_aggregate=add(full_aggregate,scale(full,weight*sign))
            translated_checks+=1
        opposite_sign_pairs+=int(s!=s1)
        zero_prefix_pairs+=int(h==0)
regrouped=O
for (s,s1,_,__),(pvals,ww) in groups.items():
    p,p1=pvals
    for a,b in product(range(2),repeat=2):
        for h,w in ww.items():
            _,delta=translate_term(h,p,p1,s,s1,a,b)
            regrouped=add(regrouped,scale(delta,w*(-1)**(a+b)))
need(regrouped==direct and direct!=O and full_aggregate!=O)
print(json.dumps(dict(reflected_translated_checks=translated_checks,
    lag_residue_sign_groups=len(groups),opposite_sign_pairs=opposite_sign_pairs,
    zero_prefix_pairs=zero_prefix_pairs),sort_keys=True))
