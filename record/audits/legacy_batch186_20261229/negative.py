from fractions import Fraction as F
from collections import Counter
from itertools import product,permutations
import sys
def demand(v):
    if not v:raise ArithmeticError('adverse mutant rejected: '+sys.argv[1])
m=sys.argv[1]
if m=='full_sign_false':
    # Two distinct patterns, equal sign constraint halves orbit.
    a=list(permutations(range(3)))
    par=lambda p:sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2
    demand(sum(par(p)==par(q) for p,q in product(a,repeat=2))==len(a)**2)
elif m=='omit_seam':
    # b0=h-1, eps=1 crosses into next high coordinate.
    demand((2+3*1+1)%9==(0+3*1)%9)
elif m=='no_binary':
    N,K,h=15,5,3
    vals=[h*u for u in range(K)]
    demand(len({(4*a%N,(3*a+b)%N) for a,b in product(vals,repeat=2)})==N*N)
elif m=='rotation_uniform_stretch':
    # Direction (q,p)=(1,2) changes sector under reciprocal stretch.
    q,p,t=F(1),F(2),F(2)
    demand((abs(p)<=abs(q))==(abs(p/t)<=abs(t*q)))
elif m=='one_anchor':
    demand(1*0-0*2!=0)
elif m=='uncentered_alias':
    N,w,k=41,41,-1
    demand(2*abs(w+N*k)>=N*abs(k))
elif m=='omit_complement':
    # invariant scalar has zero loss, prohibited norm gap on entire zero block.
    demand(F(1)<=1-F(1,100))
else:raise ValueError(m)
