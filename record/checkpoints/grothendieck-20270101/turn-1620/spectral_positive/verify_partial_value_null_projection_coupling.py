#!/usr/bin/env python3
import json,math,itertools
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path

def w(m,N):return 16*max(Q(0),1-4*abs(Q(m,N)-Q(3,2)))**2

def mult(A,B,maxk):
 C=defaultdict(Q)
 for (p,a,b),u in A.items():
  for (q,c,d),v in B.items():
   if p+q<=maxk:C[p+q,a+c,b+d]+=u*v
 return {k:v for k,v in C.items() if v}

def reflect(P,p,N):
 out=Q(0)
 for (q,a,b),c in P.items():
  if a+b<=N:out+=c*a*b*w(p+q,N)
  if a+b<N:out+=c*(N-a)*(N-b)*w(p+q+N-a-b,N)
 return out

def rat(M):
 R=defaultdict(Q);R[0,0,0]=Q(1)
 for s in range(1,M+1):
  for j in range(s):
   for a in range(2):
    for b in range(2):R[s,j+a,j+b]+=(-1)**(a+b)
 return R
cases=[]
for N,p in ((4001,6970),(8001,13950),(16001,27900)):
 g=Q(7*N,4)-p;b=N//20;tau=int(g/2);a=N-b-tau
 pos=(a,p-a);neg=(b,p-b);assert len(set(pos+neg))==4 and min(pos+neg)>g
 masks=[]
 for A in itertools.product((0,1),repeat=2):
  x=sum(i*j for i,j in zip(A,pos))
  for B in itertools.product((0,1),repeat=2):
   y=sum(i*j for i,j in zip(B,neg));sg=(-1)**(sum(A)+sum(B));masks.append((sg,x,y))
 assert sum(sg for sg,x,y in masks if x+y<=N)==0
 eta=Q(1,8);s=int((1-eta/8)*g);h=g-s;M=int(g)
 # Chosen finite N for truncation may make h rounding nontrivial; use s near g with classification checked.
 cats={1:[],2:[],3:[]}
 for sg,x,y in masks:
  sl=N-x-y
  if sl<0:continue
  if 0<sl<g:cats[1].append((sg,x,y))
  elif g<sl<2*g:cats[2].append((sg,x,y))
  elif sl>2*g:cats[3].append((sg,x,y))
  else:raise AssertionError((sl,g))
  for delta in (0,1,2):assert sl-delta*s<0 or sl-delta*s>2*h
 imp=sum(sg*x*y for sg,x,y in cats[1])-sum(sg*x*y for sg,x,y in cats[2]);assert imp==a*b>0
 P={(0,x,y):Q(sg) for sg,x,y in masks};R=rat(M)
 Light={(0,0,0):Q(1),(1,0,0):Q(1,5),(1,1,0):Q(-1,5),(1,0,1):Q(-1,5),(1,1,1):Q(1,5)}
 RL=mult(R,Light,M);X={(s,0,0):Q(1),(s,s,0):Q(-1),(s,0,s):Q(-1),(s,s,s):Q(1)}
 actual=reflect(mult(mult(P,X,M),RL,M),p,N)
 bcore=imp-s*sum(sg*(x+y) for sg,x,y in cats[2])+s*s*sum(sg for sg,x,y in cats[3])
 v=sum(sg for sg,x,y in cats[1])-sum(sg for sg,x,y in cats[2])
 expected=bcore*w(p+s,N)+v*sum(q*a1*b1*w(p+s+a0,N) for (a0,a1,b1),q in RL.items() if a0<=h)
 assert actual==expected,(N,actual,expected)
 cases.append({'N':N,'p':p,'g':float(g),'v0':0,'partial_imbalance_over_N2':float(imp/N**2),'actual_tag_response':float(actual),'identity_exact':True})
print(json.dumps(cases))
Path(__file__).with_suffix('.json').write_text(json.dumps({'status':'PASS','cases':cases,'scope':'exact finite marker/reflection and toy light; native source geometry analytic'},indent=2)+'\n')
