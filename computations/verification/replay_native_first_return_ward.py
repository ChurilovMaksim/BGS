"""Finite exact replay for the first-return Ward identities."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

def require(test, label):
    if not test:
        raise ArithmeticError(label)

def integer_power_trace_coefficients(A,m):
    n=len(A)
    out=defaultdict(int)
    for path in product(range(n),repeat=m):
        w=1
        counts=[0]*n
        for a,b in zip(path, path[1:]+path[:1]):
            w*=A[a][b]
            counts[a]+=1
        out[tuple(counts)]+=w
    return out

def householder_rows(v,perm):
    d=sum(x*x for x in v)
    n=len(v)
    A=[[d*(perm[i]==j)-2*v[perm[i]]*v[j] for j in range(n)] for i in range(n)]
    require(all(sum(A[i][k]*A[j][k] for k in range(n))==d*d*(i==j)
                for i in range(n) for j in range(n)),"unitarity")
    return A,d

def first_return(A,j,m):
    v=[int(k==j) for k in range(len(A))]
    for _ in range(m-1):
        nv=[sum(a*b for a,b in zip(row,v)) for row in A]
        nv[j]=0
        v=nv
    return sum(a*b for a,b in zip(A[j],v))

def convolution(a,b,m):
    out=[0]*(m+1)
    for i,x in enumerate(a):
        if x:
            for j in range(m+1-i):
                out[i+j]+=x*b[j]
    return out

def polynomial_ward_factors(c, F, m, d, n):
    # Wedge variance and its Euler derivatives are evaluated exactly.
    x=Q(3,4)
    y=Q(1)+Q(1,32)
    G=defaultdict(int)
    for occ,t in c.items():
        G[sum(a==1 for a in occ)]+=t
    f=defaultdict(int)
    for e,val in F.items():
        f[sum(map(abs,e)),sum(abs(a)==1 for a in e)]+=val
    g={(2*m,q):v for q,v in enumerate(convolution(
        [G[j] for j in range(2*m+1)], [G[j] for j in range(2*m+1)], 2*m))}
    rhs=x**(2*m)*sum(v*y**q for q,v in G.items())**2
    require(rhs==sum(v*x**a*y**b for (a,b),v in g.items()),"holomorphic mean square")
    var=sum(v*x**a*y**b for (a,b),v in f.items())-rhs
    require(0<=var*n<=4*m*m*d**(2*m),"positive real-wedge variance")
    require(sum(f.values())==sum(g.values()),"zero variance at pin")
    for r in range(1,5):
        euler=lambda z: sum((a-b)**r*v for (a,b),v in z.items())
        observed=sum((sum(abs(a) for a in e if abs(a)>=2))**r*v for e,v in F.items())
        require(euler(f)==observed,"exact higher D moment")
        expected=sum((2*m-i-j)**r*v*w for i,v in G.items() for j,w in G.items())
        require(euler(g)==expected,"higher Euler deterministic term")

def signed_probes():
    checks=0
    for r in range(2,9):
        b=Q(1,8*r)
        x=[b*i/(r+1) for i in range(1,r+1)]
        weights=[]
        for i,xi in enumerate(x):
            w=1/xi
            for j,xj in enumerate(x):
                if i!=j:
                    w*=(1-xj)/(xi-xj)
            weights.append(w)
        require(all(sum(s*t**j for s,t in zip(weights,x))==1
                    for j in range(1,r+1)),"analytically solved moment packet")
        require(sum(max(s,0) for s in weights)>=Q(1,2)/b**r,"positive variation")
        require(sum(max(-s,0) for s in weights)>=Q(1,2)/b**r,"negative variation")
        for mask in range(1<<r):
            removed=sum(abs(w) for i,w in enumerate(weights) if mask>>i&1)
            if removed<=Q(1,4)/b**r:
                kept=[w for i,w in enumerate(weights) if not(mask>>i&1)]
                require(sum(p*q<0 for p,q in zip(kept,kept[1:]))>=r-1,
                        "robust ordered alternation")
        checks+=1
    print("rational separated-moment packets:",checks)

def triangular_controls():
    count=0
    for x in (Q(1,2),Q(7,8),Q(63,64),Q(255,256)):
        s=1-x
        for direction in (-1,1):
            t=s/256
            y=1+direction*t
            for h in (1,2,7,17,63):
                q=lambda k:max(0,min(k,2*h-k))
                a=lambda k:x**k*(y**q(k)-1) if 0<k<2*h else Q(0)
                require(sum(abs(a(k)) for k in range(2*h))<=16*t/s**2,"triangular l1")
                require(sum(abs(a(k+2)-2*a(k+1)+a(k)) for k in range(-1,2*h+1))
                        <=49*t,"triangular second-difference l1")
                for c in (1, Q(0), -1):
                    # powers of unit roots using their real part alone
                    if c==0:
                        mult=lambda k:(1,0,-1,0)[k%4]
                    else:
                        mult=lambda k:c**k
                    den=1-2*x*c+x*x
                    density=(1-x*x)/den+2*sum(a(k)*mult(k) for k in range(1,2*h))
                    require(density>0,"positive law at quadrantal phases")
                count+=1
    print("rational triangular harmonic controls:", count)

def main():
    checks=0
    for v,perm in [([1,2,-1,3],[2,0,3,1]),([-3,2,1,-1],[0,2,3,1]),([2,-1,3],[1,2,0])]:
        A,d=householder_rows(v,perm)
        n=len(A)
        b=[[Q(first_return(A,j,m),d**m) for m in range(1,13)] for j in range(n)]
        require(all(sum(a*a for a in b_j)<=1 for b_j in b),"first-return energy")
        require(sum((sum(col)/n)**2 for col in zip(*b))<=1,"averaged energy")
        for m in range(1,7):
            c=integer_power_trace_coefficients(A,m)
            T=sum(c.values())
            F=defaultdict(int)
            for x,tx in c.items():
                for y,ty in c.items():
                    F[tuple(a-b0 for a,b0 in zip(x,y))]+=tx*ty
            polynomial_ward_factors(c,F,m,d,n)
            weighted_l1=sum(sum(map(abs,e))*x for e,x in F.items())
            weighted_unit=sum(sum(abs(a)==1 for a in e)*x for e,x in F.items())
            energies=[]
            adj=0
            first=[]
            sharp=0
            for j in range(n):
                t=[sum(coef for x,coef in c.items() if x[j]==r) for r in range(m+1)]
                energy=sum(sum(t[s+1:])**2 for s in range(m))
                require(t[1]==m*first_return(A,j,m),"literal first-return coefficient")
                R=[0]+[first_return(A,j,jj) for jj in range(1,m+1)]
                pow_R=[1]+[0]*m
                for a in range(1,m+1):
                    pow_R=convolution(pow_R,R,m)
                    require(a*t[a]==m*pow_R[m],"first-return occupation power")
                tails=[sum(t[s+1:]) for s in range(m)]
                integral_cos=sum(tails[k]*tails[k+1] for k in range(m-1))
                integral_cos2=Q(sum(a*a for a in tails)+sum(tails[k]*tails[k+2] for k in range(m-2)),2)
                rem=-2*(sum(a*a for a in tails)+2*integral_cos-2*integral_cos2)
                require(abs(rem)<=6*sum(a*a for a in tails),"sharp quadratic envelope")
                sharp+=rem
                require(0<=energy<=m*m*d**(2*m),"rank-one energy bound")
                energies.append(energy)
                adj+=sum(t[k]*t[k+1] for k in range(m))
                first.append(t[1])
            require(weighted_l1==2*m*T*T-2*sum(energies),"weighted l1 Ward identity")
            require(weighted_unit==2*adj,"unit-count Ward identity")
            require(abs(weighted_unit-2*T*sum(first))<=12*sum(energies),"unit-only cyclic tail bound")
            require(weighted_l1-weighted_unit-2*m*T*T+2*T*sum(first)==sharp,"combined identity")
            checks+=1
    print("first-return Ward exact loop configurations:", checks)
    signed_probes()
    triangular_controls()
if __name__=="__main__":
    main()
