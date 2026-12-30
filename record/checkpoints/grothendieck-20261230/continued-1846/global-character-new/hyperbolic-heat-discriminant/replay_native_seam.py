from fractions import Fraction as F
import mpmath as m
m.mp.dps=75
h,v=1,0; hs={}
for k in range(1,208):
 h,v=h+2*v,h+v
 if k in [9,23,69,207]: hs[k]=h
eta=F(hs[207],10**80); assert eta<F(86,1000)
be=F(1650797,4000000); assert be<F(413,1000)
A=1+m.sqrt(2); b0=m.log(A)
for d,f in [(9,F(19,20)),(23,F(9,10)),(69,F(3,4))]:
 assert 1-eta**2*d*be-F(1,1000)>f
 assert m.mpf(hs[d])/A**d>m.mpf('.49')
assert F(49,100)**2*(F(19,20)**2+F(9,10)**2+F(3,4)**2)==F(218491,400000)
assert F(218491,400000)-F(1,4)>F(296,1000)
# Actual algebraic ref identity exact by (1-x)^2=4x; floating independent check
x=A**-2
assert abs(x/(1-x)**2-m.mpf('.25'))<m.mpf('1e-70')
# independent Laurent formula and centered probability tails for finite native-style bounded trace circles
cases=0; err=m.mpf(0)
for N in [5,11,21]:
 zroots=[m.exp(2j*m.pi*(j/N+m.mpf('.015')*m.sin(2*m.pi*j/N)/N)) for j in range(N)]
 for b in [m.mpf('.85'),b0,m.mpf('.92')]:
  # compare finite product inner on annulus to convergent log quotient
  r=m.exp(-b)
  for z in [m.mpf('.97'),m.mpf('1.03')*m.exp(1j*.7)]:
   prod=m.fprod((1-r*m.conj(q)/z)/(1-r*q*z) for q in zroots)
   plog=m.exp(sum(r**d*(sum(q**d for q in zroots)*z**d-sum(m.conj(q)**d for q in zroots)*z**(-d))/d for d in range(1,230)))
   err=max(err,abs(prod-plog)); cases+=1
   assert abs(prod-plog)<m.mpf('1e-60')
print('PASS Pell rational lower margin',F(218491,400000)-F(1,4),'Laurent coefficient product cases',cases,'error',m.nstr(err,6))
