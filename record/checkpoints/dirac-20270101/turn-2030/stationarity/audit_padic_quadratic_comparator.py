if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from math import gcd,isqrt, floor, log, pi
from cmath import exp
import hashlib, pathlib, json, decimal
p=pathlib.Path(__file__).parent
src=p/'../early_kac/packet/padic_quadratic_unit_density_but_divergent_broad_commutator.md'
H='c647c1a502e50bf4c3695e243ab3fe167f813a57553653b9832fa171219e0088'
assert hashlib.sha256(src.read_bytes()).hexdigest()==H
D=decimal.Decimal; decimal.getcontext().prec=220
counts=Counter(); errs={}
def val(x,q):
    if not x:return None
    a=0
    while x%q==0:
        a+=1;x//=q
    return a

def mult(x,q,n):
    if x==0:return q**(n//2)
    t=val(x,q)
    return 2*q**(t//2) if t%2==0 and pow(x//q**t,(q-1)//2,q)==1 else 0
for q,nmax in ((3,8),(5,5),(7,4),(11,3),(41,2)):
 for n in range(1,nmax+1):
    N=q**n
    r=Counter(i*i%N for i in range(N))
    assert sum(r.values())==N
    for x in range(N):
        assert r[x]==mult(x,q,n); counts['exact_root_multiplicity']+=1
    for Hh in sorted(set([1, N//11,N//3,N//2,N-1,N])):
        if Hh<1:continue
        g=sum(gcd(m,N) for m in range(1,Hh+1))
        s=Hh+sum((q-1)*q**(j-1)*(Hh//q**j) for j in range(1,n+1))
        assert g==s; counts['exact_early_gcd_sum']+=1
    if N<400:
        for m in range(1,min(2*N,30)):
            G=sum(exp(2j*pi*(m*i*i%N)/N) for i in range(N))
            v=abs(G)**2/N
            e=abs(v-gcd(m,N)); assert e<1e-8
            errs['direct_gauss_norm']=max(errs.get('direct_gauss_norm',0),e)
            counts['direct_gauss_norm']+=1
            for k in (-6,0,1,7):
                G=sum(exp(2j*pi*((m*i*i+k*i)%N)/N) for i in range(N))
                assert abs(G)**2/N <=gcd(m,N)+1e-8
                counts['completed_Gauss_entry_bound']+=1
# Stable Abel evaluation from expm1 in Decimal, including far-tail underflow-safe interpretation.
for q in (3,5,41):
 for n in (10,20,40,100):
    N=D(q)**n
    for a in map(D,('.01','.2','1','5')):
        b=a*N;s=(1+b*b).sqrt(); beta=((s+1)/(s-1)).ln()
        A=1/(N*(beta.exp()-1))
        for j in range(1,n+1):
            u=D(q)**j;x=beta*u
            if x>400: continue
            A+=(1-D(1)/q)*u/(N*(x.exp()-1))
        limiting=a*(1-D(1)/q)/2
        L=0
        while beta*N/(D(q)**L)>D('.03'):L+=1
        c=(1-D(1)/q)/(N*beta)
        lower=max(0,n-L)*c*(1-beta*N/(D(q)**L))
        upper=n*c+1/(N*beta)
        assert lower<=A<=upper
        if n==100:assert abs(A/n/limiting-1)<D('.12')
        counts['arbitrary_precision_Abel_scaling']+=1
# Independent exact truncation of the stationary p-adic expectation and divergence.
from fractions import Fraction as F
for q in (3,5,7,41):
 for J in range(1,20):
    weights=[F(q-1,2*q*q**(2*j)) for j in range(J)]
    assert sum(w*(2*q**j) for j,w in enumerate(weights))==1-F(1,q**J)
    assert sum(w*(2*q**j)**2 for j,w in enumerate(weights))==F(2*(q-1),q)*J
    counts['exact_padic_intensity_second_moment']+=1
print(json.dumps({'status':'PASS','source':H,'counts':dict(counts),'max_errors':errs},sort_keys=True));
(p/'audit_padic_quadratic_comparator.json').write_text(json.dumps({'status':'PASS','source':H,'counts':dict(counts),'max_errors':errs},sort_keys=True)+'\n')
