if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import comb
import json,mpmath as mp

def coefficient(c,h):
 a=[1];b=[0,1]
 for n in range(1,41):
  k=[0]+[2*i for i in b];k=[k[z]-(a[z]if z<len(a)else 0)for z in range(len(k))];a,b=b,k
 assert b[-1]==2**40 and b[-2]==0 and all(b[j]==0 for j in range(0,42,2));p=[Q(0)]*42;p[0]=c
 for k,v in enumerate(b):
  for j in range(k+1):p[j]+=Q(v)*Q(h)**(1-k)*comb(k,j)*(-c)**(k-j)
 assert p[-1]*h**40==2**40 and p[-2]==-41*c*p[-1];return b,p

def run():
 ct=0
 for c,h in ((Q(1,3),Q(2,7)),(Q(0),Q(1)),(Q(1),Q(1,10**5)),(Q(3,2),Q(7,5))):
  T,P=coefficient(c,h)
  for i in range(-48,49):
   x=Q(i,48);y=c+h*x;assert sum(P[j]*y**j for j in range(42))==c+h*sum(T[j]*x**j for j in range(42));ct+=1
 mp.mp.dps=375;t=mp.mpf('1e-80');p=mp.pi;c0=-mp.mpf(3)/5;ks0=[p/2*(-mp.mpf(784)/5+mp.mpf(2)/25*sg*c0)for sg in (1,-1)];ks=[p/2*(mp.mpf(984)/5+mp.mpf(98)/25*sg*c0)for sg in (1,-1)];amps=lambda k: 1/(2*mp.sqrt(1-t*k));A=amps(ks0[0])-amps(ks0[1]);B=amps(ks[0])+amps(ks[1]);H=-2*A*B;C=A*A+B*B;lead=mp.mpf(2)**40/H**40;sec=-41*C*lead;HH=(mp.mpf(2)**40/lead)**(mp.mpf(1)/40);CC=-sec/(41*lead);BB=(mp.sqrt(CC+HH)+mp.sqrt(CC-HH))/2;assert abs(BB-B)<mp.mpf('1e-365')
 recovered=mp.findroot(lambda x:sum(1/(2*mp.sqrt(1-x*k))for k in ks)-BB,(mp.mpf('0'),mp.mpf('1e-76')));assert abs(recovered/t-1)<mp.mpf('1e-285');errs=[]
 for n in range(1,101):
  v=2*t*41**n;sv=mp.sin(v);y=C+H*sv;yp=C+H*mp.sin(41*v);pol=C+H*mp.chebyt(41,(y-C)/H);e=abs(yp-pol);assert e<mp.mpf('1e-291');errs.append(e)
 return dict(exact_rational_complete_polynomial_controls=ct,high_precision_real_native_harmonic_tower_steps=len(errs),max_native_model_recurrence_error=mp.nstr(max(errs),8),reconstruction_relative_tau_error=mp.nstr(abs(recovered/t-1),8),B_strictly_dominates_A=bool(B>1>abs(A)),scope='Exact Chebyshev coefficients and model harmonic arithmetic at 375 digits; it does not simulate truly huge native quantum matrices or the unknown digit distribution.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
