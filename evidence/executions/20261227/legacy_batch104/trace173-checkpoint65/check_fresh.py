if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from pathlib import Path
import json
for f in sorted(Path('.').glob('*_*.json')):
    if not f.name.startswith(('fresh_','hardened_')):continue
    a=json.loads(f.read_text()); sub=a['subcases']; assert [r['a'] for r in sub]==list(range(4))
    assert all(r['valid'] for r in sub)
    rho=max(F(r['rho']) for r in sub)+F(1,10**7)
    C=sum(F(r['C']) for r in sub)*F(1000001,1000000)
    assert rho<F(99982,100000) and C<F(143,10)*10**6
    # upward exact decimal ceilings for bounds, never nearest rounding
    def ceil_scaled(a,k):
        b=a*k; return -(-b.numerator//b.denominator)
    p=ceil_scaled(rho,10**12);c=ceil_scaled(C,100)
    print(f.name,'rho <=',f'{p//10**12}.{p%10**12:012d}', 'C <=',f'{c//100}.{c%100:02d}')
