if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
"""Re-certify the new coordinate witness's RA and disk scale; exact Arb Galerkin blocks,
CA-fp residual verification under the historical classical BLAS standard model."""
import sys,json,pathlib,math,numpy as np
sys.path.insert(0,'/tmp/legacy-recheck307/N6/code')
import cert_core as C
from flint import arb,acb,acb_mat,ctx
ctx.prec=128
P=pathlib.Path('/tmp/legacy-recheck326'); REPO=pathlib.Path('/tmp/bgs-audit-main')
n8=json.load(open(P/'N8/logs/n8_cert_fam.json'));z=np.load(P/'N12/logs/adapted_norm_t0.0_k0.45.npz')
s=complex(z['s']);sf=acb(s.real,s.imag)
lf=json.load(open(REPO/'computations/verification/lineF/logs/certV_eta2_a4_tight.json'))['sectors']['4']
assert lf['certified']
# Direct certified Line F disk, with source decimal-center enclosure (rounding radius margin included).
b11=acb(arb('1.3572399242659728227708727178601298','1.85e-35'),arb('-1.3516424762972735896036200390941797','5.48e-35'))
mus=arb(n8['mu_minus_s']);rad=arb('2e-6')
dist=abs(b11-sf); assert rad+dist<mus
print('true pole disk bound', (rad+dist).upper(),'inherited mus',mus,flush=True)
# Rebuild exact, coordinate-independent A0.
D=C.D;A=acb_mat(D,D)
for (i,n),(j,B) in C.blocks.items():
    w=C.wa(4,n);i0=C.idx[i]*C.K;j0=C.idx[j]*C.K
    for a in range(C.K):
        for b in range(C.K):A[i0+a,j0+b]+=w*B[a,b]
x=np.array([[complex(float(e.real.mid()),float(e.imag.mid())) for e in row] for row in A.tolist()])
errA=sum((abs(A[i,j]-acb(complex(x[i,j])))**2 for i in range(D) for j in range(D)),arb(0)).upper().sqrt()
print('A0 exact input frobenius radius',errA.upper(),flush=True)
# Rigorous positive accumulation with explicit gamma, avoid unverified BLAS norm.
u=2.0**-53
def g(k):return k*u/(1-k*u)
def Fupper(X):
    v=float(np.sum(X.real*X.real+X.imag*X.imag,dtype=np.float64))
    assert math.isfinite(v) and v>=0
    return math.nextafter(math.sqrt(v/(1-g(3*X.size+10))+1e-280)*(1+4*u),math.inf)
def U(v):return arb(math.nextafter(float(v),math.inf))
I=np.eye(D,dtype=complex);NG=512;rc=arb('0.6')
Rmax=arb(0); maxResidual=arb(0); samples=[]
for k in range(NG):
    zA=sf+rc*(2*arb.pi()*acb(0,1)*k/NG).exp()
    zf=complex(float(zA.real.mid()),float(zA.imag.mid()))
    M=zf*I-x; Y=np.linalg.inv(M); prod=M@Y; R=I-prod
    fm=U(Fupper(M));fy=U(Fupper(Y));fp=U(Fupper(prod));fr=U(Fupper(R))
    dz=abs(zA-acb(zf))
    # input block radius, scalar z conversion, diagonal subtraction rounding
    eM=errA+arb(D).sqrt()*dz+arb(2*u)*(arb(D).sqrt()*abs(acb(zf))+U(Fupper(x)))
    # standard complex-dot model, conservative Frobenius multiplication bound
    eprod=arb(2).sqrt()*arb(g(2*D+2)) * fm*fy
    esub=arb(2*u)*(arb(D).sqrt()+fp)
    res=fr+eprod+esub+eM*fy
    assert res<arb('0.5'),(k,res)
    rv=fy/(1-res)
    Rmax=max(Rmax,rv.upper(),key=lambda a:float(a.upper()))
    maxResidual=max(maxResidual,res.upper(),key=lambda a:float(a.upper()))
    samples.append(dict(k=k,residual=str(res.upper()),resolvent=str(rv.upper())))
    if k%64==0:print(k,'Rmax',Rmax,flush=True)
h=arb.pi()*rc/NG;assert h*Rmax<1
Rwhole=Rmax/(1-h*Rmax)
assert Rwhole<arb(n8['RA_Gamma']), (Rwhole,n8['RA_Gamma'])
print('new centered contour RA',Rwhole.upper(),'below inherited bound',n8['RA_Gamma'],flush=True)
json.dump(dict(s=[s.real,s.imag],disk_upper=str((rad+dist).upper()),mus_old=n8['mu_minus_s'],A0_radius=str(errA.upper()),sample_max=str(Rmax),max_residual=str(maxResidual),RA_whole_upper=str(Rwhole.upper()),RA_old=n8['RA_Gamma'],samples=samples),open(P/'coord_bridge.json','w'),indent=2)
