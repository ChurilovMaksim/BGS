#!/usr/bin/env python3
"""Independent physical phase-space jets at two and one steps, and exact enumeration of single-contact word pairs on small finite unitary matrices."""
import numpy as np,math,itertools,json

def need(ok,why):
 if not ok:raise ArithmeticError(why)

def field(x,y):
 tw=2*np.pi; C=-3/5;S=4/5
 def r(z):return (1-np.cos(7*z))*(1+np.cos(z))
 def dr(z):return 7*np.sin(7*z)*(1+np.cos(z))-(1-np.cos(7*z))*np.sin(z)
 cc=C*np.cos(y)+S*np.sin(y);ss=C*np.sin(y)-S*np.cos(y)
 dq=tw*(-7*np.sin(7*x)+dr(x)/10+(dr(x)*np.sin(x)+r(x)*np.cos(x))/100+dr(x+np.pi)*cc/100)
 dp=tw*(-r(x+np.pi)*ss/100)
 return dp,-dq

def jets():
 ph=(-3-4j)/5;A=48*np.pi*(1/40+1j/400);expected=48*np.pi*((1/40+1j/400)*(99603/80000-3969j/5000)).real/math.sqrt(3778872111/256000000);results=[];s=0
 for n in (127,149,181):
  x=2*np.pi*np.arange(n)/n;q=x[:,None];p=x[None,:];vq,vp=field(q,p);wq,wp=field(3*q+4*p,2*q+3*p);vstep=17*vq+24*vp+3*wq+4*wp
  Ec=np.column_stack([np.exp(-1j*x),np.exp(1j*x)]);cols=[]
  for l in (1,-1,2,-2,3,-3):
   v=(-1j*l*np.exp(-1j*l*(17*q+24*p))*vstep).mean(axis=1)
   if l in (1,-1):cols.append(v)
   else:need(np.max(np.abs(v))<2e-10,'other first derivative mode vanishes after actual p integration')
   s+=1
  H=Ec.conj().T@np.column_stack(cols)/n;need(abs(H[1,0]-A)<4e-11 and abs(H[0,1]-A.conjugate())<4e-11 and np.linalg.norm(np.diag(H))<4e-11,'finite phase-space signed c6 after both full physical kicks')
  # Independent real-site derivative of the previous true signed rank-two projector.
  freq=np.fft.fftfreq(n,1/n);dx=lambda z:np.fft.ifft(freq*np.fft.fft(z));R=(1+np.cos(7*x))*(1-np.cos(x));Rf=dx(R);h=np.exp(-3j*x)
  for l in (-4,-3,-2,-1):h=l*Rf*h-R*dx(h)
  v=ph**4*h;V=np.column_stack([v,np.conj(v)]);B=Ec.conj().T@V/n;vals=np.linalg.eigvals(B);mu=vals[np.argmax(vals.imag)];pip=(B-mu.conjugate()*np.eye(2))/(mu-mu.conjugate());coef=np.trace(H@pip)
  need(abs(coef+1j*expected)<3e-8 and 1.2<expected<1.4,'signed upper Riesz coefficient is negative imaginary, not positive');results.append([float(coef.real),float(coef.imag)])
 return results,s

def words():
 rng=np.random.default_rng(413396);tests=paths=0;worst=0;nonprim=0
 for n,m in ((3,3),(3,4),(3,5),(4,3),(4,4),(5,3)):
  U=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0];P=abs(U)**2;idx=np.arange(n)
  for phi in [np.ones(n),1+.5*np.cos(2*np.pi*idx/n)-.13*np.cos(4*np.pi*idx/n),(np.minimum(idx,n-idx)<=1).astype(float)]:
   coef=np.fft.fft(phi)/n;K=-phi[0]*(P@P)
   for s in range(n):K=K+coef[s]*(abs((U*np.exp(-2j*np.pi*s*idx/n)[None,:])@U)**2)
   need(np.max(abs(K.sum(axis=0)))<2e-14 and np.max(abs(K.sum(axis=1)))<2e-14,'orthogonal to uniform on both sides');target=np.trace(K@np.linalg.matrix_power(P,m-2));v=0j
   wr=list(itertools.product(range(n),repeat=m));amps={x:np.prod([U[x[j],x[(j+1)%m]] for j in range(m)]) for x in wr}
   for x in wr:
    for j in range(m):
     for b in range(n):
      if b==x[j]:continue
      y=(*x[:j],b,*x[j+1:]);d=(b-x[j])%n;v+=phi[d]*amps[x]*np.conj(amps[y]);paths+=1
      if phi[d]>0:
       need(sorted(x)!=sorted(y),'no cyclic rotation of changed-single-hit companion');nonprim+=len(set(x))==1
   worst=max(worst,float(abs(v/m-target)));need(abs(v/m-target)<2e-12,'complete full word sum vs two-step phasing/diagonal removal, including all changed sites');tests+=1
 need(nonprim>0,'primitive displacement pair must not be misread as every individual x primitive')
 return tests,paths,worst,nonprim
if __name__=='__main__':
 c,s=jets();t,p,w,n=words();print(json.dumps(dict(actual_two_kick_jet_integrals=s,upper_riesz_signed_site_coefficients=c,complete_cyclic_comparisons=t,all_one_contact_word_pairs=p,max_collapsed_error=w,individual_imprimitive_path_examples=n,scope='source force/pair primitive only; complete physical jets; auxiliary finite contact fixtures'),sort_keys=True))
