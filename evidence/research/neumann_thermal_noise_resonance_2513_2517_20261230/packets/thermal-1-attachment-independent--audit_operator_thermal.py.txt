if not __debug__: raise RuntimeError("normal verification required")
import numpy as np, math, json, pathlib, hashlib
from scipy.special import roots_hermite,eval_hermite,gammaln
from scipy.linalg import sqrtm
src=pathlib.Path(__file__).parent.parent/"operator-thermal/native_all_thermal_code_operator_spectrum_and_squeezing.md"
assert hashlib.sha256(src.read_bytes()).hexdigest()=="5e7df217f4bcf419c3ef30f1897d18844938046e56419b74b62dda3a92aeb358"
tests={}
def C(tag,yes):
    if not yes:raise AssertionError(tag)
    tests[tag]=tests.get(tag,0)+1
J=52; x,w=roots_hermite(J+2)
nf=np.exp(-.5*(np.arange(J+1)*np.log(2)+gammaln(np.arange(J+1)+1)))
for s in (1,1.1,1.7,3.8,8,19):
    u=x*np.sqrt(2/(1+s*s))
    L=np.array([v*eval_hermite(i,u) for i,v in enumerate(nf)])
    R=np.array([v*eval_hermite(i,s*u) for i,v in enumerate(nf)])
    A=np.sqrt(2*s/(np.pi*(1+s*s)))*(L*w)@R.T
    b2=2*s/(1+s*s)
    C("physical_line_ground_quadrature",abs(A[0,0]**2-b2)<1e-13)
    for t in (0,.05,.22,.46,.74,.87):
        row=t**np.arange(J+1)
        z=sum((row[:,None]*row[None,:]*abs(A)**2).ravel())
        C("full_heat_HS_two_positive_weights",0<=b2/(1-t*t)-z+1e-11<=2*t**(J+1)/(1-t)+2e-11)
        B=(row[:,None]*A)*row[None,:]
        C("correct_sandwich_q_to_q4",np.linalg.norm(B,2)<=np.sqrt(b2/(1-t**4))+1e-12)
    for h in (0,1,2,7,21):
        C("shell_squeezing_op_vs_HS",np.linalg.norm(A[:h+1,:h+1],2)<=np.sqrt(np.e*(h+1)*b2)+1e-12)
rng=np.random.default_rng(5764)
for m,n in ((5,8),(9,4),(12,12),(15,8)):
    for rep in range(10):
        G=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
        if rep%3==0:G[:,-2:]=0
        Q=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
        A=G.conj().T@G;z,V=np.linalg.eigh(A);T=(V*np.sqrt(z.clip(0)))@V.conj().T
        X=G@G.conj().T; E=X@Q@X;source=T@(G.conj().T@Q@G)@T
        sv=np.linalg.svd(E,compute_uv=False); su=np.linalg.svd(source,compute_uv=False)
        v=np.pad(sv,(0,max(n-m,0))); u=np.pad(su,(0,max(m-n,0)))
        C("rectangular_polar_full_singular_values",np.max(abs(v-u))/(1+v[0])<5e-14)
        C("negative_missing_sandwich_weights",np.linalg.norm(source-G.conj().T@Q@G)>1)
g=3+2*np.sqrt(2); m=39;q=.99;tau=1e-80;b=np.sqrt(2)*g**(-m/2)
C("literal_99_shell_corridor",np.sqrt(100*np.e)*b+10000*101*tau*g**(2*m)<4e-14)
C("literal_entire_hot_mark",b/np.sqrt(1-q**4)+40000*tau*g**(2*m)/(1-q)<3e-14)
print(json.dumps({"checks":tests,"total":sum(tests.values()),"status":"PASS"},indent=2,sort_keys=True))
