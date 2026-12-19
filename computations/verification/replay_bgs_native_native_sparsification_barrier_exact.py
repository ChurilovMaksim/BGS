"""Exact bare orbit margins for the continued native packet witness."""
from fractions import Fraction as F
def center(x):return x-((x+F(1,2))//1)
def step(a):
    x,y=a
    return center(3*x-4*y),center(-2*x+3*y)
def orbit(a,n):
    out=[]
    for _ in range(n):
        out.append(a);a=step(a)
    if a!=out[0] or len(set(out))!=n:raise RuntimeError('wrong primitive orbit')
    return out
for sign, hidden in ((1,(0,3,5)),(-1,(1,3,6))):
    z2=orbit((center(sign*F(3,4)),center(sign*F(1,8))),2)
    z3=orbit((center(-sign*F(1,7)),center(-sign*F(3,14))),3)
    ports=[F(j-3,7) for j in range(7) if j not in hidden]
    margin=min(F(1,14)-F(1,112)-min(abs(center(z[0]-p)) for p in ports) for z in z2+z3)
    distance=min(abs(center(z2[t%2][0]-z3[t%3][0])) for t in range(6))
    if margin!=F(3,112) or distance!=F(1,28):raise RuntimeError((margin,distance))
    print(f"sign={sign}: both primitive orbits in inner ports, margin {margin}, minimum separation {distance}")
