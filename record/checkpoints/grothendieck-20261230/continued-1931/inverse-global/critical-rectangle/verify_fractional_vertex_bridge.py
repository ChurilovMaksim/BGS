#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
import sys,argparse,json,numpy as np
from scipy.linalg import expm
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify_critical_fractional_rectangle as r
from verify_critical_fractional_rectangle import CO,L,TAU,flow,geom,opnorm,require,bare,weyl

def shifted_quantize(n,a,xi,bad=False):
    Q=a.shape[0];co=np.fft.fft(np.fft.ifft(a,axis=1),axis=0)/Q
    us=np.arange(-Q//2,Q-Q//2);j=np.arange(n)
    base=np.exp(2j*np.pi*j[:,None]*us[None,:]/n);out=np.zeros((n,n),complex)
    for l in us:
        shift=np.exp(((-1 if bad else 1)*2j*np.pi)*(us*xi[0]-l*xi[1]))
        val=base@(co[us%Q,l%Q]*shift*np.exp(2j*np.pi*us*l/(2*n)))
        out[j,(j+l)%n]+=val
    return out

def test(n,J,a,b,bad):
    Li=np.array([[3,4],[2,3]],float);v=Li@a;w=Li@b;z=np.sqrt(n)*v;d=np.sqrt(n)*w
    W={k:weyl(n,*k).toarray() for k in CO};M=bare(n)
    def U(x):
        v=L@x;A=sum(c*np.exp(2j*np.pi*np.dot(k,v)/n)*W[k] for k,c in CO.items())
        return expm(1j*n*TAU*A)@M
    def Uc(x,p):
        P=np.eye(n,dtype=complex);v=x.copy()
        for _ in range(p):P=U(v)@P;v=L@v
        return P
    def G(x):return weyl(n,-int(x[1]),int(x[0])).toarray()
    # Genuine real fractional mismatch in an exact shifted-symbol network.
    x=np.array([.31,-.42]);z0=np.array([2,-1]);rr=np.array([.137,-.29]);l=2
    y=np.linalg.matrix_power(L,l)@x+z0+rr;Ti=G(z0)@Uc(x,l)
    Tip=G(L@z0)@Uc(x,l+1);correct=U(y if bad=='incoming' else y-rr)@Ti
    ei=opnorm(Tip-correct);require(ei<1e-10,'false fractional incoming slide mismatch')
    D=lambda x,w:U(x+w)@U(x).conj().T
    de=opnorm(D(y+d,z)@D(y,z).conj().T-U(y+d+z)@U(y+d).conj().T@U(y)@U(y+z).conj().T)
    require(de<1e-10,'false fractional neighboring-center rectangle identity')
    theta=geom(J,a,b);rows=[]
    for xover in [(.17,-.23),(-.31,.19)]:
        x=n*np.array(xover);xi=(L@x)/n;xi[1]=-xi[1]
        P=U(x+z+d)@U(x+d).conj().T@U(x)@U(x+z).conj().T
        Q=shifted_quantize(n,np.exp(1j*theta),xi,bad=='base');err=opnorm(P-Q)
        rows.append(dict(base_over_n=list(xover),operator_error=err))
    return dict(n=n,slide_error=ei,rectangle_identity_error=de,arbitrary_base_errors=rows)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--bad',choices=['incoming','base'],default='');a0=p.parse_args();a=np.array([.22,.11]);b=np.array([-.16,.19]);J=flow(192,[a,b,a+b],32)[2:6]
    out=[test(n,J,a,b,a0.bad) for n in [41,81,161,321]]
    require(max(x['operator_error'] for x in out[-1]['arbitrary_base_errors'])<.7*max(x['operator_error'] for x in out[0]['arbitrary_base_errors']),'false uniformly translated rectangle phase')
    # Wrong-base sign must also fail the absolute calibrated upper margin at n=321.
    require(max(x['operator_error'] for x in out[-1]['arbitrary_base_errors'])<.02,'false uniformly translated rectangle phase')
    if a0.bad:raise RuntimeError('negative control did not fail as intended')
    print(json.dumps(dict(tau_nonliteral=TAU,cases=out),indent=2))
