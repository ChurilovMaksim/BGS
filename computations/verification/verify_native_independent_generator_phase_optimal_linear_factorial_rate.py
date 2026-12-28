"""Exact joint noise x bin interpolation and linear phase budget controls.
These are finite constituents, not native occupancy or full spectral proofs.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(5253)

# Joint probability over correlated noise and bin/label variables.  Clearing
# the powers in Holder + interpolation gives the following single exact bound:
# (E B G^(k-1))^p <= (E B)^(p-k) (E B^k) (E G^p)^(k-1).
# Counts G and B are intentionally strongly correlated with each other and
# with noise weights (not independent arrays conditioned on the noise).
joint_tests=0
for k in range(2,7):
    for p in (k+1,k+2,2*k+1):
        for trial in range(32):
            n=5+trial%4;m=3+trial%5
            weights=[F(rng.randrange(1,8)) for _ in range(m)]
            weights=[x/sum(weights) for x in weights]
            B=[];G=[]
            for i in range(m):
                b=[rng.randrange(0,4+i) for _ in range(n)]
                g=[3*x+rng.randrange(0,3) for x in b]
                B.append(b);G.append(g)
            avg=lambda f:sum((weights[i]*f(B[i][j],G[i][j])/n for i in range(m) for j in range(n)),F(0))
            b1=avg(lambda b,g:b);bk=avg(lambda b,g:b**k);gp=avg(lambda b,g:g**p);mix=avg(lambda b,g:b*g**(k-1))
            assert mix**p<=b1**(p-k)*bk*gp**(k-1)
            joint_tests+=1

# Exact cyclic nonnegative kernel envelopes on each noise sample; joint Young
# and mixed/diagonal score inequalities with a single common source moment.
Young=bbtests=bgt=0
for n in (3,5,7,9):
    K=[F(1,1+min(j,n-j)**2) for j in range(n)];Ksum=sum(K)
    for p in (3,4,6,9):
        for trial in range(20):
            probs=(F(1,2),F(1,3),F(1,6))
            B=[];G=[]
            for i in range(3):
                b=[rng.randrange(0,5+i) for _ in range(n)];g=[rng.randrange(0,5)+x for x in b]
                B.append(b);G.append(g)
            conv=lambda x:[sum((K[(i-j)%n]*x[j] for j in range(n)),F(0)) for i in range(n)]
            KG=[conv(g) for g in G];KB=[conv(b) for b in B]
            mean=lambda arr:sum((probs[t]*sum(arr[t])/n for t in range(3)),F(0))
            gpow=mean([[x**p for x in row] for row in G]);kgpow=mean([[x**p for x in row] for row in KG])
            b1=mean(B); b2=mean([[x*x for x in row] for row in B]);bs=mean([[x*y for x,y in zip(b,kb)] for b,kb in zip(B,KB)])
            bg=mean([[x*y for x,y in zip(b,kg)] for b,kg in zip(B,KG)])
            assert kgpow<=Ksum**p*gpow;Young+=1
            assert bs<=Ksum*b2;bbtests+=1
            assert bg**p<=b1**(p-2)*b2*kgpow<=b1**(p-2)*b2*Ksum**p*gpow;bgt+=1

# Exact source eligibility/linear exponent, including cap boundary.  Check
# s at critical finite p and when above it, without integer restriction.
threshold=cap=0
for k in range(2,11):
    for p in (F(k)+F(1,3),F(k)+1,F(k)+F(5,2),F(2*k)):
        sc=F(k-1)*(p-1)/(p-k)
        for s in (sc,sc+F(1,3),sc+3):
            D=p*(s+1)-1
            assert s>k-1 and s*k*(p-1)/D>=k-1
            assert s*(p-k)/(p-1)>=k-1
            assert s*(1-k/p)+(k-1)/p>=k-1
            assert F(1)+(k-1)*s/(s-1)<=p
            threshold+=1
    for s in (F(k-1),F(k-1)+F(1,5),F(k+2)):
        assert s>=1 and s*k/(s+1)>=k-1;cap+=1
# Positive two-term budget from old averaged generator plus path error.
phase=0
for b,Lroot,N,s in product((F(0),F(1,4),F(2),F(19,5)),(F(2),F(9),F(23)),(41,1681,68921),(1,2,3,4,6)):
    L=Lroot*Lroot;x=b/Lroot;y=b*b*L/N
    assert x**s+y**s<=(x+y)**s<=2**(s-1)*(x**s+y**s)
    phase+=1
print('exact correlated joint noise/bin Holder controls:',joint_tests)
print('exact joint cyclic kernel Young / bad-bad / bad-good:',Young,bbtests,bgt)
print('exact finite-p threshold / cap / phase positive power budgets:',threshold,cap,phase)
print('PASS: narrow finite linear conditional transfer constituents; no native occupancy estimate.')
