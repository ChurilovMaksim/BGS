"""Finite dimension-independent signed word and shifted-bandwidth mechanisms."""
import sys
if not __debug__:raise SystemExit('REFUSED: optimized interpreter')
import numpy as np,itertools as it,math,random,json
C={};rng=np.random.default_rng(20261230);rg=random.Random(920)
def ck(x,s):
 if not x:raise ValueError(s)
def cnt(k,n=1):C[k]=C.get(k,0)+int(n)
def adj(x):return x.conj().T
def U(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
def norm(x):return np.linalg.norm(x,2)
def part(x,n,k):return np.trace(x.reshape(n,k,n,k),axis1=0,axis2=2)/n
def D(k):
 return U(k)@np.diag(rng.random(k))@U(k)
for n in (5,11,17):
 v=np.roll(np.eye(n),1,axis=0);x,vec=np.linalg.eig(v);ph=np.angle(x)/(2*np.pi)%1
 rr=[np.diag(np.arange(n)%3==j).astype(complex) for j in range(3)]
 for k in (1,2,4,7):
  for eps in (0.,.0009,.03):
   y=U(n);p=y@np.diag(np.exp(1j*eps*rng.random(n)))@adj(y)
   ee=[adj(p)@q@p for q in rr]
   H=np.eye(n*k,dtype=complex);ideal=np.eye(n*k,dtype=complex);co=[np.eye(k,dtype=complex) for _ in range(n)]
   leak=0.
   for r in range(1,5):
    s=rg.randrange(-2,3);u=np.linalg.matrix_power(v,s)
    f=[adj(u)@q@u for q in rr];e=[adj(u)@q@u for q in ee];dd=[D(k) for _ in e]
    z=sum(np.kron(a,b) for a,b in zip(e,dd));z0=sum(np.kron(a,b) for a,b in zip(f,dd))
    ck(norm(z)<=1+1e-10,'Stinespring contraction')
    for j in range(n):
     idx=max(range(3),key=lambda l:f[l][j,j].real);co[j]=co[j]@dd[idx]
     err=max(0,1-e[idx][j,j].real);leak=max(leak,err)
     block=z[:,j*k:(j+1)*k]-z0[:,j*k:(j+1)*k]
     ck(norm(block)<=2*math.sqrt(err)+1e-9,'ancilla-uniform packet column');cnt('operator_packet_columns')
    H=H@z;ideal=ideal@z0;base=sum(co)/n
    lam=2*r*math.sqrt(leak)
    for m in (-2,0,1):
     v0=np.linalg.matrix_power(v,m)
     actual=part(np.kron(v0,np.eye(k))@H,n,k);desired=base if m==0 else np.zeros((k,k))
     ck(norm(actual-desired)<=lam+1e-8,'signed net and arbitrary nonnormal coefficient order')
     cnt('signed_matrix_partial_traces')
     for zstart in (.21,.45):
      keep=(ph-zstart)%1<.44;P=vec[:,keep]@adj(vec[:,keep]);frac=sum(keep)/n;zv=sum((x[keep])**m)/n
      obs=part(np.kron(P@v0,np.eye(k))@H,n,k)
      ck(norm(obs-base*zv)<=lam+1e-8,'whole spectral arc conditioned signed factor')
      cnt('conditioned_matrix_operator_windows')
# Operator order cannot be reversed because only the PHYSICAL trace is taken.
u=np.array([[0,1],[0,0]],complex);v=adj(u);ck(norm(u@v-v@u)==1.,'noncommuting order negative');cnt('ancilla_order_negative')
# Shifted Jackson interval polynomial: translated Fourier spectrum is within
# T, boundary L1 error unaffected when multiplying by a unit-modulus phase.
for T in (17,41,83):
 l=T//4;K=4096;x=(np.arange(K)+.17)/K;f=(np.sin(np.pi*l*x)/(l*np.sin(np.pi*x)))**4;F=np.fft.fft(f/f.mean())/K;freq=np.fft.fftfreq(K)*K
 for lo,w in ((.1,.2),(.85,.22),(.26,.64)):
  I=(((np.arange(K)/K-lo)%1)<w).astype(float);sm=np.fft.ifft(np.fft.fft(I)*F).real
  for m in range(-T//2+1,T//2+1,2):
   e=np.exp(2j*np.pi*m*np.arange(K)/K);ff=np.fft.fft(e*sm)/K
   ck(np.max(abs(ff[np.abs(freq)>T+.5]))<1e-10,'support of SHIFTED test')
   ck(abs(np.mean(abs(e*sm-e*I))-np.mean(abs(sm-I)))<1e-12,'boundary modulus')
   cnt('shifted_Jackson_and_endpoint_cases')
# At times beyond the no-return horizon even a perfectly uniform discrete
# d-grid has a surviving Fourier spike; cannot claim all time amplitudes.
for n in (5,11,41):
 a=np.exp(2j*np.pi*np.arange(n)/n);ck(abs(np.mean(a**n)-1)<1e-10,'late power counterexample');cnt('outside_horizon_negatives')
print(json.dumps({'status':'PASS','coverage':C,'boundary':'finite mechanisms with cyclic comparators, not an actual numerical proof at asymptotic N'},sort_keys=True))
