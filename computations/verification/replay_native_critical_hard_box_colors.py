"""Finite exact color histogram and rational inequalities; no orbit or asymptotic proof."""
from itertools import permutations
from collections import Counter
from fractions import Fraction as Q
def check(condition, message):
    if not condition:
        raise AssertionError(message)
T=list(permutations(range(5),3))
D=lambda a,b: sum((a[(i-1)%3]-a[(i+1)%3])*b[i] for i in range(3))
hist=Counter(D(a,b)%3 for a in T for b in T)
check(hist=={0:1008,1:1296,2:1296}, "finite exact arithmetic guard")
check(max(abs(D(a,b)) for a in T for b in T)==15, "finite exact arithmetic guard")
check(max(sum((a[i]-a[(i+1)%3])**2 for i in range(3)) for a in T)==26, "finite exact arithmetic guard")
v=Q(1,30000)
variance=52*v+6*v*v
lam=Q(167,500)
pi=Q(22,7)
check(variance<Q(1734,1000000), "finite exact arithmetic guard")
check((2*pi*lam)**2*variance/2<Q(3824,1000000), "finite exact arithmetic guard")
check(3600*(2*pi*lam)**2*variance/2<14, "finite exact arithmetic guard")
check(3600*2*pi*16/Q(30000)<13, "finite exact arithmetic guard")
tail=Q(7,16)*Q(6,260)*Q(2500**3,100**4)*lam/(1-Q(7,400)*lam)
check(tail<Q(11,20), "finite exact arithmetic guard")
print("hist",dict(hist),"max |D|",15,"cycle variance",26,"Taylor",float((2*pi*lam)**2*variance/2),"tail",tail,"~",float(tail))
