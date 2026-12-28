#!/usr/bin/env python3
"""Independent verified rank-one local inverse disc count on actual Line J data."""
import argparse,json,hashlib,math,os,time
from pathlib import Path
import numpy as np
import scipy.linalg as la
import scipy.sparse.linalg as spla
from flint import arb,acb,ctx
ctx.prec=192
p=argparse.ArgumentParser()
p.add_argument('--manifest',required=True,type=Path)
p.add_argument('--case',required=True)
p.add_argument('--prefix',required=True,type=Path)
p.add_argument('--radius',default='1e-7')
p.add_argument('--out',required=True,type=Path)
p.add_argument('--require-negative',action='store_true')
a=p.parse_args();started=time.monotonic()
def ck(x,msg):
    if not x:raise ArithmeticError(msg)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        while s:=f.read(1<<22):h.update(s)
    return h.hexdigest()
ck(sha(a.manifest)=='7ce674f5cadca05fd8e6a774dfb2c9a9294559736fb4127a103ef94f8fb591bc','exact full input manifest')
m=json.load(open(a.manifest))['certificates'][a.case]
ck(m['kind']=='disc' and m['sector'] in range(8),'disc record scope')
b=m['sector'];pre=str(a.prefix);files=[Path(pre+'.json'),Path(pre+f'_b{b}_mid.npy'),Path(pre+f'_b{b}_rad.npy')]
expected=[m['fresh_build_json_sha256'],m['fresh_mid_sha256'],m['fresh_rad_sha256']]
for path,h in zip(files,expected):ck(sha(path)==h,'actual raw SHA '+path.name)
info=json.load(open(files[0]));ck(info['classes'][str(b)]==m['class'] and info['D']==1980,'actual family metadata')
A=np.load(files[1],allow_pickle=False);rad=np.load(files[2],allow_pickle=False)
ck(A.dtype==np.complex128 and rad.dtype==np.float64 and A.shape==rad.shape==(1980,1980),'exact array dimensions')
ck(np.isfinite(A).all() and np.isfinite(rad).all() and (rad>=0).all(),'finite positive radii')
D=A.shape[0];U=arb(2)**-53;tiny=arb('1e-140');inflate=1+arb('1e-7')
def f(x):return arb(float(x))
def fup(x):return math.nextafter(float(x.upper()),math.inf)
def flo(x):return math.nextafter(float(x.lower()),-math.inf)
def cc(x):return acb(f(x.real),f(x.imag))
def gam(n):
    return arb(2).sqrt()*(2*n+2)*U/(1-(2*n+2)*U)
def fro(x):
    # Positive squares plus sum/sqrt, standard IEEE model; include absolute underflow guard.
    # 8 real-operation count per complex component gives gamma <1e-7 for D<=1980.
    n=x.size
    ck(8*n*U/(1-8*n*U)<arb('1e-7'),'norm rounding allowance')
    val=np.sqrt(np.vdot(x,x).real)
    ck(np.isfinite(val) and val>=0,'finite norm')
    return f(val)*inflate+tiny
epsA=fro(rad);del rad
c0=complex(*m['best']['center']);C=cc(c0);r=arb(a.radius);ck(r>0,'positive radius')
# Eigensolver generates arbitrary candidate, no accuracy assumption.
rng=np.random.default_rng(20261228)
ev,vv=spla.eigs(A,k=8,which='LM',tol=1e-12,maxiter=20000,v0=rng.normal(size=D)+1j*rng.normal(size=D))
i=int(np.argmin(abs(ev-c0)));v=vv[:,i].copy()
# One exact reflector H=I−tau w w*: arbitrary float w and tau.
alpha=-np.exp(1j*np.angle(v[0]))*np.linalg.norm(v)
w=v.copy();w[0]-=alpha
tau=float(2.0/np.vdot(w,w).real);ck(0<tau<8 and np.isfinite(w).all(),'reflector finite')
ta=f(tau);s=sum((f(z.real)**2+f(z.imag)**2 for z in w),arb(0))
q=1-ta*s;ck(abs(q)>arb('.5'),'reflector invertible')
hn=arb.max(arb(1),abs(q));hi=arb.max(arb(1),1/abs(q));kap=hn*hi
nw=fro(w)
def left(M):
    # M exact binary64 input. Bound g=w* M roundoff and outer/sub.
    g=w.conj()@M;O=tau*np.outer(w,g);Y=M-O
    nM=fro(M);ng=fro(g);nY=fro(Y)
    local=abs(ta)*nw*(gam(D)*nw*nM+tiny)+16*U*(abs(ta)*nw*ng+nM+nY)+tiny
    return Y,local
def right(M,tau_=tau,track=True):
    g=M@w;O=tau_*np.outer(g,w.conj());Y=M-O
    if not track:return Y
    nM=fro(M);ng=fro(g);nY=fro(Y)
    local=abs(ta)*nw*(gam(D)*nw*nM+tiny)+16*U*(abs(ta)*nw*ng+nM+nY)+tiny
    return Y,local
