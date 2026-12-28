if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import sys,json,math,pathlib,numpy as np
sys.path.insert(0,'/tmp/legacy-recheck307/N6/code')
import cert_core as C
from flint import arb,acb,acb_mat,ctx
ctx.prec=128
P=pathlib.Path('/tmp/legacy-recheck326')
c=json.loads(open(P/'fresh_test.log').readline());N8=json.load(open(P/'N8/logs/n8_cert_fam.json'));z=np.load(P/'N12/logs/adapted_norm_t0.0_k0.45.npz')
s=complex(z['s']);sa=acb(s.real,s.imag);D=C.D
ac=lambda x:acb(complex(x))
asmat=lambda X:acb_mat(X.shape[0],X.shape[1],[ac(v) for v in X.ravel()])
a=acb_mat(D,D)
for (i,n),(j,B) in C.blocks.items():
    w=C.wa(4,n);i0=C.idx[i]*C.K;j0=C.idx[j]*C.K
    for p in range(C.K):
        for q in range(C.K):a[i0+p,j0+q]+=w*B[p,q]
pv=asmat(z['Phi'].reshape(-1,1));ps=asmat(z['psi'].reshape(1,-1))
norm=lambda X:sum((abs(e)**2 for row in X.tolist() for e in row),arb(0)).sqrt()
npv=norm(pv);nps=norm(ps);r=norm(a*pv-pv*sa);l=norm(ps*a-ps*sa)
RA=arb(N8['RA_Gamma'])
ER=RA*r;EL=RA*l
# Stored proof bounds are far larger than actual exact Arb residual-derived projector bounds.
assert ER<arb(c['ER']) and EL<arb(c['EL'])
inner=abs((ps*pv)[0,0]);den=inner-nps*ER
assert den>0 and den>arb(c['den1'])
# Same true core eigenvalue, not just old approximate s; spectral projection argument:
# (a_core-s) psi_A Phi = psi_A (A0-s) Phi; ||psi_A|| <= ||psi||+EL.
core_gap=(nps+EL)*r/den
assert core_gap<arb('1e-12')*abs(sa)/2
xs=arb(N8['Xn'])/(abs(sa)-core_gap)
assert xs<arb(c['xs'])
# Normalization by true full pole: direct b11 disk ensures inherited mus contains it.
b11=acb(arb('1.3572399242659728227708727178601298','1.85e-35'),arb('-1.3516424762972735896036200390941797','5.48e-35'))
true_gap=arb('2e-6')+abs(sa-b11)
mu_lower=abs(sa)-true_gap
stored_float=abs(s)-N8['mu_minus_s']; stored_tail=arb(abs(s))*(1+arb(2)**-50)*(1-arb(2)**-50)-arb(N8['mu_minus_s'])*(1+arb(2)**-40)
assert arb(stored_float)<mu_lower and stored_tail<mu_lower
assert arb(stored_float)<abs(sa)-core_gap
out=dict(residual_right=str(r.upper()),residual_left=str(l.upper()),ER_upper=str(ER.upper()),EL_upper=str(EL.upper()),den_lower=str(den.lower()),core_gap_upper=str(core_gap.upper()),xs_upper=str(xs.upper()),xs_stored=c['xs'],true_mu_lower=str(mu_lower.lower()),stored_mu_float=stored_float,stored_tail_mu_lower=str(stored_tail))
print(json.dumps(out,indent=2));json.dump(out,open(P/'coord_residual.json','w'),indent=2)
