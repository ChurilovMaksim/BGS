"""Exact independent Laurent-coefficient check; no probability simulation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib

BASE = Path(__file__).resolve().parents[2]
src = BASE / "mathematics/fixed-map/native_full_same_clock_form_factor_from_one_fixed_position_phase_port.md"
sha = "04b92438e586c279d40130370ae14ae0d1e146d247f932d49f2d05fa801cffef"
published = "93579a248edd02fbb37fd87263ba8d8710403b4ff9cb803747bfa802a54bb5ff"
assert hashlib.sha256(src.read_bytes()).hexdigest() in (sha, published)
N = 3
zero = (0, 0, 0)
vec = (1, 2, 2)
O = [[F(int(i == j))-F(2*vec[i]*vec[j],9) for j in range(N)] for i in range(N)]
assert all(sum(O[i][k]*O[j][k] for k in range(N)) == (i==j) for i in range(N) for j in range(N))

def mul(a,b):
    out=defaultdict(F)
    for x,u in a.items():
        for y,v in b.items():
            out[tuple(i+j for i,j in zip(x,y))]+=u*v
    return {k:v for k,v in out.items() if v}
checks=0; carry=0
for h in ((1,1,1),(3,0,2),(0,5,0),(2,0,0),(0,0,0)):
    Y=defaultdict(F); V=W=D=F(0)
    for m,hm in enumerate(h):
        if not hm: continue
        A=[[sum(O[i][k]*((-1)**m if k==1 else 1)*O[j][k] for k in range(N)) for j in range(N)] for i in range(N)]
        b=defaultdict(F)
        for i,j in product(range(N), repeat=2):
            x=tuple(int(k==j)-int(k==i) for k in range(N))
            b[x]+=F(1,N)*A[i][j]
        for k,y in mul(b,b).items(): Y[k]+=hm*y
        V+=F(hm,N**2)*sum(A[i][i] for i in range(N))**2
        W+=F(hm,N)
        D+=F(hm,N**2)*sum(A[i][i]**2 for i in range(N))
    assert Y[zero]==V+W-D
    Y[zero]-=V+W
    power={zero:F(1)}
    for r in range(1,5):
        power=mul(power,Y)
        assert all(max(map(abs,k))<=2*r and sum(k)==0 for k in power)
        val=power.get(zero,0)
        assert sum(v for k,v in power.items() if sum(x*17**i for i,x in enumerate(k))==0)==val
        if sum(v for k,v in power.items() if sum(x*2**i for i,x in enumerate(k))==0)!=val: carry+=1
        checks+=1
assert carry>0
print(f"source={sha}; exact masks=5; moment equalities={checks}; base-2 adverse unequal={carry}; "
      "covariance-diagonal bias retained; true conditional pair limit NOT evaluated")