HA,el=left(A);del A
# Approximate H inverse to create B, then B is arbitrary exact binary64 matrix.
# Certification uses independent residual HA−BH, not accuracy of this step.
tinv=float(tau/(tau*np.vdot(w,w).real-1));B=right(HA,tau_=tinv,track=False)
BH,er=right(B)
E=HA-BH
eSub=4*U*(fro(HA)+fro(BH)+fro(E))+tiny
eSim=(fro(E)+eSub+el+er)*hi
del HA,BH,E
l=cc(B[0,0]);b12=np.ascontiguousarray(B[:1,1:]);b21=fro(B[1:,:1]);Y=np.ascontiguousarray(B[1:,1:]);del B
Dy=D-1
sep=abs(l-C);ck(sep<r,'scalar root inside requested disc')
# Q=cI−Y is exact; Qf is rounded only on diagonal. X arbitrary approximate inverse.
Q=-Y.copy();ix=np.arange(Dy);Q[ix,ix]+=c0
qerr=4*U*(arb(Dy).sqrt()*abs(C)+fro(Y))+tiny
X=la.inv(Q,overwrite_a=False,check_finite=False)
ck(np.isfinite(X).all(),'finite candidate center inverse')
normX=fro(X);normQ=fro(Q)
M=Q@X;R=np.eye(Dy,dtype=np.complex128)-M
rho=fro(R)+gam(Dy)*normQ*normX+qerr*normX+4*U*(fro(M)+arb(Dy).sqrt()+fro(R))+tiny
ck(rho<1,'Neumann center inverse residual')
RYc=normX/(1-rho)
bX=b12@X
bXbound=fro(bX)+gam(Dy)*fro(b12)*normX+tiny
BRc=bXbound/(1-rho)
ck(r*RYc<1,'center inverse extends to entire disc')
Ry=RYc/(1-r*RYc);Br=BRc/(1-r*RYc);Rl=1/(r-sep)
Rc=Rl*(1+Br)+Ry
# Line J original full-operator extension: same conservative source pad,
# explicit similarity and triangular lower-left perturbations.
PAD=1+arb(2)**-40
Xn=f(info['Xnorm'])*PAD
pert=sum((f(info[k])*PAD for k in ('delta1','delta2','Delta')),arb(0))+epsA
pertT=pert+kap*(eSim+b21)
zmin=(abs(C)-r)*(1-arb(10)**-13);ck(zmin>0,'nonzero original disc')
fullR=(kap*Rc+1/zmin)*(1+Xn/zmin)+1/zmin
F=pertT*fullR
passed=bool(F<1)
if a.require_negative:ck(not passed and F>1,'negative smaller disc strict guard failure')
else:ck(passed,'strict full nonzero homotopy')
reflector_path=a.out.with_suffix('.reflector.npy');np.save(reflector_path,w,allow_pickle=False)
out={'reflector_sha256':sha(reflector_path),'reflector_tau':tau,'reflector_norm2_lower':flo(s),'reflector_norm2_upper':fup(s),'reflector_file':reflector_path.name,'case':a.case,'input_hashes':expected,'class':m['class'],'D':D,'center':[c0.real,c0.imag],'radius':a.radius,'abs_lower':flo(abs(C)-r),'abs_upper':fup(abs(C)+r),'candidate_eigenvalue':[float(ev[i].real),float(ev[i].imag)],'scalar_lambda':[float(l.real.mid()),float(l.imag.mid())],'strict_count_in_disc':1 if passed else None,'certified':passed,
     'scalar_bounds':{'r':a.radius,'sep_upper':fup(sep),'hn_upper':fup(hn),'hi_upper':fup(hi),'kappa_upper':fup(kap),'eps_sim_upper':fup(eSim),'b21_upper':fup(b21),'epsA_upper':fup(epsA),'qerr_upper':fup(qerr),'normX_upper':fup(normX),'normQ_upper':fup(normQ),'inverse_residual_upper':fup(rho),'bX_upper':fup(bXbound),'RYc_upper':fup(RYc),'BRc_upper':fup(BRc),'Ry_upper':fup(Ry),'Br_upper':fup(Br),'Rlambda_upper':fup(Rl),'Rcore_upper':fup(Rc),'Xnorm_upper':fup(Xn),'pert_upper':fup(pert),'pertT_upper':fup(pertT),'zmin_lower':flo(zmin),'fullR_upper':fup(fullR),'F_upper':fup(F)},
     'scope':'Actual Line J original raw interval core, independent rank-one disc homotopy via direct local inverse witness. Standing classical IEEE complex BLAS/math input-tail bounds, not formal Lean or bare/fixed-pin asymptotic.'}
a.out.write_text(json.dumps(out,indent=2)+'\n')
print(a.case,a.radius,'F=',fup(F),'inverse residual',fup(rho),'similarity residual',fup(eSim),'seconds',round(time.monotonic()-started,3),flush=True)
