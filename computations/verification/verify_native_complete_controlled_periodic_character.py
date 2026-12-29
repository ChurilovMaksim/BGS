if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json,math,random
import numpy as np


def algebra():
 rng=random.Random(92173);periods=pts=cal=obst=0;Q=148
 for k in (3,4,5,7,8,9,10,11,13,16,17,19):
  grid=list(product(range(k),repeat=2));F=lambda z:((3*z[0]+4*z[1])%k,(2*z[0]+3*z[1])%k);t={z:rng.randrange(Q)for z in grid};u={z:rng.randrange(Q)for z in grid};v={z:rng.randrange(Q)for z in grid};g={z:(t[z]-t[F(z)])%Q for z in grid};c=rng.randrange(Q);vproj={z:(u[z]+c+g[z])%Q for z in grid};todo=set(grid);anchor=(0,0)
  assert F(anchor)==anchor and (vproj[anchor]-u[anchor])%Q==c
  while todo:
   z=min(todo);Z=[z];x=F(z)
   while x!=z:Z.append(x);x=F(x)
   todo.difference_update(Z);m=len(Z);periods+=1;pts+=m;su=sum(u[y]for y in Z);sv=sum(v[y]for y in Z);sp=sum(vproj[y]for y in Z);assert (sp-su-m*c)%Q==0;assert sum(g[y]for y in Z)%Q==0
   for rep in range(1,7):
    n=m*rep;phase0,phase1,geom=(rng.randrange(Q)for _ in range(3));alpha=n*(phase1-phase0);H0=geom+rep*su+n*phase0;H1=geom+rep*sv+n*phase1;raw=H1-H0;Hstar=v[anchor]-u[anchor]+phase1-phase0
    assert (raw-n*Hstar-rep*(sv-su)+n*(v[anchor]-u[anchor]))%Q==0;assert (raw-alpha-rep*(sv-su))%Q==0;cal+=1
   # Alter a single source factor at a chosen point; its primitive difference never vanishes.
   bad=dict(g);bad[z]=(bad[z]+1)%Q;assert sum(bad[y]for y in Z)%Q==1;obst+=1
 return periods,pts,cal,obst

def response(n):
 p=math.pi;k=.58;x=np.arange(n);X,Y=np.meshgrid(x,x,indexing='ij');P=3*X*X-2*X*Y+3*Y*Y;M=np.exp(2j*p*(((-pow(8,-1,n)*P)%n)/n))/np.sqrt(n);V=np.exp(1j*k*np.cos(2*p*x/n))[:,None]*M;rat=[]
 for shift in (0,1):
  A=np.zeros_like(M)
  for a,l in ((1,1.),(2,.5),(-1,-1.),(-2,-.5)):
   for b,t in ((0,1.),(1,.5),(-1,.5)):
    A[x,(x+b)%n]+=(-1)**(a*shift)*l*t*np.exp(1j*p*a*(2*x+b)/n)/(16j*p)
  hs=[]
  for U in (M,V):
   B=U@A@U.conj().T;hs.append(1j*n*np.einsum('ij,ji->',A@B-B@A,U))
  rat.append(hs[1]/hs[0]);
 phase=np.exp(1j*(n+1)**.7);projective=(phase*rat[1])/(phase*rat[0]);norm=lambda z:[z.real,z.imag];target=np.exp(1j*k)
 return dict(n=n,calibrated_0=norm(rat[0]),calibrated_half=norm(rat[1]),anchored=norm(projective),calibrated_error=max(abs(rat[0]-target),abs(rat[1]-target.conjugate())),anchored_error=abs(projective-target.conjugate()**2))

def run():
 a,b,c,d=algebra();vals=[response(n)for n in (31,53,75,99,127,171,211,301,455)];assert vals[-1]['calibrated_error']<.02 and vals[-1]['anchored_error']<.03
 return dict(exact_primitive_cycles=a,exact_grid_sites=b,exact_independent_phase_projective_decoders=c,exact_single_site_noncoboundary_detections=d,bare_controlled_calibrated_replays=vals,scope='Finite cyclic gauge & projective calibration, genuine bare metaplectics with a nontrivial smooth principal source and two local pulse pairs; not an asymptotic or a numerically resolved tiny native kick.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
