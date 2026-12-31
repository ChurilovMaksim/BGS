# Reuse finite source contour and coefficient routines without running their tests.
from pathlib import Path
exec((Path(__file__).parent/'replay.py').read_text().split('Q=4096;')[0])
Q=2048; theta=np.arange(Q)*2*np.pi/Q; cases=0;err=0.
for N in [3,5]:
 for mode in [0,1,2]:
  roots=np.exp(2j*np.pi*(np.arange(N)/N if mode==0 else (np.arange(N)**2/(N*N+1) if mode==1 else np.zeros(N))))
  A=1.6;a=0.;k=.9;co=coeffs(N,roots,A,a,k,75);t=np.arange(1,76)/N
  gsq=co/(k*t)**2
  for b in [.15,.7,1.8]:
   x,C,D=contour(N,roots,A,a,k,b,theta);den=1+k*D.real;J=abs(1+k*D)**2/den
   left=np.mean((C.real-1)**2*J)
   left2=.5*np.sum(gsq*np.exp(-2*b*t));err=max(err,abs(left-left2));assert abs(left-left2)<1e-8
   right=np.mean((field(N,roots,A,a,np.zeros(Q)+b,theta)[0].real-1)**2)
   assert left<=right+1e-10,(N,mode,b,left,right)
   for η in [.35,.8,1.2]:
    low=np.sum(gsq[t<=η]); assert low<=2*np.exp(2*b*η)*left+1e-8
    tail=np.sum(gsq[t>η]*np.exp(-2*b*t[t>η]));cap=np.sum(gsq*t)
    assert tail<=cap*np.exp(-2*b*η)/η+1e-10;cases+=1
print('PASS',cases,'low-frequency spectral and Littlewood variance controls, max error',err)
