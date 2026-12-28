#!/usr/bin/env python3
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json,argparse
p=argparse.ArgumentParser();p.add_argument('--scalar',required=True,type=Path);p.add_argument('--negative',action='store_true');a=p.parse_args()
def ck(ok,msg):
 if not ok:raise ArithmeticError(msg)
d=json.load(open(a.scalar));orig=d['original'];rows=d['supplemental_grid']
disc=next(x for x in rows if x['R']=='3/2' and x['r']=='43/1000');outer=next(x for x in rows if x['R']=='297/200' and x['r']=='9/200')
ck(disc['pass'] and outer['pass'] and Q(disc['F_disc_upper'])<1 and Q(outer['F_outer_upper'])<1,'actual strict independent contours')
mu=Q('1.8538347952245145');ck(mu<Q(disc['mu_lower']),'safe lower dominant bound')
R=Q(outer['R']);ck(R==Q('1.485') and mu>R,'outer contour')
TV=Q('10672.622');TE=Q('1106.332');ck(Q(d['trace_norm_upper'][0])<TV and Q(d['trace_norm_upper'][1])<TE,'sector-independent nuclear bounds')
s=10**60;root=Q(isqrt(2*s*s),s);lamlo=3+2*root;lamhi=3+2*(root+Q(1,s))
g=mu*mu/(1+root+Q(1,s));ck(g>1,'growth')
def ep(m):return (R**(m-1)*TV+3*Q('1.45')**(m-1)*TV+4*TE)/mu**m
def b(m):
 e=ep(m)
 if e>=1:return None
 C=(1-lamlo**(-m))**2*(1-e)**2/4
 return C*g**m/m,C,e
# As inherited TRACE209 proof: 1-1/lambda^m rises, e(m) falls; g^m/m rises here.
data=[]
for m in range(5,100,2):
 if m%3==0:continue
 res=b(m)
 if res is not None:
  ck(g*m/(m+1)>1,'monotone exponential over m')
  B,C,e=res;data.append({'m':m,'F_over_2m_lower':float(B),'Wrest_over_m_lower':float(2*B-4),'epsilon_upper':float(e),'pass_14000':2*B-4>=14000})
first=data[0]['m'];m0=next(x['m'] for x in data if x['pass_14000']);B,C,e=b(m0)
M=599;BM,CM,em=b(M)
ck(2*B-4>=14000 and g*m0/(m0+1)>1 and CM>Q('.2499'),'correct downstream lower and monotone')
ck(B>28278 and 2*B-4>56553 and g>Q('1.423529'),'safe explicit strengthened historical inequalities')
if a.negative:
 pre=max(m for m in range(5,m0,2) if m%3)
 prior=b(pre)
 ck(prior is not None and 2*prior[0]-4>=14000,'earlier threshold fails strict target')
print(json.dumps({'first_positive_m':first,'first_14000_m':m0,'proved_safe':{'F_over_2m':28278,'Wrest_over_m':56553,'growth':'1.423529','m':m0},'growth_approx':float(g),'m599_C_lower':float(CM),'rows':data[:12]},indent=2))
