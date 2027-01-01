import numpy as np, math,json
mx=0.; cases=0; controls=[]
for N in (3,5,9,17):
 M=16*N;q=np.arange(M)/M;p=np.arange(M)/M;j=np.arange(N)/N
 qg,pg=np.meshgrid(q,p,indexing='ij');qs=qg.reshape(-1,1);ps=pg.reshape(-1,1)
 G=np.zeros((len(qs),N),complex)
 for ell in range(-2,3):
  y=j-qs-ell;G+=np.exp(-np.pi*N*y*y+2j*np.pi*N*ps*y)
 G*=(2/N)**.25
 for a,b in [(0,0),(1,-1),(N//2,N//2),(N+1,-1),(1,N+2),(N-1,-N-1)]:
  phase=np.exp(2j*np.pi*(a*qs[:,0]+b*ps[:,0]));actual=N/M**2*G.T@(phase[:,None]*G.conj())
  W=np.zeros((N,N),complex)
  for n in range(N):W[n,(n+b)%N]=np.exp(2j*np.pi*a*(n+b/2)/N)
  ref=np.exp(-np.pi*(a*a+b*b)/(2*N))*W
  err=np.linalg.norm(actual-ref,2);assert err<2e-12,(N,a,b,err);mx=max(mx,float(err));cases+=1
# complex Gaussian Fourier kernel convolved with square indicator, interior/exterior plateau as N grows
for N in (400,1600,6400):
 L=int(math.ceil(math.sqrt(N)*5));d=np.arange(-L,L+1);a,b=np.meshgrid(d,d,indexing='ij');H=np.array([[.4,.15],[.15,-.3]]);h=1/N
 # centered square side .4, Fourier coeff sinc factor
 c=.4**2*np.sinc(.4*a)*np.sinc(.4*b)
 mult=np.exp(-np.pi*h*(a*a+b*b)/2+1j*np.pi*h*(H[0,0]*a*a+2*H[0,1]*a*b+H[1,1]*b*b))
 vals=[]
 for x,y,expval in [(0.,0.,1),(.1,.05,1),(.35,0.,0)]:
  v=np.sum(c*mult*np.exp(2j*np.pi*(a*x+b*y)));vals.append(abs(v-expval))
 if N==6400:assert max(vals)<1e-10
 controls.append([N,*map(float,vals)])
out=dict(AW_exact_cases=cases,max_quadrature_error=mx,plateau_cases=controls,pass_all=True)
print(json.dumps(out,indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')
