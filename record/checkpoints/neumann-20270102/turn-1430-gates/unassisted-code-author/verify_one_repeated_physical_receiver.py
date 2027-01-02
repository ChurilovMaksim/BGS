"""One fixed physical preparation and calibrated measurement on all word combinations at multiple actual clocks. No EPR states, memory registers, or collective decoder in this program."""
import math,cmath,json
from itertools import product,combinations
from collections import Counter
import numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(814002);C=Counter();bad=Counter();report=[]
def ck(c,k,n=1):
 if not c:raise ArithmeticError(k)
 C[k]+=n
def neg(c,k):
 if c:bad[k]+=1
L=(3,-4,-2,3);I=(1,0,0,1);la=3+math.sqrt(8)
def mm(X,Y):a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def pw(t):
 x=L if t>=0 else (3,4,2,3);y=I;t=abs(t)
 while t:
  if t&1:y=mm(y,x)
  x=mm(x,x);t//=2
 return y
def mv(X,p):a,b,c,d=X;u,v=p;return a*u+b*v,c*u+d*v
def det(X):a,b,c,d=X;return a*d-b*c
def adj(X):a,b,c,d=X;return(d,-b,-c,a)
def plusI(X):a,b,c,d=X;return(a+1,b,c,d+1)
def center(x,den):return tuple((a+den//2)%den-den//2 for a in x)
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def negv(k):return -k[0],-k[1]
def proj(X,Y):
 s=np.vdot(X,Y);return np.linalg.norm(Y-X*s/abs(s),2)
# Independently recover the actual symbol by rectangular DFT. Compact Fourier support keeps all float/fixed-tau calibrations explicit.
x=np.arange(43)[:,None]/43;y=np.arange(41)[None,:]/41
def V(t):return (1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
gg=np.cos(14*np.pi*x)+.1*V(x)+.01*V(x)*np.sin(2*np.pi*x)+.01*V(x+.5)*(-.6*np.cos(2*np.pi*y)+.8*np.sin(2*np.pi*y))-.1
ff=np.fft.fft2(gg)/(43*41);coef={k:ff[k] for k in product(range(-10,11),range(-2,3)) if abs(ff[k])>1e-10};ck(len(coef)==32,'actual literal FM001 midpoint generator 32 Fourier letters')
def operators(n,tau,ell):
 ii=np.arange(n);xx,yy=np.indices((n,n));M=np.exp(1j*np.pi/4)/(2*np.sqrt(n))*sum(np.exp(-1j*np.pi*((3*xx*xx-2*xx*(yy+j*n)+3*(yy+j*n)**2)%(8*n))/(4*n)) for j in range(4))
 def W(k):
  a,b=(int(t)%(2*n) for t in k);A=np.zeros((n,n),complex);A[ii,(ii+b)%n]=np.exp(1j*np.pi*((a*(2*ii+b))%(2*n))/n);return A
 def deck(k):a,b=k;return W((-b,a))
 mm0=np.array([v*W(k) for k,v in coef.items()]).reshape(len(coef),-1);modes=list(coef)
 def kick(ph):
  A=(ph@mm0).reshape(n,n);d,z=np.linalg.eigh((A+A.conj().T)/2);return (z*np.exp(1j*n*tau*d))@z.conj().T@M
 def real(z):return kick(np.exp(2j*np.pi*(np.asarray(modes)@np.asarray(mv(L,z)))/n))
 def rat(w,g):return kick(np.array([cmath.exp(2j*np.pi*((dot(k,w))%(n*g))/(n*g)) for k in modes]))
 U0=real((0,0));s=ell//2;u1=np.linalg.matrix_power(U0,s);u2=np.linalg.matrix_power(U0,ell-s);pin=np.linalg.matrix_power(U0,2*ell);depth=20;Ut=np.linalg.matrix_power(U0.conj().T,depth);Ps=(la*np.eye(2)-np.array(L,float).reshape(2,2))/(la-1/la);Pu=np.eye(2)-Ps
 def hol(d):
  stable=Ps@d;unst=-Pu@d;S=np.eye(n);U=np.eye(n)
  for t in range(depth):S=real(stable*la**(-t))@S;U=real(unst*la**(t-depth))@U
  return Ut@S@deck(d)@U@Ut
 def calibration(d):
  if d==(0,0):return pin
  return u2@hol(negv(d))@u1@u2@hol(d)@u1
 allabs=[(0,0),(1,0),(0,1),(1,1),(2,-1),(-1,2),(-2,0),(2,1),(-3,1),(3,-2),(0,3)];A=[calibration(d) for d in allabs]
 # Explicit same physical position-comb unit vector across clocks/positions/words. Pinned polar isometry inside the true physical N-space.
 psi=np.eye(n,dtype=complex)[:,0];Y=np.array([z@psi for z in A]).T;chosen=[0]
 for i in range(1,len(allabs)):
  if max(abs(Y[:,j].conj()@Y[:,i]) for j in chosen)<.16:chosen.append(i)
  if len(chosen)==4:break
 if len(chosen)<2:raise ArithmeticError('chosen native letters collapsed')
 Y=Y[:,chosen];anchor=Y[:,0];T=Y[:,1:]-anchor[:,None]*(anchor.conj()@Y[:,1:])[None,:];V,z,R=np.linalg.svd(T,full_matrices=False);O=np.column_stack([anchor,V@R]);lab=[allabs[i] for i in chosen];cal=[A[i] for i in chosen]
 ck(np.linalg.norm(O.conj().T@O-np.eye(len(lab)))<1e-11 and abs(abs(np.vdot(O[:,0],pin@psi))-1)<1e-12,'one time-independent literal zero pinned physical preparation and one fixed measurement across all runs')
 def raw(p,g,a,b):
  w=center(mv(pw(a),p),g);U=np.eye(n,dtype=complex)
  for t in range(b-a):w=mv(L,w);U=rat(w,g)@U
  wc=center(w,g);f=tuple((u-v)//g for u,v in zip(w,wc));return deck(negv(f))@U
 return psi,O,lab,cal,raw,pin
for n,tau,ell in [(7,.005,26),(41,.002,26),(41,1e-80,26)]:
 psi,O,lab,cal,raw,pin=operators(n,tau,ell);s=len(lab);ds=[]
 for m,h in [(2,8*ell+8),(3,12*ell+15)]:
  G=plusI(pw(h));g=det(G);t0=h//3;ts=[t0+j*ell+ell//2 for j in range(m)]
  labv=[[center(mv(pw(-t),mv(adj(G),d)),g) for d in lab] for t in ts]
  found=set();werr=0.;operr=0.;pinexact=0.;maxr=0.
  for word in product(range(s),repeat=m):
   v=center((sum(labv[i][j][0] for i,j in enumerate(word)),sum(labv[i][j][1] for i,j in enumerate(word))),g);ck(all(vv%g==0 for vv in mv(G,v)),'full Cartesian word really one actual original anti-root');found.add(v)
   for i,j in enumerate(word):
    a=ts[i]-ell//2;b=a+ell;pp=raw(v,g,a,b);qq=raw(negv(v),g,a,b);real=qq@pp;err=proj(cal[j],real);operr=max(operr,err)
    out=real@psi;prob=abs(O[:,j].conj()@out)**2;werr=max(werr,1-prob)
    ck(err<.011 and prob>.84,'fixed same physical measurement decodes own genuine symbol for every combination of foreign labels and clock including full nonlinearity')
    for t in (a,b):
     loc=center(mv(pw(t),v),g);r=max(abs(u)/g for u in loc);maxr=max(maxr,r);ck(r<.001,'fixed zero-centred chart gives correct protected endpoints for this entire Cartesian set')
    if not any(word):pinexact=max(pinexact,abs(1-prob));ck(proj(real,pin)<2e-12 and abs(1-prob)<2e-12,'the actual zero local experiments agree with U_N^(2ell)psi at every time without averaging')
  ck(len(found)==s**m,'injectivity after true winding addition, not assumed from independence of labels')
  ds.append(dict(h=h,m=m,letters=s,actual_distinct=len(found),worst_err=max(0.,werr),calibration_op=operr,zero_exact_float_error=pinexact,max_endpoint_r=maxr))
 report.append(dict(N=n,tau=tau,psi='physical position comb e0',same_hardware_for_both_clocks=True,letters=lab,clocks=ds))
# Finite complex projective 2-design for independent exact testing of common-input trace identity. MUB prime dimensions; also demonstrates the false b^2 after sharing psi.
for n in (3,5,7,11,41):
 ii=np.arange(n);w=np.exp(2j*np.pi/n);states=[np.eye(n,dtype=complex)]
 for a in range(n):states.append(w**((a*ii[:,None]**2+ii[:,None]*ii[None,:])%n)/np.sqrt(n))
 S=np.column_stack(states);A=np.diag(w**ii);q=abs(np.einsum('ir,ir->r',S.conj(),A@S))**2;neg(np.mean(q*q)>np.mean(q)**2+.001,'same physical preparation at two draws need not give the product b_squared')
 for j in range(12):
  U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];q=abs(np.einsum('ir,ir->r',(U@S).conj(),(V@S)))**2
  ck(abs(np.mean(q)-(1+abs(np.vdot(U,V))**2/n)/(n+1))<2e-13,'complex-projective 2-design confirms unassisted input identity with correct physical N normalization')
# Actual classical code expurgation/independent-readout tail; no tensor or random-clock independence.
def hd(a,b):return sum(u!=v for u,v in zip(a,b))
for q,m,dd in [(2,5,3),(3,4,3),(4,5,2)]:
 words=list(product(range(q),repeat=m));code=[]
 for w in words:
  if all(hd(w,x)>=dd for x in code):code.append(w)
 balls=sum(math.comb(m,j)*(q-1)**j for j in range(dd));ck(len(code)*balls>=q**m and code[0]==(0,)*m,'greedy outer code is saturated, contains 0 and covers by radius d-1')
 for i,w in enumerate(code):
  for b in words:
   d=hd(w,b);ls=[hd(b,v) for v in code];ck(2*d>=dd or (ls.index(min(ls))==i and ls.count(min(ls))==1),'separate physical outputs decoded by one classical Hamming rule with no collective quantum measurement')
  for err in (.001,.02,.08):
   true=sum(math.comb(m,j)*err**j*(1-err)**(m-j) for j in range((dd+1)//2,m+1));ck(true<=2**m*err**((dd+1)//2),'independent preparations at same fixed twist give the claimed maximal-error probability')
for n in (11,23,41):
 # Correlated instruments can share a bad coin; equal per-letter marginals alone are insufficient for exponentially improved block error.
 e=.02;m=15;r=5;neg(e>sum(math.comb(m,j)*e**j*(1-e)**(m-j) for j in range(r,m+1)),'correlating experimental detector noise would defeat classical error amplification')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=bad,actual_unassisted=report,scope='physically calibrated finite n=1 plus nonliteral stresses; actual all-tower theorem depends on the named asymptotic fixed-coupling proofs'),indent=2,sort_keys=True))
