import json
from fractions import Fraction as F
# Conservative rational lower bound H>1.76, beta>.9999999.
H=F(176,100); beta=F(9999999,10000000); d0=F(42,10); t0=F(21,10)
exponents={
 'chart':-F(49,100)*t0,
 'phase':1-beta*t0,
 'scalar_comparison':-1-F(48,100)*t0,
 'marked_trace':F(1022,1000)-(F(1,2)-F(1,100)/H)*d0,
 'two_marks':-F(1089,1000),
 'third_mark':-F(114,100),
 'quadratic_scalar':-2,
}
loss=F(1,100000)*400/H
if not all(e <= -F(1029,1000) for e in exponents.values()): raise RuntimeError(exponents)
if not (1+max(exponents.values())+loss < -F(2,100)): raise RuntimeError(loss)
if not (1-F(103,100)+loss < -F(2,100)): raise RuntimeError('large E')
if not (1+4+19-F(499,10)<-1): raise RuntimeError('far date')
# Test integer finite wrap counts and max endpoint geometry over arbitrary floor/ceil clocks.
count=0
for L in (10,21,49,100):
 for d in range((42*L+9)//10,100*L+1,max(1,L//4)):
  # endpoints at all extreme possible intervals; exact algebra holds independently of integer sampling
  for E in (0,1,(103*L-1)//100):
   for r in (0,1,(d+E)//2,d,max(0,d+E-1),d+E):
    s=d+E-r
    if min(r,s)<0 or E*100>=103*L: continue
    t=max(r,s)
    if not (10*t>=21*L and 4*t<5*d): raise RuntimeError((L,d,r,s))
    q,u=divmod(t,d)
    if not (q+(u>0)<=2 and (d-u)*q+u*(q+1)==t): raise RuntimeError('wrap')
    count+=1
# Adverse: discard O(d/N) scalar; no strict signed margin remains.
if not (1-1+loss>0): raise RuntimeError('scalar adverse absent')
print(json.dumps({'status':'PASS rational exponent and wrap controls only','exponents':{k:str(v) for k,v in exponents.items()},'loss':str(loss),'wrapping':count,'adverse_scalar':True},sort_keys=True))
