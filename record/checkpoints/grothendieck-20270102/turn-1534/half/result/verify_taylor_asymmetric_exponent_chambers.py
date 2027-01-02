import json
from fractions import Fraction as F
H=F('1.76'); eta=F('0.00001'); K=1200
x0=F('1.001'); vexp=1-x0*(1-eta/H)
if not (vexp < -F('.000994') and (K+1)*vexp < -F('1.19')): raise RuntimeError('Taylor tail')
if not F('.5')-F('.01')/H > F('.494'): raise RuntimeError('trace bound')
def early(x): return F('1.98')*max(F(0),1-x)
def mark(D): return max(F(0),min(F('.594'),F('.494')*D-F('1.012')))
def both(D,x): return max(early(x), mark(D) if x>=x0 else F(0))
if not 2*mark(F('3.08')) >= F('1.015'): raise RuntimeError('two marks')
for D,x in [('2.5','.59'),('3','.72')]:
 D=F(D);x=F(x)
 if not both(D,x)+both(D,D-x)>=F('1.015'): raise RuntimeError('asymmetric')
if not (1-F('1.015')+F('.00228')+F('.00003') < -F('.005')): raise RuntimeError('canonical margin')
if not both(F(2),F(1))==0: raise RuntimeError('critical adverse')
counts={'pass':0,'uncovered':0}
for L in (20,50,100):
 for d in range(1,5*L+1):
  for j in (0,1):
   for r in range(1,d+j):
    s=d+j-r
    if max(r,s)>d: raise RuntimeError('unexpected wrap')
    D=F(d,L); x=F(r,L); y=F(s,L)
    z=both(D,x)+both(D,y)
    counts['pass' if z>=F('1.015') else 'uncovered']+=1
    if D>=F('3.08') and min(x,y)>=x0 and z<F('1.015'): raise RuntimeError('coverage')
print(json.dumps({'status':'PASS rational exponent and finite anti-diagonal control only','K':K,'Taylor exponent':str((K+1)*vexp),'two mark saving':str(2*mark(F('3.08'))),'critical adverse':True,'counts':counts},sort_keys=True))
