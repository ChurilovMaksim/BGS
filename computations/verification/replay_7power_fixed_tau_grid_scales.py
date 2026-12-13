"""Finite exact arithmetic behind the nonperturbative rotated-grid scales."""
from fractions import Fraction as Q
def req(b):
    if not b:
        raise ArithmeticError
num=0
for n in range(3,81):
    N=7**n
    L=7**((n-1)//2)
    req(Q(N**3,L**6)==(7**6 if (n-1)%2 else 7**3))
    req(N*18%49==0 and N*30%49==0 and N%49==0)
    req((N*18+N*30+N)//49==N)
    req(Q(30,49)-Q(1,49)==Q(29,49))
    req(Q(30,49)+Q(1,49)==Q(31,49))
    num+=5
# Finite cube differencing identity on low polynomial phases.
for d in range(1,8):
    for x in range(-9,10):
        for h in range(1,9):
            def delta3(g,y):
                return g(y+3*h)-3*g(y+2*h)+3*g(y+h)-g(y)
            p=lambda y:y**d
            req(delta3(p,x+1)-delta3(p,x)==
                delta3(lambda y: (y+1)**d-y**d,x))
            num+=1
print('exact scale, block, and differencing controls',num)
