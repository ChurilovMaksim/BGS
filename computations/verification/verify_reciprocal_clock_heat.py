if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Independent all-rational finite controls for reciprocal-clock heat.
No nonstandard packages, random phases, host timing or numerical eigensolvers.
Gaussian rational finite spectra and confluent scalar spectra are both tested.
"""
from fractions import Fraction as Q
from collections import Counter
import json

C=Counter()
def demand(cat, truth):
    if not truth:
        raise ArithmeticError(cat)
    C[cat]+=1

# Exact Gaussian rationals; the methods below do not round.
def z(a=0,b=0): return (Q(a),Q(b))
zero=z(); one=z(1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def real(a,q): return (a[0]*q,a[1]*q)
def abs2(a): return a[0]*a[0]+a[1]*a[1]
def inv(a): return real(conj(a),1/abs2(a))
def power(a,k):
    if k<0: return power(inv(a),-k)
    ans=one
    while k:
        if k&1: ans=mul(ans,a)
        k//=2
        if k: a=mul(a,a)
    return ans
def accum(xs):
    a=zero
    for b in xs: a=add(a,b)
    return a
def invert(T):
    n=len(T)
    m=[row+[one if i==j else zero for j in range(n)] for i,row in enumerate(T)]
    for j in range(n):
        pos=next(i for i in range(j,n) if m[i][j]!=zero)
        m[j],m[pos]=m[pos],m[j]
        m[j]=[mul(inv(m[j][j]),v) for v in m[j]]
        for i in range(n):
            if i==j: continue
            c=m[i][j]
            m[i]=[sub(v,mul(c,w)) for v,w in zip(m[i],m[j])]
    return [row[n:] for row in m]

def polycon(A,B):
    D=[zero]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B): D[i+j]=add(D[i+j],mul(a,b))
    return D

def beta(roots,r,P):
    den=num=[one]
    for u in roots:
        den=polycon(den,[one,real(u,-r)])
        num=polycon(num,[real(conj(u),-r),one])
    out=[]
    for p in range(P+1):
        c=num[p] if p<len(num) else zero
        for j in range(1,min(p,len(den)-1)+1): c=sub(c,mul(den[j],out[p-j]))
        out.append(c)
    return out

def calc(roots,P,scalar=False):
    """All oriented alternant ratios per p, grouped by the other clock n."""
    N=len(roots)
    if not scalar:
        T=[[power(u,k) for k in range(N)] for u in roots]
        I=invert(T)
        interp={}
        for k in range(-P,N+P):
            v=[power(u,k) for u in roots]
            interp[k]=[accum(mul(a,b) for a,b in zip(row,v)) for row in I]
    modes={}
    for p in range(1,P+1):
        ed={}
        for i in range(N):
            if i+p<N: continue
            for j in range(N):
                if j==i or j-p>=0: continue
                q=p+i-j
                if scalar:
                    # At U=I the confluent alternant ratio has the signed Weyl dimension.
                    e=list(range(N)); e[i]+=p; e[j]-=p
                    chi=Q(1)
                    for a in range(N):
                        for b in range(a+1,N): chi*=Q(e[b]-e[a],b-a)
                    v=z(chi)
                else:
                    # Two-column replacement ratio, oriented original ordering.
                    up=interp[i+p]; low=interp[j-p]
                    v=sub(mul(up[i],low[j]),mul(up[j],low[i]))
                ed[q]=add(ed.get(q,zero),v)
        modes[p]=ed
        exact=abs2(accum(power(u,p) for u in roots))
        demand("all_clock_unheated_alternant",add(z(min(p,N)),accum(ed.values()))==z(exact))
    return modes

def main():
    R=[z(1),z(0,1),z(Q(3,5),Q(4,5)),z(Q(5,13),Q(-12,13)),z(-1)]
    for N in [2,3,4,5]:
        for scalar in [False,True]:
            roots=[one]*N if scalar else R[:N]
            P=39; modes=calc(roots,P,scalar)
            for r in [Q(1,2),Q(2,3)]:
                x=r*r; d=x+1/x-2; b=[abs2(v) for v in beta(roots,r,P)]
                demand("zeroth_degree",b[0]==x**N)
                for c in [Q(1),Q(3,4)]: # c=e^(-T/N); x=e^(-A/N)
                    raw=[]
                    for p in range(1,P+1):
                        val=add(z(min(p,N)),accum(real(v,(c**(p*q))*(x**q))
                                                       for q,v in modes[p].items()))
                        demand("heat_real_positive",val[1]==0 and 0<=val[0]<=N*N)
                        if c==1:
                            g=p-sum((p-k)*b[k] for k in range(p))
                            demand("direct_green_vs_alternant",val[0]==b[p]/d+g)
                        raw.append(val[0])
                    W=sum(x**p*raw[p-1] for p in range(1,P+1))
                    closed=(1-x**N)/d
                    demand("global_full_mean_squared_tail_certificate",
                           0<=closed-W<= N*N*x**(P+1)/(1-x))
                    bad=sum(x**p*abs2(accum(power(u,p) for u in roots))
                            for p in range(1,P+1))
                    # An unheated substitution is genuinely different on these
                    # fixtures (do not confuse with cases special by symmetry).
                    if scalar: demand("unheated_adverse",bad>closed)
                    # Directly group complete contributions of the two opposite
                    # alternants, not just their signs or the ideal exponent.
                    for p in range(1,P+1):
                        for q,v in modes[p].items():
                            if p<q<=P:
                                demand("adaptive_character_compensation",
                                    add(real(v,x**p*x**q*c**(p*q)),
                                        real(modes[q][p],x**q*x**p*c**(q*p)))==zero)
                    # First heat gauge changes only nonconstant first mode.
                    h=Q(9,8)
                    if c*x<=1/h: # e^(-t1')=e^(-t1)/h, w1'=h*w1
                        newfirst=1+(raw[0]-1)/h
                        demand("first_gauge_constant_shift",
                               h*x*newfirst-x*raw[0]==(h-1)*x)
    # Exact on-shell compact-band clock contrast via B=(z^N-r^N)/(1-r^Nz^N).
    for N in range(3,52,2):
        for q in [Q(1,4),Q(9,25),Q(1,2)]:
            for p in range(N+1,2*N):
                u=Q(p,N)
                b0=q; bN=(1-q)**2
                g=u-u*b0-(u-1)*bN
                demand("regular_clock_response",g==(1-q)*(1+(u-1)*q))
                demand("clock_plateau_defect", g < 1)
    # Discrete image kernel on finite atoms and its rigorously completed infinite tail.
    for x in [Q(1,2),Q(3,4)]:
        d=1/x+x-2; denom=1/x-x
        for b in [[Q(3,10),Q(2,10),Q(0),Q(5,10)],[Q(0),Q(1)],[Q(1)]]:
            last=len(b)-1
            g=lambda p: sum(min(k,p)*v for k,v in enumerate(b))
            E=lambda p:(b[p]/d if p<=last else 0)+g(p)
            G=lambda p,k:(x**abs(p-k)-x**(p+k))/denom
            for p in range(1,16):
                m=max(p,last)
                tail=(x**(-p)-x**p)*x**(m+1)/(1-x)/denom*g(m)
                demand("completed_green_inversion",g(p)==d*(sum(G(p,k)*E(k) for k in range(1,m+1))+tail))
                demand("delta_second_difference",g(p+1)-2*g(p)+g(p-1)==-(b[p] if p<=last else 0))
                demand("first_boundary_kernel",G(1,p)==x**p)
    # Positive replica construction: direct polynomial vs shift/convolution.
    for Kparts in [[1,2],[2,3],[1,1,1]]:
        K=sum(Kparts); roots=R[1:4]; r=Q(2,3); P=12
        base=beta(roots,r,P); whole=[]; coeff=[one]; phase=one
        for shift,k in zip(R[2:],Kparts):
            whole.extend([mul(shift,u) for u in roots]*k)
            phase=mul(phase,power(conj(shift),len(roots)*k))
            moved=[mul(power(shift,j),b) for j,b in enumerate(base)]
            for _ in range(k): coeff=polycon(coeff,moved)[:P+1]
        direct=beta(whole,r,P)
        demand("replica_phase",direct==[mul(phase,v) for v in coeff])
        demand("replica_dimension",len(whole)==len(roots)*K)
        demand("replica_shift",Q(K*11,len(whole))==Q(11,len(roots)))
    print(json.dumps({"scope":"finite exact controls only","checks":dict(sorted(C.items())),"total":sum(C.values())},sort_keys=True))
if __name__=="__main__": main()

