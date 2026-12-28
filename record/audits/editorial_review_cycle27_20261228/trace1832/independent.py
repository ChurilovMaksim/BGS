"""Independent rational tests, arbitrary witness dates and nonreducing J.
Not a native finite-size computation or a proof of the asymptotic theorem."""
from fractions import Fraction as F
from itertools import product
def req(x):
    if not x: raise RuntimeError("failed check")
def mm(a,b): return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def tr(a):return tuple(zip(*a))
def ident(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def plus(a,b):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def minus(a,b):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def hs(a):return sum(x*x for r in a for x in r)
def rot(n,i,j,m):
    a=[list(r) for r in ident(n)];c=F(m*m-1,m*m+1);s=F(2*m,m*m+1)
    a[i][i]=a[j][j]=c;a[i][j]=-s;a[j][i]=s
    return tuple(map(tuple,a))
def mp(a,h):
    out=ident(len(a))
    for _ in range(h):out=mm(out,a)
    return out
n=4;I=ident(n); passes=0; scenarios=0; nonzero=0
bases=(I,mm(rot(n,0,3,4),rot(n,1,2,6)),mm(rot(n,0,1,3),rot(n,2,3,7)))
weights=(F(1,7),F(2,7),F(4,7))
frame=[(w,tuple((x,) for x in z)) for w,V in zip(weights,bases) for z in tr(V)]
for m,k,r in product((2,5,9),(3,4,11),(1,2,3)):
    q=mm(mm(rot(n,0,2,m),rot(n,1,3,k)),rot(n,0,1,m+1));req(mm(q,tr(q))==I)
    J=tuple(tuple(F(i==j and i<r) for j in range(n)) for i in range(n)); K=minus(I,J)
    P=tuple(tuple(F(i==j and i<min(n,r+1)) for j in range(n)) for i in range(n))
    C=mm(J,mm(q,J)); ell=r-hs(C)
    req(ell==hs(mm(K,mm(q,J)))==hs(mm(K,mm(tr(q),J))))
    req(hs(minus(mm(q,mm(J,tr(q))),J))==2*ell); passes+=3
    for u in(q,tr(q)):
        C=mm(J,mm(u,J)); states=[J]
        for j in range(5):states.append(mm(C,states[-1]))
        defects=[mm(mp(tr(u),i),mm(K,mm(u,states[i-1]))) for i in range(1,6)]
        for j in range(6):
            x=mm(mp(tr(u),j),states[j])
            for d in defects[:j]:x=plus(x,d)
            req(x==J);passes+=1
        for d in defects:req(hs(d)<=ell);passes+=1
        leakage=[[hs(mm(P,mm(mp(u,j),z))) for j in range(6)] for _,z in frame]
        for h,eps,mode in product(range(6),(F(0),F(1,16),F(1,4),F(3,4)),range(3)):
            selected=[]
            for (w,z),ls in zip(frame,leakage):
                choices=[j for j in range(h+1) if ls[j]<=eps]
                if choices:
                    j=(choices[0] if mode==0 else choices[-1] if mode==1 else choices[len(choices)//2]); selected.append((w,z,j))
            mass=sum(w*hs(mm(J,z))/r for w,z,j in selected)
            first=sum(w*hs(mm(tr(states[j]),mm(mp(u,j),z))) for w,z,j in selected)
            req(first<=n*eps);passes+=1
            err=0
            for k,d in enumerate(defects[:h],1):
                b=sum(w*hs(mm(tr(d),z)) for w,z,j in selected if j>=k)
                req(b<=hs(d));err+=b;passes+=1
            req(mass<=2*(first+h*err)/r<=2*eps*n/r+2*h*h*ell/r);passes+=1;scenarios+=1;nonzero+=mass>0
# Exact defective contraction: Schur trace sums despite nonorthogonal eigenvectors.
for a,b,c in product((F(9,10),F(19,20)),(F(1,100),F(1,50)),(F(1,3),F(1,2))):
    A=((a,b,F(0)),(F(0),a,F(0)),(F(0),F(0),c));req(b>0)
    # block norm <= a+b<1 by triangle; eigenvalue a algebraic multiplicity 2, geometric 1
    req(a+b<1 and c<1);passes+=2
    for t in range(1,25):
        At=mp(A,t); req(sum(At[i][i] for i in range(3))==2*a**t+c**t);passes+=1
        req(abs(sum(At[i][i] for i in range(3)))<=2+c**t);passes+=1
# Exact exponent at published floor.
zeta=F(1,10**160);d2=2-F(1,10**244);req(4-(F(1,2)+zeta)*d2<3-F(1,10**161));passes+=1
print(f'PASS: {passes} exact rational checks; {scenarios} witness-date scenarios ({nonzero} nonzero mass), arbitrary selected early/late/middle dates, h=0, both Q directions, unequal positive frame weights, nonnormal defective trace and native exponent. No native spectral values evaluated.')
