#!/usr/bin/env python3
"""Exact rational common-isometry and genuinely sequential Lüders test.
Small finite unitary model, NOT numerical evidence for physical asymptotics."""
from fractions import Fraction as Q
import hashlib,itertools,json
from pathlib import Path
Z=(Q(0),Q(0));O=(Q(1),Q(0));I=(Q(0),Q(1))
def need(c,m):
    if not c:raise ArithmeticError(m)
def ad(z,w):return z[0]+w[0],z[1]+w[1]
def neg(z):return -z[0],-z[1]
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def conj(z):return z[0],-z[1]
def az(x):return Q(x),Q(0)
def sm(seq):
    a=Z
    for z in seq:a=ad(a,z)
    return a
def mm(A,B):return [[sm(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def mplus(A,B):return [[ad(z,w) for z,w in zip(x,y)] for x,y in zip(A,B)]
def mneg(A):return [[neg(z) for z in x] for x in A]
def ms(A,B):return mplus(A,mneg(B))
def star(A):return [[conj(z) for z in c] for c in zip(*A)]
def diag(v):return [[z if j==i else Z for j in range(len(v))] for i,z in enumerate(v)]
def fsq(A):return sum(u*u+v*v for r in A for u,v in r)
def phase(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
def scale(A,z):return [[mul(z,w) for w in x] for x in A]
def main():
    eye=diag([O,O]);U=phase(Q(1,100))
    U=[[az(U[0]),az(-U[1])],[az(U[1]),az(U[0])]]
    V=[[az(Q(3,5)),Z],[Z,az(Q(3,5))],[az(Q(4,5)),Z],[Z,az(Q(4,5))]]
    need(mm(star(V),V)==eye and mm(star(U),U)==eye,'exact isometries')
    s=[(Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13))]
    E=diag([mul(z,z) for z in s])
    need(mm(star(E),E)==eye,'exact physical-model unitary (toy)')
    psi=[[az(Q(3,5))],[az(Q(4,5))]]
    dt=[];upp=Q(0); tmax=4; upow=eye;WW=[]
    for j in range(tmax):
        w=mm(star(upow),mm(E,upow));WW.append(w)
        half=[mul(s[r%2],phase(Q((r%3)-1,70+j))) for r in range(4)]
        M=diag([mul(z,z) for z in half]);q=mm(star(V),mm(M,V));d=ms(mm(V,w),mm(M,V))
        need(mm(star(d),d)==ms(ms(scale(eye,az(2)),mm(star(w),q)),mm(star(q),w)),'exact dilation square')
        KK=[];classp=[]
        for a in range(2):
            K=mm(star(upow),mm(diag([az(abs(z[a])) for z in s]),upow))
            C=diag([az(abs(z[a])) for z in half])
            KK.append(K);classp.append([z[a]*z[a] for z in half])
            upp+=fsq(ms(mm(V,K),mm(C,V)))
        need(mplus(mm(star(KK[0]),KK[0]),mm(star(KK[1]),KK[1]))==eye,'measurement completeness')
        dt.append((KK,classp));upow=mm(U,upow)
    need(mm(WW[0],WW[1])!=mm(WW[1],WW[0]),'actual sequence noncommuting')
    weights=[x[0][0]**2+x[0][1]**2 for x in mm(V,psi)]
    true=[];classical=[]
    for seq in itertools.product(range(2),repeat=tmax):
        out=psi;c=weights[:]
        for j,a in enumerate(seq):
            kk,pp=dt[j];out=mm(kk[a],out);c=[x*y for x,y in zip(c,pp[a])]
        true.append(fsq(out));classical.append(sum(c))
    tv=sum(abs(x-y) for x,y in zip(true,classical))/2
    need(sum(true)==sum(classical)==1 and 0<tv and tv*tv<tmax*upp,'full history TV and telescoping budget')
    checks=0
    for n in range(2,106):
        mass=1+2*sum((Q(i,n)**2 for i in range(1,n)),Q(0))
        need(mass==Q(2*n*n+1,3*n),'Jackson kernel exact normalization');checks+=1
    print(json.dumps(dict(status='PASS',unitary_clock_count=tmax,complete_record_count=len(true),
          exact_dilation_squares_checked=tmax,Jackson_exact_mass_checks=checks,
          total_variation=str(tv),square_upper_bound=str(tmax*upp),
          scope='Exact noncommuting toy instrument only; actual torus Egorov, Gibbs and asymptotic statements not established by this finite test.',
          self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))
if __name__=='__main__':main()
