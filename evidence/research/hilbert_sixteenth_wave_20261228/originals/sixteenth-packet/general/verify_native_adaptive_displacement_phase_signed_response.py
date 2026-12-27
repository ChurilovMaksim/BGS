"""Exact finite shifted-reference and weighted hard-grid response controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as Q
from random import Random
import json
rng=Random(882169)
def l1(a,b):return sum(abs(a.get(x,0)-b.get(x,0)) for x in set(a)|set(b))
def ch(k,x):return (-1)**sum(a*b for a,b in zip(k,x))
counts={'shifted_fourier':0,'signed_grid':0,'adaptive_mask':0}
for r in [2,3,4]:
    angle=list(product(range(2),repeat=r))
    for _ in range(50):
        w=[rng.randint(0,9) for x in angle]; z=sum(w)
        p={x:Q(a,z) for x,a in zip(angle,w)}
        f={x:p[x]*rng.choice((-1,1)) for x in angle}
        k0=rng.choice(angle); h=sum(f.values())
        sig={x:a*ch(k0,x) for x,a in f.items()}
        ref={x:h*ch(k0,x)/len(angle) for x in angle}
        for s in angle:
            lhs=sum((sig[x]-ref[x])*ch(s,x) for x in angle)
            k=tuple(a^b for a,b in zip(k0,s))
            rhs=Q(0) if s==k0 else sum(f[x]*ch(k,x) for x in angle)
            assert lhs==rhs; counts['shifted_fourier']+=1
# Exact analog of signed table contraction, including adaptive offsets and
# complex-reference-style signed weights (real ±1 subcase).
for _ in range(75):
    M=12;r=2;J=rng.choice([2,3,4,6]);step=M//J
    angle=list(product(range(M),repeat=r))
    w=[rng.randint(0,9) for x in angle]; z=sum(w)
    p={x:Q(a,z) for x,a in zip(angle,w)}
    sig={x:p[x]*rng.choice((-1,1)) for x in angle}
    off=tuple(rng.randrange(M) for j in range(r))
    jit=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
    jp=[Q(6,10),Q(1,10),Q(1,10),Q(1,10),Q(1,10)]
    def bx(x):return tuple(((x[j]-off[j])%M)//step for j in range(r))
    def push(d):
      out={}
      for x,b in d.items():out[bx(x)]=out.get(bx(x),0)+b
      return out
    smp={x:Q(0) for x in angle}; sms=smp.copy(); mismatch=Q(0)
    for x in angle:
      for s,q in zip(jit,jp):
        y=tuple((a+c)%M for a,c in zip(x,s)); smp[y]+=p[x]*q; sms[y]+=sig[x]*q
        if bx(x)!=bx(y):mismatch+=p[x]*q
    a,b=push(sig),push(sms)
    assert l1(a,b)<=2*mismatch
    assert all(abs(sms[x])<=smp[x] for x in angle)
    h=sum(sig.values()); k0=rng.choice([(1,0),(0,1),(1,1)])
    ref={x:Q(h*ch(k0,x),M**r) for x in angle}
    smref={x:Q(0) for x in angle}
    for x in angle:
      for s,q in zip(jit,jp):
        y=tuple((a+c)%M for a,c in zip(x,s));smref[y]+=ref[x]*q
    u=push(ref); v=push(smref)
    assert l1(a,u)<=2*mismatch+l1(sms,smref)+l1(smref,ref)
    test={k:rng.choice([-1,0,1]) for k in set(a)|set(u)}
    assert abs(sum(test[k]*(a.get(k,0)-u.get(k,0)) for k in test))<=l1(a,u)
    counts['signed_grid']+=1;counts['adaptive_mask']+=1
print(json.dumps(counts,sort_keys=True)); print('PASS: exact finite signed-reference algebra and adaptive table contraction only.')
