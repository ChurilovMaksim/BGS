from fractions import Fraction
from math import comb,factorial
import sympy as S
from functools import lru_cache
h,u,v,t,s=S.symbols('h u v t s', nonnegative=True)
@lru_cache(None)
def E(l):return u**(l-1)/factorial(l-1)
@lru_cache(None)
def D(l):return S.expand(sum(S.Rational(comb(l,a),factorial(a-1)*factorial(l-a-1))*(v+u)**(a-1)*v**(l-a-1) for a in range(1,l)))
def ip(p,var,lo,hi):
 return S.Poly(S.expand(p),var).integrate().as_expr().subs(var,hi)-S.Poly(S.expand(p),var).integrate().as_expr().subs(var,lo)
@lru_cache(None)
def K(l,j):
 dl,dj=D(l),D(j)
 return S.expand(E(l)*dj.subs(v,h-u)+E(j)*dl.subs(v,h-u)+ip(dl*dj.subs(v,h-u-v),v,0,h-u))
@lru_cache(None)
def inner(l,j,above):
 zero=ip(D(l).subs(u,0)*D(j).subs({v:h-v,u:0}),v,0,h)
 ei=E(l).subs(u,h)*E(j).subs(u,h)
 ki=K(l,j)
 if above:return S.expand(zero+2*ip(u*ki,u,0,1)+2*ip(ki,u,1,h)+2*ei)
 return S.expand(zero+2*ip(u*ki,u,0,h)+2*h*ei)
A=lambda l: ((-1)**l*(1-t)**l-t**l)/l
total=0
for k in range(2,15,2):
 pre=S.Rational(factorial(k-1),2);g=1-S.Rational(7*k,100);f=16*s*s
 low=sum(pre*ip(A(l)*A(k-l),t,0,1)*inner(l,k-l,False) for l in range(1,k))
 high=sum(pre*ip(A(l)*A(k-l),t,0,1)*inner(l,k-l,True) for l in range(1,k))
 low=S.expand(low.subs(h,g*s)); high=S.expand(high.subs(h,g*s)); res=0
 for left,right,sgn in [(S.Rational(5,4),S.Rational(3,2),1),(S.Rational(3,2),S.Rational(7,4),-1)]:
  w=f*(1+4*sgn*(s-S.Rational(3,2)))**2; cut=1/g
  if left<min(right,cut):res+=ip(w*low,s,left,min(right,cut))
  if max(left,cut)<right:res+=ip(w*high,s,max(left,cut),right)
 print(k,res,float(res),flush=True);total+=res
print('total',total,float(total))
