#!/usr/bin/env python3
"""Finite tilted DPP, signed covariance, entire vectors and exact rational endpoint guards;
these finite tests are companions, not a discretization asserted to equal infinite Sine.
"""
from fractions import Fraction as Q
from itertools import combinations
import math,json,numpy as np

def need(ok,why):
 if not ok: raise ArithmeticError(why)

def ex(x,n):
 a=Q(1);ss=a
 for i in range(1,n+1):a*=x/i;ss+=a
 return ss,ss+a*x/(n+1)/(1-x/(n+2))

def guards():
 p=Q(314159,100000);H=Q(41**5,5);R=70000;s=Q(18,5);z=Q(11,2);vu=Q(15,100)
 _,ee=ex(s,30);el,_=ex(Q(15),42);need(ee<Q(366,10) and el>3200000 and (Q(22,7))**2*Q(15,1000)<vu,'ordinary true variance scale and strict exponentials');need(-z*s+vu*(ee-1-s)<-15,'fixed t signed tails')
 u=z/(p*R);b=Q(1655,10**8);g=Q(758,10**8);need(u<1 and 4*u/(p*(2-u*u))+Q(1,1600000)<b,'Cauchy threshold using both tails and buffer');need((4*R)**2/(2*p*p*(H-4*R)**2)<g,'positive squared sine averaged exactly half in a true integer-length window')
 need(b*(1+b)+g<Q(2414,10**8),'two-sided numeric certified probability');joint={}
 for q,desired,sep,d in [(8,Q(8222,10**6),Q(9884,10000),Q(418,10**6)),(4,Q(125188,10**6),Q(5294,10000),Q(8634,10**5)),(3,Q(250134,10**6),Q(2050,10000),Q(181591,10**6))]:
  S=sum(Q(q-i,i*i) for i in range(1,q));D=2*q*b+2*g*S;bound=Q(1,2**(q-1))+D;need(bound<desired and 1-q*d-bound>sep,'finite whole-q-bound');joint[q]=[str(S),str(D),str(1-q*d-bound)]
 return joint

def finite_tilt():
 rng=np.random.default_rng(41337001);nn=tt=0;worst=0
 for n,k in [(5,2),(7,3),(8,5),(9,2)]:
  for trial in range(7):
   V=np.linalg.qr(rng.standard_normal((n,k))+1j*rng.standard_normal((n,k)),mode='reduced')[0];P=V@V.conj().T
   f=rng.uniform(-.7,.85,n);f-=.5*(max(f)+min(f));osc=float(max(f)-min(f));sub=np.array(list(combinations(range(n),k)));probs=np.array([abs(np.linalg.det(V[a]))**2 for a in sub]);vals=np.array([sum(f[a]) for a in sub]);m=probs@vals;v=probs@(vals-m)**2
   need(abs(sum(probs)-1)<1e-12 and v>0,'projection amplitudes/variance');off=np.linalg.norm((np.eye(n)-P)@(f[:,None]*P),'fro')**2;need(abs(off-v)<2e-12,'untitled commutator variance')
   for s in (-4.2,-2.1,-.73,.19,1.3,3.8):
    z=np.exp(s*vals)*probs;Z=z.sum();pr=z/Z;mu=pr@vals;vv=pr@(vals-mu)**2;A=np.exp(.5*s*f)[:,None]*V;G=A.conj().T@A;P1=A@np.linalg.solve(G,A.conj().T);Vdet=np.linalg.det(G);off1=np.linalg.norm((np.eye(n)-P1)@(f[:,None]*P1),'fro')**2;need(abs(Z-Vdet)<3e-12 and abs(off1-vv)<4e-12,'exact statewise partition/moved projection twice differentiated');need(vv<=np.exp(abs(s)*osc)*v+2e-12,'signed variance after subspace change');mx=v/osc**2*(np.exp(abs(s)*osc)-1-abs(s)*osc);lg=np.log(Z)-s*m;need(lg<=mx+2e-12,'centered Poissonian mgf');worst=max(worst,lg/mx);tt+=1
   nn+=len(probs)
 return nn,tt,float(worst)

def finite_windows():
 rng=np.random.default_rng(632114);tests=events=pos=neg=0
 for n,k in [(6,3),(7,3),(8,4),(9,5),(10,4)]:
  for trial in range(9):
   V=np.linalg.qr(rng.standard_normal((n,k))+1j*rng.standard_normal((n,k)),mode='reduced')[0];P=V@V.conj().T;regs=np.array_split(np.arange(n),3);cuts=[set(x.tolist()) for x in regs];observed=[];probs=[]
   # Nonmonotone finite signed-slope classifiers; unlike counts their covariance need not be negative.
   weights=rng.normal(size=n);levels=rng.uniform(.25,1.2,3)
   for sub in combinations(range(n),k):
    pr=abs(np.linalg.det(V[list(sub),:]))**2;sub=set(sub);bits=tuple(int(abs(sum(weights[i] for i in c&sub))<u) for c,u in zip(cuts,levels));observed.append(bits);probs.append(pr)
   a=np.array(observed);pp=np.array(probs);idx=a@(2**np.arange(3));p=np.bincount(idx,weights=pp,minlength=8);m=pp@a;prod=np.array([np.prod([m[i] if z>>i&1 else 1-m[i] for i in range(3)]) for z in range(8)]);nu=0
   for i,j in combinations(range(3),2):
    c=pp@(a[:,i]*a[:,j])-m[i]*m[j];kern=np.linalg.norm(P[np.ix_(regs[i],regs[j])],'fro')**2;need(abs(c)<=kern+2e-12,'add-one covariance allowed both signs');pos+=c>1e-9;neg+=c< -1e-9;nu+=kern
   need(.5*np.abs(p-prod).sum()<=2*nu+3e-12,'whole-vector independent telescope');tests+=1;events+=len(pp)
 need(pos and neg,'negative association does not force negative covariance for threshold colors')
 return tests,events,int(pos),int(neg)
if __name__=='__main__':
 g=guards();n,t,r=finite_tilt();w,e,p,m=finite_windows();print(json.dumps(dict(directed_q_guards=g,enumerated_tilt_configurations=n,positive_and_negative_tilts=t,max_mgf_bound_fraction=r,finite_nonmonotone_window_laws=w,enumerated_window_configurations=e,positive_threshold_covariances=p,negative_threshold_covariances=m,scope='finite projections plus strict numerical budgets'),sort_keys=True))
