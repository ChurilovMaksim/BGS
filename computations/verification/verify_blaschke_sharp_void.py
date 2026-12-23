from fractions import Fraction as F
from math import factorial
def need(test, what):
    if not test: raise ArithmeticError(what)
Rhi=1-F(1,100)+F(1,2)*F(1,100)**2
P=202; B=4610; s=F(18,10**7); L=F(13,2)
need((1+Rhi)/(1-Rhi) < P, "clock peak")
need(4*P*P*(100+2*P*s*(P-1)**2) < B*B, "phase increment coefficient")
need(B*s/600 < F(1,70000), "Cauchy argument")
need(F(8,3)**23 > 1+70000**2, "exponential majorant")
need(sum(F(7,5)**k/factorial(k) for k in range(6))>4, "log 4 guard")
need(2*F(1,100)*F(7,5)/F(314,100)**2 < F(3,1000), "smoothing bound")
upper=F(3,1000)+(6*P+3*B)*L*s+F(2,3)*25/70000
need(upper<F('.17924')<6*F('.030028'), "void contradiction")
need(s*s==F('3.24e-12'), "square threshold")
print("PASS")
