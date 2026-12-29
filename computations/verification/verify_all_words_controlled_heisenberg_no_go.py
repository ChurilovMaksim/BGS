if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import random,math,json
import numpy as np
from scipy.integrate import quad


def make(L,P,K,g):
 n=L*P;Q=math.lcm(2*n,8*n,23,2*L*g);j=np.arange(n,dtype='int64');b=j//P;s=j%P;lo=P//2-K;hi=lo+2*K;c=(s-lo)%K;E=(s>=lo)&(s<hi);mminus=(s>=lo-g)&(s<lo);mplus=(s>=hi)&(s<hi+g);e=2 if L==41 else max(2,math.floor(math.sqrt(L)));rng=np.random.default_rng(998+L);G=2*g;U=np.asarray(rng.integers(0,Q,n),dtype='int64');U[E]=(e*b[E]*(Q//L)+np.where((s[E]-lo)<K,-1,1)*(Q//23))%Q;U[mminus]=(e*b[mminus]*(Q//L)+(s[mminus]-lo+g)*(Q//(L*G)))%Q;U[mplus]=(e*b[mplus]*(Q//L)+(s[mplus]-hi+g)*(Q//(L*G)))%Q
 out=[]
 for ik in (K//8,K//3):
  U0=U.copy();pos=E&(c>=K//12)&(c<K//12+ik);neg=E&(c>=K//2)&(c<K//2+ik);U0[pos]=(U0[pos]+Q//(8*n))%Q;U0[neg]=(U0[neg]-Q//(8*n))%Q;assert pos.sum()==neg.sum();out.append(U0)
 return n,Q,e,E,out

def test(L,P,K,g,num,rng):
 n,Q,e,E,(U,V)=make(L,P,K,g);j=np.arange(n,dtype='int64');changed=U!=V;bal=unbal=0;pbal=pun=0;degs=[]
 for z in range(num):
  r=rng.choice((2,4,6,8));h=rng.choice((-1,1));sg=[rng.choice((-1,1))for _ in range(r)]
  if z%3!=2:sg=[1]*(r//2)+[-1]*(r//2);rng.shuffle(sg)
  vs=[rng.choice((-1,0,1))for _ in range(r-1)];vs+=[-sum(vs)];us=[rng.randrange(-2,3)for _ in range(r-1)];us += [-sum(us)if z%3==0 else rng.randrange(-2,3)];net=sum(sg);am=sum(us);ofs=[0];
  for v in vs:ofs.append(ofs[-1]+v)
  if max(ofs)-min(ofs)>=min(g,K//15):continue
  if (net or am) and (net*e+am)%L==0:continue
  path=j.copy();u=np.zeros(n,dtype='int64');v=np.zeros_like(u);aff=np.zeros(n,dtype=bool)
  for sign,a,b in zip(sg,us,vs):
   aff|=changed[path];w=a*(2*path+b)*(Q//(2*n));u=(u+sign*U[path]+w)%Q;v=(v+sign*V[path]+w)%Q;path=(path+b)%n
  assert np.array_equal(path,j) and np.array_equal(u[~aff],v[~aff]);degs.append([net,am]);
  if net==am==0:
   assert np.array_equal(np.sort(u),np.sort(v));bal+=1;pbal+=n
  else:
   rho=(net*e+am)*(Q//L)%Q;assert rho and np.array_equal(aff,np.roll(aff,-P))
   for T in (u,v):assert np.all((np.roll(T,-P)-T)[aff]%Q==rho)
   unbal+=1;pun+=n
 return dict(n=n,balanced_exact_histograms=bal,nontrivial_character_words=unbal,balanced_position_paths=pbal,nontrivial_position_paths=pun)

def energy():
 p=math.pi;a=1/8;f0,f1=1/8,1/3;w=lambda t:16*max(0,1-4*abs(t-1.5))**2;psi=lambda t,f:1-2*f+2*f*math.cos(2*p*a*t);ex=quad(lambda t:w(t)*(psi(t,f0)**2-psi(t,f1)**2),1.25,1.75,points=[1.5])[0];xs=[]
 for n in range(3,10):
  N=41**n;L=41**(n//3);P=N//L;K=2*int(math.sqrt(N/(2*L))/2);k0,k1=K//8,K//3;assert 3*k1<=K and k1>k0;f=[k0/K,k1/K];ct=quad(lambda t:w(t)*(psi(t,f[0])**2-psi(t,f[1])**2),1.25,1.75,points=[1.5])[0]*2*L*K*K/N;assert ct>0;xs.append([n,N,ct]);
 assert abs(xs[-1][-1]-ex)<.001;return ex,xs

def run():
 q=random.Random(8265);xs=[test(*c,q)for c in ((5,255,90,12,105),(7,301,110,18,105),(11,401,165,19,105),(17,545,216,25,100),(41,1681,60,8,66))];d,cp=energy();return dict(signed_integer_casework=xs,exact_zero_character_balanced_word_histograms=sum(x['balanced_exact_histograms']for x in xs),exact_nontrivial_character_cases=sum(x['nontrivial_character_words']for x in xs),exact_balanced_position_paths=sum(x['balanced_position_paths']for x in xs),exact_nontrivial_position_paths=sum(x['nontrivial_position_paths']for x in xs),canonical_analytic_positive_gap=d,native_dimension_beam_parameter_controls=cp,scope='Actual finite Weyl midpoints and all starting sites, including exactly balanced zero-modulation controls; comparison matrices are not native unitaries. No finite data prove asymptotics.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
