#!/usr/bin/env python3
"""Independent finite exact arithmetic for FM024–027 / FORMAL003.
No repo verifier imports; no analytic or p-adic theorem proof claimed.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from itertools import combinations,product,permutations
from collections import Counter
from pathlib import Path
from hashlib import sha256
import re,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
def ck(h,label):
    if not h:raise AssertionError(label)
# N=7 characteristic-zero phase histograms modulo Phi7: all elements have
# seven integer coefficients, and vanishing iff all equal.
def phase(r):
    x=[0]*7;x[r%7]=1;return tuple(x)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,k):return tuple(k*x for x in a)
def mul(a,b):return tuple(sum(a[i]*b[(k-i)%7] for i in range(7)) for k in range(7))
def eq(a,b):return len(set(x-y for x,y in zip(a,b)))==1
z=(0,)*7;one=phase(0)
G=[[phase(-(3*x*x-2*x*y+3*y*y)) for y in range(7)] for x in range(7)]
def psum(xs):
    a=z
    for x in xs:a=add(a,x)
    return a
def matmul(A,B):return [[psum(mul(A[i][k],B[k][j]) for k in range(len(A))) for j in range(len(A))] for i in range(len(A))]
T=psum(G[j][j] for j in range(7))
ck(eq(mul(T,T),scale(one,-7)),'Gauss trace square')
cube=matmul(matmul(G,G),G)
ck(all(eq(cube[j][k],scale(T,-7) if j==k else z) for j,k in product(range(7),repeat=2)),'N7 cube')
triples=[(a,b,c) for a,b,c in product(range(8),repeat=3) if a+b+c==7 and a-c==1 and b-c==0]
ck(triples==[(3,2,2)] and sum(j*j for j in triples[0])==17,'exceptional multiplicity')
print('FM024 independent N=7: 49 cyclotomic cubic entries, trace square, multiplicities (3,2,2), dim 17')
# GF(5)[w]/Phi_7, using seven-coordinate cyclotomic representation normalized
# by subtracting last coord (Phi7=0), no stored field table.
def nf(a):
    b=[0]*7
    for i,x in enumerate(a):b[i%7]=(b[i%7]+x)%5
    return tuple((x-b[6])%5 for x in b[:6])
o=nf([1]);z0=nf([]);w=nf([0,1])
def fadd(a,b):return nf([x+y for x,y in zip(a,b)])
def fneg(a):return nf([-x for x in a])
def fsub(a,b):return fadd(a,fneg(b))
def fmul(a,b):
    c=[0]*11
    for i,j in product(range(6),repeat=2):c[i+j]+=a[i]*b[j]
    return nf(c)
def fpow(a,n):
    r=o
    while n:
        if n%2:r=fmul(r,a)
        a=fmul(a,a);n//=2
    return r
def div(a,b):
    ck(b!=z0,'nonzero denominator');return fmul(a,fpow(b,5**6-2))
wp=[fpow(w,j) for j in range(7)]
ck(fpow(w,7)==o and len(set(wp))==7,'w order')
def det(A):
    d=z0;n=len(A)
    for p in permutations(range(n)):
        v=o
        for j in range(n):v=fmul(v,A[j][p[j]])
        if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2:v=fneg(v)
        d=fadd(d,v)
    return d
ns=[]
for k in (1,2,3):
    count=0
    for I,J in product(combinations(range(7),k),repeat=2):
        ck(det([[wp[i*j%7] for j in J] for i in I])!=z0,'nonzero Fourier minor');count+=1
    ns.append(count)
xi=[fsub(wp[j],wp[(-j-1)%7]) for j in range(7)]
ze=[fsub(wp[2*j%7],wp[(-2*j-2)%7]) for j in range(7)]
ck(len(set(xi))==7,'xi distinct')
ratios={div(fsub(ze[k],ze[j]),fsub(xi[j],xi[k])) for j,k in combinations(range(7),2)}
partitions=Counter(tuple(sorted(Counter(fadd(fmul(a,x),b) for x,b in zip(xi,ze)).values(),reverse=True)) for a in ratios)
ck(partitions=={(3,1,1,1,1):3,(2,2,1,1,1):6},'ratio partition')
print('FM024 GF5 Fourier minor counts',ns,'nine seven-point partitions',dict(partitions))
# Exact S order + trace fixed-point formula and square sums.
def imul(A,B):
    a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
S=(3,4,2,3);I=(1,0,0,1)
def mpow(S,k,mod):
    A=I
    while k:
        if k%2:A=tuple(x%mod for x in imul(A,S))
        S=tuple(x%mod for x in imul(S,S));k//=2
    return A
ck(mpow(S,6,5)==I and all(mpow(S,k,5)!=I for k in range(1,6)),'order S mod5')
s6=I
for _ in range(6):s6=imul(s6,S)
B=tuple((a-b)//5 for a,b in zip(s6,I))
ck(B==(3920,5544,2772,3920) and (B[0]*B[3]-B[1]*B[2])%5!=0,'lift factor')
def val(n,p=5):
    k=0
    while n and n%p==0:k+=1;n//=p
    return k
for e in range(1,7):
    n=5**e;R=6*5**(e-1)
    trsum=0;fullsum=0
    for k in range(R):
        a,b,c,d=mpow(S,k,n)
        aa,bb,cc,dd=(a-1)%n,b,c,(d-1)%n
        if k==0:pred=n*n
        elif k%6:pred=1;ck((aa*dd-bb*cc)%5!=0,'nonreturn invertible')
        else:
            h=1+val(k//6);p=5**h
            ck(all(x%p==0 for x in (aa,bb,cc,dd)),'common factor')
            ck(((aa//p)*(dd//p)-(bb//p)*(cc//p))%5!=0,'unit scaled determinant')
            pred=p*p
        trsum+=pred;fullsum+=pred*(49 if k%3==0 else 1)
    ck(trsum==R*n and fullsum==R*(49*n-32),'cat square sums')
print('FM026 exact cat residue factors and multiplicity square sums e=1..6')
# FM025 exact scalar exponent bookkeeping, FM026 counts/disjoint totals.
for s in range(15):
    d=lambda j:5**(j+1)-1
    D=sum(4*5**(s-j-1)*d(j) for j in range(s))
    H=56*(s+1)*5**s-D
    ck(D==(4*s-1)*5**s+1 and H==(52*s+57)*5**s-1,'weighted formula')
    ck(2*H-d(s)-d(s+1)==(104*s+84)*5**s>0,'y gain')
    ck(2*H-2*d(s)-1>0,'z gain')
for e in range(3,17):
    N=7*5**e
    if e%2==0 and e>=4:
        base=24*N//25 + 12*N//625 + (175 if e>=6 else 7)
        ck(base==612*N//625+(175 if e>=6 else 7) and base<=N,'even count')
    elif e%2:
        base=24*N//25+(875 if e>=7 else 35 if e>=5 else 0)
        ck(base<=N,'odd count')
ck(4200+18*7+7==4333 and 105000+324*7+175==107443 and 840+35==875,'special counts')
print('FM025 weighted constants s=0..14; FM026 odd/even counts e=3..16')
# FORMAL003 succession, source-level array declarations/count. Do not call it Lean compilation.
src=(root/'formalization/Bgs/SevenPrimary.lean').read_bytes()
ck(sha256(src).hexdigest()=='6f2be83b437cd9962a0c44b7c1316ad9b13ba402cc2a9b4737da22ee64341acc','current source hash')
old=src.replace(b'namespace Bgs.SevenPrimary',b'namespace SevenPrimary').replace(b'end Bgs.SevenPrimary',b'end SevenPrimary')
ck(sha256(old).hexdigest()=='431e5d111238a962ec2bb994f21d4cb1ac17df250379651aa4e8fcd065604cb4','old hash reconstructed')
entries=re.findall(r'def entry(\d+) : Entry := ⟨#\[([^]]*)\], (\d+), #\[(.*?)\]⟩',src.decode(),re.S)
ck(len(entries)==7 and len(re.findall(r'by native_decide',src.decode()))==22,'Lean finite predicate count')
factorrows=[row for e in entries for row in re.findall(r'⟨#\[([^]]*)\],(\d+)⟩',e[3])]
ck(len(factorrows)==46 and all((len(a.split(','))-1)%42 for a,b in factorrows),'factor coverage and degree exclusion')
ck(pow(5,42,49)==1 and all(pow(5,k,49)!=1 for k in range(1,42)),'ord49(5)')
print('FORMAL003 source succession exactly two namespace replacements; 22 native predicates, 46 factor records, ord49=42')
# Mixed-digit q-Lucas and squared carry factors, test m=7,e=2 truncation.
from math import comb,factorial
m=7;N=m*25;gp=[[o]]
for n in range(1,N):
    row=[o]
    for k in range(1,n):
        row.append(fadd(gp[n-1][k],fmul(wp[(n-k)%7],gp[n-1][k-1])))
    row.append(o);gp.append(row)
def fd(n):
    u=n%m;v=n//m;r=o
    for j in range(1,u+1):
        t=fsub(o,wp[j]);r=fmul(r,fmul(t,t))
    while v:
        r=fmul(r,nf([factorial(v%5)**2]));v//=5
    return r
f=[fd(n) for n in range(N)]
for s in range(N):
    for r in range(s+1):
        d=s-r
        val=gp[s][r]
        scale=comb(s//m,r//m)%5
        pred=fmul(nf([scale]),gp[s%m][r%m]) if r%m<=s%m else z0
        ck(val==pred,'q-Lucas eval')
        if r%m+d%m>=m:carry=True
        else:
            a,b=r//m,d//m;carry=False
            while a or b:
                if a%5+b%5>=5:carry=True;break
                a//=5;b//=5
        ck(fmul(val,val)==(z0 if carry else div(f[s],fmul(f[r],f[d]))),'squared mixed-digit carry formula')
print('FM024 independent q-Lucas and squared mixed-digit factors: 15400 pairs m=7,e=2')
