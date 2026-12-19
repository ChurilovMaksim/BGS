"""Finite exact buffer locality and short-mask exponent arithmetic."""
from fractions import Fraction as F
def need(test):
    if not test: raise ArithmeticError("short mask buffers")
n=0
for m in range(3,14):
    for bits in range(1,1<<m):
        obs={i for i in range(m) if (bits>>i)&1}
        buf={(i+j)%m for i in obs for j in (-1,1)}-obs
        keep=obs|buf
        hid=set(range(m))-keep
        need(all({(i-1)%m,i,(i+1)%m}<=keep for i in obs))
        need(all(len({(i-1)%m,i,(i+1)%m}&hid)<=1 for i in buf))
        gaps=sum((i in obs) and ((i+1)%m not in obs) for i in range(m))
        need(len(buf)<=2*gaps)
        n+=1
need(F(1,2)-F(45,100)>F(3,100))
need(1-2*F(45,100)-F(3,100)>F(1,2)-F(45,100))
print(f'exact buffer adjacency and gap budgets: {n} nonempty masks')
