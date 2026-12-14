"""Exact rational enclosure for the literal length-five quartic coefficient.
No numerical linear solve or transcendental arithmetic is used.
"""
from fractions import Fraction as Q

def atan_bracket(d,terms=20):
    if terms%2 or d<=1: raise ArithmeticError
    s=sum((Q((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(terms)),Q(0))
    return s,s+Q(1,(2*terms+1)*d**(2*terms+1))
def bracket():
    a,b=atan_bracket(5)
    d,e=atan_bracket(239)
    return 16*a-4*e,16*b-4*d

def check():
    lo,hi=bracket()
    tau=Q(1,10**80)
    for image,A0 in ((0,Q(78424,1000)),(2,Q(78376,1000))):
        g0,g1=(6+4*A0*tau*w for w in (lo,hi))
        c0,c1=(Q(8,1000)*w**2*tau for w in (lo,hi))
        def num(g): return (g-2)**4*((g+1)*(g*g-1)**2+2*(g*g-1)+g)
        def den(g): return (g*g-g-1)**4*(g*g+g-1)
        if not (6<g0<g1 and 0<c0<c1): raise ArithmeticError
        L=c0**2*num(g0)/den(g1)
        R=c1**2*num(g1)/den(g0)
        if not Q(476112839907661,10**178)<L<R<Q(476112839907663,10**178):
            raise ArithmeticError((L,R))
        k=10**186
        if not (47611283990766221853106 < k*L < k*R < 47611283990766221853107):
            raise ArithmeticError(("tight bracket", image))
        print("image",image,"certified scaled by 10^186:",int(k*L),int(k*R)+1)
if __name__=="__main__":check()
