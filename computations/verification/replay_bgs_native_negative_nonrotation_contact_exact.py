"""Finite exact shifted two-clock and signed-rotation normalization controls."""
from fractions import Fraction as F
def require(v,label):
    if not v:raise RuntimeError(label)
count=0
for N,d in ((41,24),(97,56),(169,99)):
    mu=F(N,d)
    for h in range(1,20):
        u=F(h,d)
        for m in range(h,45):
            t=(m+mu*h)/N
            require(F(1,d*N*h)*(m+mu*h)==u*t/h**2,'shifted derivative factor')
            if t>=4:
                require(F(m,N)>=4/(1+mu),'physical notch lower bound')
            count+=1
print(f'{count} exact shifted coefficient/physical clock checks')
