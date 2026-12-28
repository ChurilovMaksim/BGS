#!/usr/bin/env python3
"""Pure rational contour redecision with independent Fourier bounds and exact-radius scan; no raw products rebuilt."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,hashlib,math,decimal,numpy as np
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--analytic',type=Path,required=True);p.add_argument('--radius',type=Path,required=True);p.add_argument('--negative',choices=['disc','outer','trace','plan']);a=p.parse_args()
def ck(ok,msg):
 if not ok:raise ArithmeticError(msg)
def up(x):
 s=x.strip('[]').split('+/-');return Q(s[0].strip())+(Q(s[1].strip()) if len(s)>1 else 0)
def lo(x):
 s=x.strip('[]').split('+/-');return Q(s[0].strip())-(Q(s[1].strip()) if len(s)>1 else 0)
def sqrt(x,k=50):
 n=10**k;m=math.isqrt(x.numerator*n*n//x.denominator);return Q(m,n),Q(m+1,n)
def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=a.repo/'evidence/executions/20261228/legacy_batch105/trace208-v0'
manifest=json.load(open(base/'pilot_manifest.json'));d=json.load(open(base/'V0_fresh.json'));info=json.load(open(base/'prodV.json'));vout=json.load(open(a.analytic));rout=json.load(open(a.radius))
ck(sh(base/'V0_fresh.json')==manifest['result_sha256'],'actual fresh receipt hash')
ck(sh(base/'certificate.log')==manifest['execution_log_sha256']['certificate.log'],'actual fresh execution log hash')
ck([json.loads(x) for x in (base/'certificate.log').read_text().splitlines() if x.startswith('{')]==[d['deflation'],*d['logs']],'actual fresh ordered log')
ck(sh(base/'prodV.json')==d['build_hash'],'actual build JSON hash')
ck(sh(base/'V0_fresh.reflector.npy')==d['deflation']['reflector_sha256'],'actual reflector hash')
ck(tuple(info[k] for k in ('typ','s','eta','K0','rho','beta','K','K2','Nmax','Rmax','D','prec','gamma','lami'))==('V',-1,'2',2,'0.85','3.5',30,24,150,40,6762,128,38,32),'original metadata')
ck(rout['V']['raw_sha256']==d['radius_hash'],'actual V radius matched')
D=d['D'];q=d['deflation'];w=np.load(base/'V0_fresh.reflector.npy',allow_pickle=False);ck(w.shape==(D,) and w.dtype==np.complex128 and np.isfinite(w).all(),'finite reflector')
ta=Q.from_float(float.fromhex(q['tau_hex']));nw=sum(Q.from_float(float(z.real))**2+Q.from_float(float(z.imag))**2 for z in w);ck(0<ta<=4 and Q(1,2)<nw<9,'reflector domain')
dev=abs(ta*nw-2);ck(dev<1,'invertible reflector');Hn=max(Q(1),abs(1-ta*nw));Hin=max(Q(1),1/(1-dev));kap=Hn*Hin;nwF=sqrt(nw)[1]
u=Q(1,2**53);C=Q('1.4142135623731');ck(C*C>2,'sqrt2 upper')
gc=C*(2*D+2)*u/(1-(2*D+2)*u);tiny=Q(64*D*D,2**1022)
fa,fb,u2,bw,efl,b21=[up(q[k]) for k in ('fA','fB','u2F','BwF','Efl','b21')]
errE=(1+16*u)*(ta*nwF*(gc*fa*nwF)+ta*nwF*(gc*fb*nwF))+16*u*(fa+ta*nwF*u2+fb+ta*bw*nwF)+tiny*(1+ta*nwF)**2
epsH=(efl+errE)*Hin
la,ua=sqrt(Q.from_float(q['b11_re'])**2+Q.from_float(q['b11_im'])**2)
A=vout['V'];epsA=Q(rout['V']['norm_upper_num'],rout['V']['norm_upper_den'])
new=[up(A[k]) for k in ('delta1','delta2','Delta','Xnorm')]
pad=1+Q(1,2**40);old=[Q.from_float(info[k])*pad for k in ('delta1','delta2','Delta','Xnorm')]
ck(all(x<=y for x,y in zip(new,old)),'independent analytic bounds below previous padded')
E=vout['E'];Einfo=json.load(open(a.repo/'evidence/executions/20261227/legacy_batch96/trace208/prodE.json'))
ck(all(up(E[k])<=Q.from_float(Einfo[k])*pad for k in ('delta1','delta2','Delta','Xnorm')),'E analytic bounds below previous padded')
TV=up(A['trace_norm']);TE=up(E['trace_norm']);ck(TV<Q('10672.622') and TE<Q('1106.332'),'registered trace norm')
if a.negative=='trace':ck(TV<Q('10672.621'),'negative trace bound')
pertT=sum(new[:3],epsA)+kap*(epsH+b21);X=new[3]
plan=d['plan'];logs=d['logs'];
if a.negative=='plan':logs=logs[:-1]
ck(plan==list(range(1,13))+[16,32] and [z['k'] for z in logs]==plan and d['p']==32,'ordered fresh addition-chain data')
M={};anchors={}
for row in logs:
 k=row['k'];f,s=up(row['Fro']),up(row['spectral']);ck(f>=0 and s>=0,'nonnegative norms')
 if k==1:ck(row['pair'] is None,'unit anchor');e=Q(0)
 else:
  i,j=row['pair'];ck(i+j==k and i in M and j in M,'valid addition chain')
  ei,fi,si=M[i];ej,fj,sj=M[j];e=si*ej+sj*ei+ei*ej+gc*fi*fj+tiny
 M[k]=(e,f,s);anchors[k]=s+e
N=[Q(1)]
for j in range(1,33):N.append(min(([anchors[j]] if j in anchors else [])+[N[i]*N[j-i] for i in range(1,j)]))
rn=[up(x) for x in q['row_norms']];yf=up(q['Y_fro']);ck(len(rn)>=33 and min(rn)>=0 and yf>=0,'row anchors')
el=[Q(0)]+[gc*rn[j-1]*yf+tiny for j in range(1,33)]
rows=[rn[j]+sum(el[i]*N[j-i] for i in range(1,j+1)) for j in range(32)]
def F(z,dist):
 ck(z>0 and dist>0,'positive contour separation')
 vals=[]
 for p in range(1,33):
  t=N[p]/z**p
  if t>=1:continue
  sy=sum(N[j]/z**(j+1) for j in range(p))/(1-t);sb=sum(rows[j]/z**(j+1) for j in range(p))/(1-t)
  rc=(1+sb)/dist+sy
  vals.append((pertT*((kap*rc+1/z)*(1+X/z)+1/z),p))
 ck(vals,'no convergent geometric power')
 return min(vals)
def decimal_exact_from_int(u,n):
 sign='-' if u<0 else '';s=str(abs(u)).zfill(n+1);return sign+s[:-n]+'.'+s[-n:]
def fmt(x,n=24):
 den=10**n;u=-(-x.numerator*den//x.denominator)
 return decimal_exact_from_int(u,n)
def lowerfmt(x,n=24):
 den=10**n;u=x.numerator*den//x.denominator
 return decimal_exact_from_int(u,n)
def check(R,r):
 ck(la-r>R,'disc separated from outer')
 f,p=F(R,la-R);g,q=F(la-r,r)
 return {'R':str(R),'r':str(r),'F_outer_upper':fmt(f),'F_disc_upper':fmt(g),'p_outer':p,'p_disc':q,'pass':f<1 and g<1,'mu_lower':lowerfmt(la-r),'mu_upper':fmt(ua+r)}
original=check(Q('1.5'),Q('.05'));ck(original['pass'],'original contour passes')
if a.negative=='disc':ck(check(Q('1.5'),Q('.042'))['pass'],'negative narrow-disc guard')
if a.negative=='outer':ck(check(Q('1.48'),Q('.05'))['pass'],'negative small-outer guard')
pairs=[('1.5','.045'),('1.5','.044'),('1.5','.043'),('1.5','.042'),('1.5','.041'),('1.495','.045'),('1.49','.045'),('1.485','.045'),('1.48','.045'),('1.475','.045')]
res=[check(Q(R),Q(r)) for R,r in pairs]
print(json.dumps({'original':original,'supplemental_grid':res,'input_analytic':new and {k:A[k] for k in ('delta1','delta2','Delta','Xnorm')},'trace_norm_upper':[fmt(TV),fmt(TE)],'perturbation_upper':fmt(pertT)},indent=2))
