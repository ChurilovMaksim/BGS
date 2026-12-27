if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import sys, json, numpy as np, time
sys.path.insert(0,'/tmp/legacy-recheck307/N6/code')
import cert_core as C
from flint import acb,arb,acb_mat,ctx
ctx.prec=112
P='/tmp/legacy-recheck326'
arch=json.load(open(P+'/N13/logs/b_arb.json'))
z=np.load(P+'/N12/logs/adapted_norm_t0.0_k0.45.npz')
T=z['T']; D=C.D;s=acb(complex(z['s']).real,complex(z['s']).imag)
def asmat(X): return acb_mat(X.shape[0],X.shape[1],[acb(complex(x).real,complex(x).imag) for x in X.ravel()])
def adj(M): return M.transpose().conjugate()
I=asmat(np.eye(D)); T=asmat(T); H=adj(T)*T
Phi=asmat(z['Phi'].reshape(-1,1)); psi=asmat(z['psi'].reshape(1,-1)); Q=I-Phi*psi
A0=acb_mat(D,D)
# Exact Arb block reconstruction, no float block entry conversions.
for (i,n),(j,B) in C.blocks.items():
    w=C.wa(4,n); i0=C.idx[i]*C.K; j0=C.idx[j]*C.K
    for a in range(C.K):
        for b in range(C.K): A0[i0+a,j0+b]+=w*B[a,b]
M=A0*(1/s)
print('A0 rebuilt exactly via Arb block assembly',flush=True)
def hnormsquare(X): return adj(X)*H*X
out={}
def check(G,label):
    G=(G+adj(G))*acb(0.5)
    arr=np.array([[complex(float(e.real.mid()),float(e.imag.mid())) for e in row] for row in G.tolist()])
    arr=(arr+arr.conj().T)*.5
    sig=float(np.linalg.eigvalsh(arr).min())*.25
    assert sig>0
    L=asmat(np.linalg.cholesky(arr-sig*np.eye(D)))
    E=G-L*adj(L)-I*acb(sig)
    E2=sum((abs(e)**2 for row in E.tolist() for e in row),arb(0))
    bound=E2.upper().sqrt()
    assert bound<arb(sig),(label,bound,sig)
    out[label]=dict(sig=sig,fro=str(bound.upper()),PASS=True)
    print(label,out[label],flush=True)
lo=arb(arch['V1']['c_lo']); hi=arb(arch['V1']['c_hi']); eta=arb('1e-6')
check(H-I*acb(lo**2),'V1_lower')
check(I*acb(hi**2)-H,'V1_upper')
check(H*acb((1+eta)**2)-hnormsquare(M),'V2')
check(H*acb((1+eta)**2)-hnormsquare(Q),'V3a')
check(H*acb((arb('0.45')*(1+eta))**2)-hnormsquare(M*Q),'V3b')
json.dump(out,open(P+'/adapted_core.json','w'),indent=2)
