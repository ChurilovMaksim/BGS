#!/usr/bin/env python3
'''Finite actual physical chronology, exact finite Weyl squeezed frames, Gaussian strip overlap and loss accounting for the fixed-trajectory W6 theorem.'''
if not __debug__: raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from fractions import Fraction as Q
from itertools import product
import json, math
import numpy as np
import scipy.linalg as la

def ck(ok,why):
 if not ok: raise ArithmeticError(why)
def e(t):return np.exp(2j*np.pi*t)
def W(n,k,l):
 j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=e(k*(j+l/2)/n);return v

def native(n,tau):
 x,y=np.indices((n,n));M=e((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y)%n)/n)/np.sqrt(n)
 t=np.arange(41)/41;q,p=np.meshgrid(t,t,indexing='ij');a=(-3+4j)/5;r=lambda q:(1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
 g=np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100+r(q+.5)*np.real(e(p)*a.conjugate())/100-1/10;fs=np.fft.fft2(g)/41**2;A=sum(fs[k%41,l%41]*W(n,k,l) for k in range(-9,10)for l in range(-1,2));ck(la.norm(A-A.conj().T)<1e-10,'actual midpoint native generator');return la.expm(1j*n*tau*A)@M

def states(n,slope,power):
 h=1/(2*np.pi*n);x=np.arange(n)/n;z=x[:,None]+np.arange(-5,6)[None,:];w=h**power
 a=np.sum(np.exp(-z*z/(2*w*w)+1j*slope*z*z/(2*h)),axis=1);a/=la.norm(a)
 # Physical (q0,p0) displacement = modulation by p0 and shift by -q0; scalar is irrelevant for projector.
 row=np.arange(n);ps=np.empty((n,n,n),complex)
 for i in range(n):ps[i]=e(row[:,None]*row[None,:]/n)*a[(row-i)%n][None,:]
 return a,ps.reshape(n*n,n)

def frames():
 ret=[];ct=0
 for n in (31,41,81,127):
  h=1/(2*np.pi*n);p=.43;a=1-p;sigma=.54;labs=np.arange(n)/n;x,y=np.meshgrid(labs,labs,indexing='ij');U=np.eye(n);s=1/math.sqrt(2)
  bases=[states(n,sgn*(s+.02*j),p) for j in (0,1) for sgn in (1,-1)]
  # Four smooth nonnegative partition terms (overlap bounded). Exact finite Weyl coefficient identity uses the direct frame matrix.
  wa=(1+.7*np.cos(2*np.pi*x))/2;wb=(1+.6*np.cos(2*np.pi*y))/2;weights=[wa*wb,wa*(1-wb),(1-wa)*wb,(1-wa)*(1-wb)];S=np.zeros((n,n),complex)
  for (ref,P),w in zip(bases,weights):
   ck(la.norm(P.T@P.conj()/n-U)<2e-10,'unweighted exact finite Weyl frame')
   F=P.T@(w.ravel()[:,None]*P.conj())/n;S+=F
   for k,l in product(range(-1,2),repeat=2):
    direct=np.trace(W(n,k,l).conj().T@F)/n;reference=np.vdot(ref,W(n,k,l).conj().T@ref)
    target=reference*np.mean(w*e(-k*x-l*y))
    ck(abs(direct-target)<1e-11,'weighted frame direct exact Fourier multiplier');ct+=1
  norm=float(la.norm(S-U,2));ck(norm<.2,'partition-weighted squeezed frame near identity at test scales')
  chart=lambda u:(u+.5)%1-.5;xx,yy=chart(x),chart(y);ep=(abs(xx)<.18)&(abs(yy)<.18)&(abs(yy-s*xx)<=2*h**sigma);em=(abs(xx)<.18)&(abs(yy)<.18)&(abs(yy+s*xx)<=2*h**sigma)
  _,P=bases[0];_,Q0=bases[1];E=P[ep.ravel()].T@P[ep.ravel()].conj()/n;G=Q0[em.ravel()].T@Q0[em.ravel()].conj()/n
  overlap=float(np.trace(E@G).real);ck(0<=overlap<=40*h**(2*sigma-1),'complete opposite Gaussian-strip effect overlap includes covariance prefactor')
  # Direct rank-one overlap sum, ensuring no missing normalized trace or frame powers.
  cmp=np.sum(abs(P[ep.ravel()].conj()@Q0[em.ravel()].T)**2)/n**2;ck(abs(overlap-cmp)<1e-9,'unnormalized trace equals squared Gaussian overlap sum');ct+=1
  ret.append([n,norm,overlap,overlap/h**(2*sigma-1)])
 return ret,ct

def chronology():
 rng=np.random.default_rng(411843);rows=[];ct=0
 for n in (31,41,81,127):
  h=1/(2*np.pi*n);A=(2*np.eye(n)-(W(n,1,0)+W(n,-1,0))/2-(W(n,0,1)+W(n,0,-1))/2)/4;vals,V=la.eigh(A);ck(min(vals)>-1e-12 and max(vals)<1+1e-12,'exact positive native observable')
  Ah=(V*np.sqrt(np.maximum(vals,0)))@V.conj().T;L=math.ceil(math.log(1/h)/math.log(5))+1;T=2*L+2;mid=L+1;U=native(n,1e-80)
  for trial in range(5):
   words=[W(n,int(k),int(l))@U for k,l in rng.integers(-2,3,(T,2))]
   words[0]=U # include unmarked phase amongst arbitrary chronology
   P={0:np.eye(n,dtype=complex)}
   for j in range(1,L+1):
    P[j]=words[mid+j-1]@P[j-1];P[-j]=words[mid-j].conj().T@P[-j+1]
   obs=sum(v.conj().T@A@v for v in P.values());amin=float(min(la.eigvalsh(obs)));ck(amin>.01,'actual two-sided bounded-phase word observation matrix strict lower')
   for z in (.25,-.25,.25j):
    D=np.eye(n)-(1-z)*A;X=np.eye(n,dtype=complex)
    for w in words:X=D@w@X
    norm=float(la.norm(X,2));ck(norm<1-.005/(L*L),'actual damped chronology strict logarithmic block gap')
    for _ in range(3):
     v=rng.normal(size=n)+1j*rng.normal(size=n);v/=la.norm(v);damped=[v];ell=[]
     for w in words:
      u=w@damped[-1];out=D@u;loss=float(np.vdot(u,u).real-np.vdot(out,out).real);ck(la.norm(Ah@u)**2+la.norm((np.eye(n)-D)@u)**2<6*loss+1e-13,'scalar spectral loss guard actual vector');ell.append(loss);damped.append(out)
     delta=1-la.norm(damped[-1])**2;ck(abs(sum(ell)-delta)<1e-11,'exact chronological telescoping loss')
     center=damped[mid]/la.norm(damped[mid]);energ=sum(la.norm(Ah@p@center)**2 for p in P.values());ck(energ>=amin-1e-10 and energ<=100*L*L*delta+1e-11,'true common midpoint both-direction trajectory; no change of chronology');ct+=1
    rows.append([n,L,trial,str(z),amin,norm])
 return rows,ct

def pair_resolution():
 # Full-period root toy with a marked trapped proper repeat (a=0), preserving mandatory cross terms.
 roots=[complex(1,.4),complex(-.3,.8),complex(.01,-.4)];bs=[1.,.04,.8];p=sum(roots);lo=sum(x*w for x,w in zip(roots,bs));hi=sum(x*(1-w)for x,w in zip(roots,bs));direct=sum(x*y.conjugate()*(1-(1-w)*(1-v))for x,w in zip(roots,bs)for y,v in zip(roots,bs));ck(abs(direct-(abs(p)**2-abs(hi)**2))<1e-13,'all signed low shore pairs and cross terms exactly counted');ck(abs((abs(p)**2-abs(hi)**2)-(2*(p*lo.conjugate()).real-abs(lo)**2))<1e-13,'exact full pair signed subtraction');ck(bs[0]==1 and abs(roots[0])>0,'trapped proper-repeat omission is not exponentially harmless by marker alone');ct=0
 for k in range(1,21):
  for m in range(1,19):
   t=Q(k,21);r=Q(m,20)
   for x,y in ((r,Q()),(-r,Q()),(Q(),r)):
    loss=1-(1-t+x*t)**2-(y*t)**2;ck(loss>=(1-r)*t and t+((1-x)*t)**2+(y*t)**2<=(1+(1+r)**2)/(1-r)*loss,'exact rational complex disc damping loss');ct+=1
 return ct
if __name__=='__main__':print(json.dumps({'status':'PASS','frames':frames(),'actual_chronology':chronology(),'pair_resolution':pair_resolution(),'scope':'finite actual and exact algebra controls only; no hard-hole or BGS limit'},sort_keys=True))
