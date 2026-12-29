"""Finite shell identities and adversarial truncation controls, not analytical asymptotics."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import json

def main():
    s=Q()
    for n in range(1,257):
        j=n-1
        s += Q(j+1,2**j)
        assert s == 4-Q(n+2,2**(n-1))
        assert s < 4
    controls=0
    for radius in range(1,65):
        # Exact deterministic real Fourier coefficients; no claim about native matrices.
        shells={}
        total=Q()
        for x in range(-radius,radius+1):
            for y in range(-radius,radius+1):
                r=max(abs(x),abs(y))
                if not r: continue
                j=r.bit_length()-1
                amp=Q(1,2**((x*x+y*y)%23+1))
                total+=r*r*amp*amp
                shells[j]=shells.get(j,Q())+amp*amp
        for j,e in shells.items():
            assert 4**j*e <= total
            controls+=1
    print(json.dumps({"status":"PASS","exact_dyadic_sums":256,"weighted_shell_controls":controls,"scope":"finite shell identities only"},sort_keys=True))
if __name__=="__main__":
    main()
