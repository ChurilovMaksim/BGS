"""Independent exact check of the signed first-order projection formulas."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

root=Path(__file__).resolve().parent
base=run_path(str(root/'even_pell_return_certificate.py'))
coeff=base['literal_coefficients']()
pell=base['pell']
weights={1:80800,2:200,5:50,6:20200,7:6480000,8:20200,9:50}

def gen_norm(n,r,s):
    by=defaultdict(lambda:[0,0])
    for (a,b),(x,y) in coeff.items():
        for _ in range((2**s)*r):
            aa,bb=a%n,b%n
            parity=(bb*((a-aa)//n)+aa*((b-bb)//n))%2
            z=by[aa,bb]
            z[0]+=x*(-1)**parity
            z[1]+=y*(-1)**parity
            a,b=(3*a+4*b)%(2*n),(2*a+3*b)%(2*n)
    return sum(x*x+y*y for x,y in by.values())

def law(r,s):
    def nu2(k):
        return (k&-k).bit_length()-1
    ans=Q(0)
    for k,w in weights.items():
        if s>=3 and k%2: continue
        e=nu2(k)
        h=1 if s<=e+1 else 2**max(1,s-e-2)
        ans+=Q(r*2**(2*s)*w,h)
    return ans

def expected(r,s):
    begin=[Q('1.650375'),Q('3.32105'),Q('0.1216'),Q('0.4864'),Q('0.9728')]
    z=begin[s-1] if s<=5 else Q('0.0506')*2**s
    return r*z*4000**2

actual_weights=defaultdict(int)
for (a,b),(x,y) in coeff.items():
    if a==0: actual_weights[abs(b)]+=x*x+y*y
if dict(actual_weights)!=weights:
    raise RuntimeError('literal Fourier coefficients')
for r in [7,9,11,31,33,35,203,205]:
    for s in range(1,9):
        n=2**s*pell(r)[0]
        if law(r,s)!=expected(r,s) or gen_norm(n,r,s)!=law(r,s):
            raise RuntimeError(f'projection discrepancy {r=}, {s=}')
    print(f'r={r} exact projection for s=1..8')
