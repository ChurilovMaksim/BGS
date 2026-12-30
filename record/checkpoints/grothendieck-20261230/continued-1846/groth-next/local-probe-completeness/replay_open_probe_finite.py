#!/usr/bin/env python3
from fractions import Fraction as F
import random, json, sys
if not __debug__:
    raise RuntimeError("fail closed: assertions required")
rng = random.Random(20261230)
n=0
for _ in range(1600):
    u=F(rng.randint(1,100),rng.randint(1,30))
    v=u*F(rng.randint(-99,99),100)
    x=F(rng.randint(-1000,1000),rng.randint(1,50))
    ap,am=u+v,u-v
    assert ap>0 and am>0
    dp,dm=ap*ap+x*x,am*am+x*x
    val=ap/dp+am/dm
    assert val>0
    assert ap*dm+am*dp==2*u*(u*u-v*v+x*x)
    n+=1
m=0
for p in range(1,11):
    for _ in range(100):
        a=[F(rng.randint(0,100),100) for _ in range(p)]
        b=[F(rng.randint(0,100),100) for _ in range(p)]
        import math
        assert abs(math.prod(a)-math.prod(b))<=sum(abs(x-y) for x,y in zip(a,b))
        m+=1
print(json.dumps({"strip_rational_cases":n,"bounded_product_cases":m,"scope":"finite algebra only; no analytic continuation or native limit claimed"},sort_keys=True))
