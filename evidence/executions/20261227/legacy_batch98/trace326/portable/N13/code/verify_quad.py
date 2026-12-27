if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json,math,pathlib
from flint import arb,ctx
ctx.prec=192
P=pathlib.Path('/tmp/legacy-recheck326')
q=json.load(open(P/'N13/logs/b2_quad.json')); B=json.load(open(P/'N13/logs/b_arb.json'))
assert q['b2_ok']
# Use exact decimal eta, kappa; outward one ulp to include binary64 scalar sums.
U=lambda x:arb(math.nextafter(float(x),math.inf))
L=lambda x:arb(math.nextafter(float(x),-math.inf))
eta=arb('1e-6'); Lip=U(B['Lip_H']); L2=U(B['L2']); nP=U(q['nP']); nPl=L(q['nP_lo']); g=U(q['g']); ps=U(q['psi_dual']); om=U(q['one_minus_psiPhi'])
def norm2(a,b,c,d):
    p=a*a+c*c;r=b*b+d*d;s=a*b+c*d
    return ((p+r+((p-r)**2+4*s*s).sqrt())/2).sqrt()
def bound(t):
    da=U(q['da'])+t*U(q['eps0'])*(1+om)
    tau1=om*nP*(1+(1+eta)**2)+(1+eta)*U(q['MPhi_minus_Phi'])
    a=1+da;b=nP*(U(q['c1'])*t+U(q['psiM_minus_psi']));c=(U(q['b1'])*t+tau1)/nPl;d=arb('.45')*(1+eta)**2+U(q['b2'])*t
    x1=nP*ps*L2*t*t/2;x2=(1+eta)*L2*t*t/2+(1+eta)*Lip*t*om*nP
    return (norm2(a,b,c,d)*(1+2*g*ps).sqrt()+(x1*x1+x2*x2).sqrt())/(1-2*g*ps).sqrt()
C=arb(4260); c0=arb('1.01e-12'); t=arb('1e-9'); lim=arb(1)/256
assert bound(t)<1+c0
count=0; margin=1+c0-bound(t)
while True:
    t2=t*arb('1.0005')
    done=t2.upper()>=lim
    if done:t2=lim
    lhs=bound(t2);rhs=1+c0+C*t*t
    assert lhs<rhs,(count,t,lhs,rhs)
    if (rhs-lhs).lower()<margin.lower(): margin=rhs-lhs
    count+=1
    if done:break
    t=t2
print('fresh small-t quadratic uniform real interval PASS; cells',count,'lower margin',margin.lower())
print('bound(0)',bound(arb(0)),'bound(1/256)',bound(lim))
json.dump(dict(cells=count,margin=str(margin.lower()),bound_zero=str(bound(arb(0))),bound_end=str(bound(lim)),constant='1+1.01e-12+4260*t^2'),open(P/'fresh_quad_partition.json','w'),indent=2)
