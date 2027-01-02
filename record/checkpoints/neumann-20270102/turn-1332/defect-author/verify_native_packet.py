"""Dense finite physical metaplectic packet at N=41² by shear/diagonal/shear. No simulation of the infinite-time analytic theorem."""
from pathlib import Path
import hashlib,math,json,numpy as np
from collections import Counter
cnt=Counter();adv=Counter();rng=np.random.default_rng(12809)
def ck(k,t,n=1):
 if not bool(np.all(t)):raise ArithmeticError(k)
 cnt[k]+=int(n)
def eq(k,t,u):
 z,w=np.broadcast_arrays(t,u);ck(k,(z==w).all(),z.size)
def near(k,t,u,th=2e-8):
 z,w=np.broadcast_arrays(t,u);ck(k,abs(z-w).max()<th,z.size)
def wit(k,t):
 if bool(t):adv[k]+=1
def mm(A,B,M):return tuple(tuple(sum(A[i][r]*B[r][j] for r in (0,1))%M for j in (0,1)) for i in (0,1))
I=((1,0),(0,1));L=((3,-4),(-2,3));LI=((3,4),(2,3))
def power(m,M):
 T=L if m>=0 else LI;A=I;m=abs(m)
 while m:
  if m&1:A=mm(A,T,M)
  T=mm(T,T,M);m//=2
 return A
def mv(T,u):return tuple(sum(s*t for s,t in zip(row,u)) for row in T)
def hashok():ck("frozen manuscript SHA",hashlib.sha256(Path('jan2-handoff/defect/native_finite_defect_hyperbolic_resonance_all_sheets.md').read_bytes()).hexdigest()=="e4beb0e62a2da619b50d776b313dc5eef46ab4d01194359890921115c60c4f79")
hashok();N=41**2;q=41;M=41;ii=np.arange(N);half=pow(2,-1,N)
def e(u):return np.exp(2j*np.pi*(u%N)/N)
def W(x,z,vec):return e(((ii-half*x)%N)*z)*vec[(ii-x)%N]
def WeylOnColumns(bare,x,z):return bare[:,(ii+x)%N]*e(((ii+half*x)%N)*z)[None,:]
for d,base,seed in [(1,2110,(3,4)),(-2,2240,(0,0)),(3,2600,(0,17)),(-1,2335,(4,9)),(0,2185,(3,7))]:
 m=base+d;E=power(d,2*N);T=power(base,2*N);a,b,c,h=T[0]+T[1];ai=pow(a,-1,N);ck("physical clock and proper defect",5*N<=4*m<=7*N and base%5==0 and base%(5*41)!=0)
 eq("genuine bounded-defect parity",np.array(T)%(2*M),I);ck("unimodular",((a*h-b*c)%N)==1)
 # Flat-gauge Weyl proof works for arbitrary integer w. Here construct actual rational sheet via (L^{Tm}−I)^−1 seed and retain the actual canonical-lift w, which can differ from seed at nonzero offsets.
 Z=np.array(L,dtype=object);D0=np.linalg.matrix_power(Z.T,m)-np.eye(2,dtype=object);ca,cb,cc,cd=map(int,D0.flatten());DD=ca*cd-cb*cc;s=abs(DD);x=tuple((u*(1 if DD>0 else -1))%s for u in (cd*seed[0]-cb*seed[1],-cc*seed[0]+ca*seed[1]))
 W0=mv(D0,x);ck("exact genuine rational sheet Cx integral",all(v%s==0 for v in W0));w=tuple(v//s%N for v in W0);EtInv=np.asarray(power(-d,2*N)).T;vp=mv(EtInv,w);dx,dz=-vp[1]%N,vp[0]%N
 wit("naive canonical lift equals chosen seed fails",tuple(v%M for v in w)!=tuple(v%M for v in seed))
 # Same fixed preserving affine model is uniquely determined up to phase by the following direct true adjoint on all generator labels.
 lo=c*ai%N;up=b*ai%N;v=e((-half*up%N)*(ii**2%N));ker=np.fft.ifft(v);Ux=e(((half*lo)%N)*(ii**2%N))[:,None]*ker[((ai*ii)%N)[:,None]-ii[None,:]]
 U=WeylOnColumns(Ux,dx,dz)
 # True physical (3) on explicit Gaussian plus deck, including ordinary 2N signs through raw->flat parity. Gaussian U lifts T≡I mod 2.
 z=rng.normal(size=N)+1j*rng.normal(size=N);z/=np.linalg.norm(z);Uz=U@z;near("true metaplectic unitary vector",np.linalg.norm(Uz),1)
 for v in [(1,0),(0,1),(3,-7),(M,0),(0,M),(2*M,M),(-5,9)]:
  vi=mv(T,v);ph=e(sum(a*b for a,b in zip(v,vp)));near("true Gaussian and integer deck Egorov",U@W(*v,z),ph*W(*vi,Uz))
  if v[0]%q==0 and v[1]%q==0:
   eq("ordinary parity exact on whole protected subgroup",np.array(vi)%(2*N),np.array(v)%(2*N))
 # Extract the ENTIRE normalized Weyl coefficient array by diagonal Fourier transforms: K_v=tr(W(v)^*U)/N.
 p=0;bad=0;am=0;cntbig=0
 for h in range(N):
  yy=U[ii,(ii-h)%N];weights=abs(np.fft.fft(yy)/N);en=np.sum(weights**2);p+=en
  mask=((h-dx)%M==0)&((ii-dz)%M==0);bad+=float(np.sum(weights[~mask]**2));am+=sum(weights);cntbig+=np.count_nonzero(weights>1e-8)
 near("full physical Weyl mass",p,1);ck("off-coset packet energy vanishes",bad<1e-15,N*N-q*q);ck("Cauchy l1 packet cap",am<=q+1e-8);ck("support cardinal no extra sign",cntbig<=q*q and cntbig>=1)
 wit("scalar simplification would drop actual nontrivial packet",cntbig>1);wit("assuming center zero would bias all terms",(dx%M,dz%M)!=(0,0))
for k in ["scalar simplification would drop actual nontrivial packet","assuming center zero would bias all terms","naive canonical lift equals chosen seed fails"]:ck("required adverse "+k,adv[k]>0)
print(json.dumps({"total":sum(cnt.values()),"checks":dict(cnt),"negative_controls":dict(adv),"scope":"True N=1681 band clocks; full finite returned packets at five offsets/residues using actual equality-determined Gaussian adjoint and genuine rational deck; fixed Egorov and limiting non-affinity are separate analytic proof."},sort_keys=True,indent=2))
