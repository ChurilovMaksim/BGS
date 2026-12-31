import numpy as np,itertools,json
checks={};rows=[]
def inc(k,n=1):checks[k]=checks.get(k,0)+n
def K(s,u):return abs(sum(np.exp(2j*np.pi*j*u) for j in range(s)))**2/s
def ambiguity(N):
 j=np.arange(N);g=sum(np.exp(-np.pi*(j+ell*N)**2/N) for ell in range(-3,4));g/=np.linalg.norm(g)
 # row a, column b: absolute ambiguity of ordinary shift a and modulation b
 A=np.empty((N,N));
 for a in range(N):A[a]=abs(np.fft.fft(g*np.roll(g,a)))
 k=np.arange(N);return A[(-k[None,:])%N,k[:,None]]
for N,d in ((45,3),(81,3),(405,9),(729,9),(891,9)):
 M=N//d;L=N/d**2;s=2; y=np.arange(N)/N;x1,x2=np.meshgrid(y,y,indexing='ij')
 # fixed analytic diffeomorphism used for finite generic stress, not literal BGS map
 phi1=x1+.006*np.sin(2*np.pi*x2);phi2=x2
 colors=[K(s,M*phi1-i/s)*K(s,M*phi2-j/s)/s**2 for i,j in itertools.product(range(s),repeat=2)]
 assert max(np.max(abs(sum(colors)-1)),max(-np.min(c) for c in colors))<1e-10;inc('positive_partition',4)
 # compare Fourier multiplier absolute bound for q B_c−I, using exact sampled FFT and Gaussian ambiguity
 Amb=ambiguity(N);bounds=[]
 for a in colors:
  coeff=np.fft.fft2(s*s*a-1)/(N*N);bound=np.sum(abs(coeff)*Amb);bounds.append(float(bound));inc('sampled_alias_bound')
 if L>=9:assert max(bounds)<0.02
 # Direct normalized Fourier character coefficients and finite nonstationary sidebands check
 for l1,l2 in ((1,0),(0,1),(1,1),(-1,1)):
  char=np.exp(2j*np.pi*M*(l1*phi1+l2*phi2)); fft=np.fft.fft2(char)/(N*N)
  assert abs(np.sum(abs(fft)**2)-1)<1e-10;inc('sampled_parseval')
  # The shear fixture keeps exactly one first-coordinate frequency, no low alias except true residue.
  keep=fft[(M*l1)%N,:];assert abs(np.sum(abs(keep)**2)-1)<1e-10;inc('shear_frequency_line')
  bound=np.sum(abs(fft)*Amb)
  if L>=9:assert bound<.02;inc('coherent_harmonic_suppression')
 rows.append({'N':N,'d':d,'L':L,'s':s,'max_Fourier_l1_ambiguity_bound':max(bounds)})
print(json.dumps({'checks':checks,'finite_warped_color_bounds':rows,'scope':'calibrated fixed analytic shear and sampled Gaussian alias controls, not finite literal dynamics validation or asymptotic proof'},indent=2,sort_keys=True))
