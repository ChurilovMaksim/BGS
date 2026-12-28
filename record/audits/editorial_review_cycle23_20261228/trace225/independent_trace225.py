#!/usr/bin/env python3
"""Independent finite TRACE225 assembly with original and radius-1e-8 inputs."""
import argparse,json,re,hashlib
from pathlib import Path
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import gcd,factorial,isqrt,floor
from flint import arb,acb,ctx
ctx.prec=192
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--disc-bundle',required=True,type=Path);p.add_argument('--wrong-window',action='store_true');p.add_argument('--wrong-growth',action='store_true');p.add_argument('--wrong-cancellation',action='store_true');a=p.parse_args()
R=a.repo;B=a.disc_bundle;E=R/'evidence/executions/20261227/legacy_batch99/spectrum-progress';LJ=R/'computations/verification/lineJ';LF=R/'computations/verification/lineF/logs'
def ck(x,m):
    if not x:raise ArithmeticError(m)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.load(open(p))
def floatq(x):return F.from_float(float(x))
def upper(x):
    y=arb(x).upper();ck(y.is_exact(),'outward upper exact');m,e=y.man_exp();return F(int(m))*F(2)**int(e)
def lower(x):
    y=arb(x).lower();ck(y.is_exact(),'outward lower exact');m,e=y.man_exp();return F(int(m))*F(2)**int(e)
def dec(x,n=18,up=True):
    t=(x.numerator*10**n+x.denominator-1)//x.denominator if up else x.numerator*10**n//x.denominator
    return str(t//10**n)+'.'+str(t%10**n).zfill(n)
# Exact authenticated inputs from tracked manifest and fresh builder snapshots.
manifest=E/'trace223_full_manifest.json';ck(sha(manifest)=='7ce674f5cadca05fd8e6a774dfb2c9a9294559736fb4127a103ef94f8fb591bc','manifest exact')
mf=load(manifest);C=mf['certificates'];ck(Counter(x['kind'] for x in C.values())==dict(rest=122,dom=6,disc=6),'full census')
tight=load(E/'tightened_existing.json')
classes=['1:3','2:1','0:1','1:2','1:5','0:3','1:0','0:2']
builders={};rows=[];norms={}
for family,x in mf['builders'].items():
    d=x['fresh_metadata_sha256'];file=E/'build_metadata'/f'{family}-{d[:12]}.json'
    ck(sha(file)==d,'fresh builder bytes '+family);info=load(file);builders[family]=info
    ck(info['trace_norm']==x['fresh_trace_norm']==load(LJ/'data/cert'/f'{family}.json')['trace_norm'],'all fresh trace norms equal historical '+family)
    ck(info['classes']==x['classes'] and list(info['classes'].values())==classes,'class map')
    norms[family]=floatq(info['trace_norm'])*(1+F(1,10**12))
ck(len(builders)==16,'16 fresh builders')
# Independent exact rational dyadic recurrence, relying on prior actual-power
# witness provenance, not output F flag or archived old spectral powers.
u=F(1,2**53);sqrt2hi=F('1.414213562373095048801688724210');ck(sqrt2hi**2>2,'sqrt2 upper')
for name,m in sorted(C.items()):
    if m['kind']!='rest':continue
    src=E/m['fresh_result_name'];ck(sha(src)==m['fresh_result_sha256'],'fresh receipt SHA')
    d=load(src);info=builders[m['family']]
    ck(d['provenance']['mid_sha256']==m['fresh_mid_sha256'] and d['provenance']['rad_sha256']==m['fresh_rad_sha256'] and d['provenance']['build_json_sha256']==m['fresh_build_json_sha256'],'raw power provenance')
    q=tight[name];ck(q['R']==m['tight_R'] and q['p']==m['tight_p'],'exact tightened selection')
    R0=F(q['R']);p0=q['p'];D=d['D'];ck(D==info['D'] and d['sector']==m['sector'],'dimension sector')
    g=sqrt2hi*(2*D+2)*u/(1-(2*D+2)*u);e=F(0);anch={};old=0
    for log in d['logs']:
        k=log['k']
        ck(k==(2*old if old else 1),'complete dyadic order')
        if old:e=2*sp*e+e*e+g*fr*fr+F(64*D*D,2**1022)
        fr=upper(log['fro']);sp=upper(log['midpoint_spectral']);ck(min(fr,sp)>=0,'positive anchors')
        anch[k]=sp+e;old=k
    ck(p0 in anch,'selected anchor exists')
    N=[F(1)]
    for k in range(1,p0+1):
        vals=[N[j]*N[k-j] for j in range(1,k)];vals.extend([anch[k]] if k in anch else [])
        N.append(min(vals))
    t=N[p0]/R0**p0;ck(t<1,'strict Neumann contraction')
    SY=sum(N[j]/R0**(j+1) for j in range(p0))/(1-t)
    pad=1+F(1,2**40);Xn=floatq(info['Xnorm'])*pad
    pert=pad*sum(floatq(info[k]) for k in ('delta1','delta2','Delta'))+upper(d['epsA'])
    P=pert*((SY+1/R0)*(1+Xn/R0)+1/R0);ck(P<1,'strict rest contour '+name)
    rows.append({'name':name,'R':str(R0),'p':p0,'strict_F_upper':dec(P,30),'contraction_upper':dec(t,30)})
ck(len(rows)==122,'all actual tightened rest radii')
# All six original dominant count certificates are retained, not replaced.
for name,m in sorted(C.items()):
 if m['kind']=='dom':
    q=m['best']
    ck(q['certified'] and q['count']==3 and upper(q['F_str'])<1,'existing certified count3')
    ck(F(q['R'])==dict(zip(['2:1','0:1','1:3'],map(F,['.8','.9','1'])))[m['class']],'original outer radius')
# Inherited Line F certified mu* and H0 inputs, not raw operator reconstruction.
f0=load(LF/'certV_eta2_a4_tight.json');sq=f0['sectors']['4'];ck(sq['certified'] and floatq(sq['F_R1'])<1 and floatq(sq['F_R2'])<1,'Line F source contours')
ck(sq['b11']=='[1.3572399242659728227708727178601298 +/- 1.85e-35] + [-1.3516424762972735896036200390941797 +/- 5.48e-35]j','exact archived center')
MSL=F('1.9154712');MSU=F('1.9154753')
mus=acb(arb('1.3572399242659728227708727178601298'),arb('-1.3516424762972735896036200390941797'));rmu=arb('2e-6')+arb('1e-30')
ck(lower(abs(mus)-rmu)>MSL and upper(abs(mus)+rmu)<MSU,'outward original µ* modulus')
TV=F('730.15');TE=F('22.94');H0=2*(TV+TE)
for name in ['certV_eta2_a0.json','certV_eta2_a2.json','certV_eta2_a4.json','certV_eta2_a4_tight.json','certV_eta2_a6.json','certE_eta2.json']:
    z=load(LF/name);ck(all(t['certified'] for t in z['sectors'].values()) and upper(z['r2'])<=1,'inherited certified rest radius')
    ck(floatq(z['trace_norm'])*(1+F(1,10**12))<(TV if name.startswith('certV') else TE),'trace norm safe direction')
ck(H0==F('1506.18'),'exact H0')
# Authenticate cycle22 final tightened receipts against previous SHA manifest.
shas={line.split('  ',1)[1]:line.split('  ',1)[0] for line in (B/'SHA256SUMS').read_text().splitlines()}
Mnew={};phase=[];thetaN=(F('1.1306888935'),F('1.1310423387'))
for name,m in sorted(C.items()):
 if m['kind']=='disc':
    f=B/f'normal-{name}-1e-8.json';ck(sha(f)==shas[f.name],'tight disc SHA')
    q=load(f);ck(q['certified'] and q['strict_count_in_disc']==1 and q['radius']=='1e-8','tight actual disc count')
    ck(q['input_hashes']==[m['fresh_build_json_sha256'],m['fresh_mid_sha256'],m['fresh_rad_sha256']],'same raw disc inputs')
    ck(floatq(q['scalar_bounds']['F_upper'])<1,'tight disc strict bound')
    z=acb(arb(q['center'][0]),arb(q['center'][1]));rad=arb('1e-8')
    Mnew[name]=[lower(abs(z)-rad),upper(abs(z)+rad)]
    if m['class']=='2:1':
        if name.startswith('V_-'):z=z.conjugate()
        t=168*(mus.arg()+z.arg());tw=2*arb.pi();k=floor(float((t/tw).mid()))
        ck(t/tw>=k and t/tw<k+1,'same exact winding integer')
        mid=t-k*tw;dr=168*((rmu/(abs(mus)-rmu)).asin()+(rad/(abs(z)-rad)).asin())
        lo=lower(mid-dr);hi=upper(mid+dr)
        ck(thetaN[0]<=lo<=hi<=thetaN[1],'directed phase interval common')
        phase.append({'disc':name,'theta':[dec(lo,22,False),dec(hi,22)],'winding_integer':k})
ck(len(Mnew)==6 and len(phase)==2,'all tighter discs and conjugate phase')
bounds={'2:1':(F('1.28359512'),F('1.28359515')),'0:1':(F('1.26243062'),F('1.26243065')),'1:3':(F('1.28371428'),F('1.28371431'))}
for name,(lo,hi) in Mnew.items():
    a0,b0=bounds[C[name]['class']];ck(a0<=lo and hi<=b0,'common pair modulus')
# Exact trigonometric interval via rational Machin and alternating Taylor.
def arctan(q,N=100):
    t=sum((-1)**j*F(1,(2*j+1)*q**(2*j+1)) for j in range(N))
    v=t+(-1)**N*F(1,(2*N+1)*q**(2*N+1));return min(t,v),max(t,v)
x,y=arctan(5);w,z=arctan(239);pi0=16*x-4*z;pi1=16*y-4*w
def cosbound(a,b):
    ck(0<=a<=b<pi0/2,'monotone cosine interval')
    def local(t):
        p=sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(25))
        e=-t**50/factorial(50);return p+e,p
    return local(b)[0],local(a)[1]
GRID=10**16
def roundout(L,U):return F(L.numerator*GRID//L.denominator,GRID),F(-((-U.numerator*GRID)//U.denominator),GRID)
co={k:roundout(*cosbound(pi0*k/7,pi1*k/7)) for k in (1,2,3)}
CW0=F('.8443062870');CW1=F('.85' if a.wrong_window else '.8443094434')
for theta_now,cw in [((F('1.130677114'),F('1.131054119')),CW0),(thetaN,CW1)]:
    ck(6*theta_now[0]>2*pi1 and 5*theta_now[1]<2*pi0,'exact six-point winding window')
    ck(cw<cosbound(theta_now[1]/2,theta_now[1]/2)[0],'strict cosine window')
# Exact cyclotomic product identity from exhaustive raw Gauss histograms in Z[z]/Phi7.
def nm(x,y):return (x*x-2*y*y)%7
def hist(t,bx,by):
    r=[0]*7
    for x,y in product(range(7),repeat=2):r[-(t*(x*x-2*y*y)+2*(bx*x+2*by*y))%7]+=1
    return r
def red(h):return tuple(h[i]-h[6] for i in range(6))
def mul7(h,k):return [sum(h[j]*k[(i-j)%7] for j in range(7)) for i in range(7)]
for t in range(1,7):
    h=hist(t,0,0);h=[h[-j%7] for j in range(7)]
    for bx,by in product(range(7),repeat=2):
        g=mul7(h,hist(t,bx,by));q=[0]*7;q[nm(bx,by)*pow(t,-1,7)%7]=49
        ck(red(g)==red(q),'exact Gaussian phase identity')
def orbit(c):
    x,y=map(int,c.split(':'));O=set()
    for _ in range(3):
        O.add((x%7,y%7));O.add((-x%7,-y%7));x,y=(3*x+4*y)%7,(2*x+3*y)%7
    return O
orbs={c:orbit(c) for c in classes}
ck(len(set.union(*orbs.values()))==48 and all(len(v)==6 for v in orbs.values()),'exact orbit partition')
def nsw(m,N=None):
    x,y=1,0
    for _ in range(m):
        x,y=x+2*y,x+y
        if N:x%=N;y%=N
    return x,y
ck(nsw(42,49)==(1,0) and all(nsw(42//q,49)!=(1,0) for q in (2,3,7)),'exact Pell order 42')
def member(m,a):
    h,y=nsw(m);ck(h%7==0 and h%2==1,'admissible Pell class')
    nu=(a//2*pow(4,-1,h))%h
    if nu%2==0:nu+=h
    ts=[(j*y)%7 for j in range(1,7) if gcd(nu+(2*h//7)*j,2*h)==1]
    ck(len(ts)==len(set(ts)) and len(ts) in (5,6) and all(ts),'unit member sets')
    return sorted(ts)
def weights(ts):
    W={};H={}
    for c,O in orbs.items():
        k0=nm(*next(iter(O)));ck(all(nm(*v)==k0 for v in O),'orbit norm invariant')
        h=[0]*7
        for t in ts:
            for bx,by in O:h[nm(bx,by)*pow(t,-1,7)%7]+=1
        H[c]=h
        if k0==0:L=U=F(len(ts)*6,49)
        elif len(ts)==6:L=U=F(6,49)
        else:
            missing=(set(range(1,7))-set(ts)).pop();k=k0*pow(missing,-1,7)%7;k=min(k,7-k)
            l,u=co[k];L=l*F(12,49);U=u*F(12,49)
        W[c]=(L,U);ck(L>0,'strict nonzero W')
    return W,H
# Exact sector cancellation, including c0F=-c4F.
sec=load(LJ/'logs/sectors_exact.json')['cases']
def conj8(c):return [c[0],-c[3],-c[2],-c[1]]
def mul8(a,b):
    r=[0]*4
    for i,j in product(range(4),repeat=2):r[(i+j)%4]+=(-1 if i+j>=4 else 1)*a[i]*b[j]
    return r
for case in (9,15,21,27):
    for sign in (2,-2):
        for s in (0,2,4,6):
            v=sec[f'{case},{sign}']['c'][str(s)]['c_times16'];ck(mul8(v,conj8(v))==[64,0,0,0],'exact coefficient norm 1/2')
    for s in (0,2,4,6):
        v=sec[f'{case},2']['c'][str(s)]['c_times16'];w=sec[f'{case},-2']['c'][str((s+4)%8)]['c_times16']
        sign=1 if s in (2,6) else -1
        if a.wrong_cancellation and case==9 and s==2:sign=-sign
        ck(v==[sign*z for z in conj8(w)],'exact leading cancellation sector')
    v=sec[f'{case},-2']['c']['0']['c_times16'];w=sec[f'{case},-2']['c']['4']['c_times16']
    ck(v==[-z for z in w],'exact Line F opposite sector signs')
top={2:{'2:1':4,'0:1':0,'1:3':6},-2:{'2:1':0,'0:1':4,'1:3':2}}
Rtop={'2:1':F('.8'),'0:1':F('.9'),'1:3':F('1')}
blocks={}
for sign in (2,-2):
 for b,c in enumerate(classes):
    Q=[]
    for s in (0,2,4,6):
        V=f'V_{sign}_s{s}';Ename=f'E_{sign}_s{s}';rv=Rtop[c] if top[sign].get(c)==s else F(tight[f'{V}_b{b}_rest']['R']);re_=F(tight[f'{Ename}_b{b}_rest']['R'])
        Q.append((rv,norms[V],re_,norms[Ename]))
    blocks[sign,c]=Q
# Both old and tightened rational constants. Strict monotone tail check covers
# each subtracted exponential, including all products in the square term.
SQ=10**70;sl=F(isqrt(2*SQ*SQ),SQ);sh=sl+F(1,SQ)
lamlo=(1+sl)**2
modes={'original':({'2:1':F('1.28359524'),'0:1':F('1.2624308'),'1:3':F('1.2837144')},F('2.4586893'),F('1.0184224'),CW0),
       'tight':({c:x[1] for c,x in bounds.items()},F('2.45868948'),F('1.02' if a.wrong_growth else '1.0184225'),CW1)}
ck(MSL*bounds['2:1'][0]>modes['tight'][1],'tight leading product')
ck(MSL*F('1.2835950326')>modes['original'][1],'original leading product')
rates={}
for mode,(MU,XI,GROW,CW) in modes.items():
    ck(GROW*(1+sh)<XI,'rigorous exponential growth lower')
    rmax=max(max(q[0],q[2]) for l in blocks.values() for q in l)
    vmax=max(max(MU.values()),rmax)
    rr=[MSU*MU['0:1']/XI,MSU*rmax/XI,vmax/XI,vmax*vmax/XI]
    ck(all(x<1 for x in rr),'all normalized competitor/error/square exponential rates strictly <1')
    ck(GROW*F(297,298)>1,'growth/m monotonic at all recorded clocks')
    rates[mode]=[dec(x,22) for x in rr]
# Table source exact decimals; preserve all original thresholds.
table={}
for line in (R/'mathematics/fixed-map/lineJ_d7_twisted_coefficient.md').read_text().splitlines():
    mt=re.match(r'\| (\d+) \|(?: yes)?\s*\| ([\d.]+) \| (\d+) \| ([\d.]+) \| (\d+) \|',line)
    if mt:
        j,w,m0,k,m1=mt.groups();table[int(j)]=(int(m0),F(k),int(m1))
ck(len(table)==28,'28 published rows')
def lower_normalized(m,W,mode):
    MU,XI,GROW,CW=modes[mode]
    def E(sign,c):return sum(rv**(m-1)*tv+re_**(m-1)*te for rv,tv,re_,te in blocks[sign,c])/6
    tops={c:MU.get(c,F(0))**m/2 for c in classes}
    eps={(sign,c):E(sign,c) for sign in (2,-2) for c in classes}
    err=sum(W[c][1]*(MSU**m*eps[sign,c]/2+H0*(tops[c]+eps[sign,c])) for sign in (2,-2) for c in classes)
    square=sum(6*(F(6,7)*sum(tops[c]+eps[sign,c] for c in classes))**2 for sign in (2,-2))
    bracket=CW*W['2:1'][0]/2-W['0:1'][1]/2*(MSU*MU['0:1']/XI)**m-err/XI**m
    u=(1-lamlo**(-m))**2
    return 4*u*bracket-2*square/XI**m
out=[]
for j,(m0,K,m1) in sorted(table.items()):
    ck(m0%168==j and m1%168==j and m1>=m0,'table clock alignment')
    W,H=weights(member(j+336,2));Wm,Hm=weights(member(j+336,-2))
    ck(all(red(Hm[c])==red([H[c][-k%7] for k in range(7)]) for c in classes),'exact sign-conjugate W')
    ck(weights(member(j+504,2))[1]==H,'exact next-period W')
    arow={'j':j,'m0':m0,'m1':m1,'K_printed':str(K),'W21_interval':[dec(W['2:1'][0],20,False),dec(W['2:1'][1],20)],'W01_interval':[dec(W['0:1'][0],20,False),dec(W['0:1'][1],20)],'original':{},'tight':{}}
    for mode,(_,_,GROW,_) in modes.items():
        C0=lower_normalized(m0,W,mode);C1=lower_normalized(m1,W,mode)*GROW**m1/m1
        ck(C0>=K and C1>=1,'published thresholds '+mode+' j='+str(j))
        arow[mode]={'K_lower_at_m0':dec(C0,24,False),'M0_margin_lower':dec(C0-K,24,False),'abs_lower_at_m1':dec(C1,24,False),'M1_margin_lower':dec(C1-1,24,False)}
    # Earlier thresholds are certified only by a strictly positive lower
    # bracket and the same monotonic tail bounds, with m>=13 cutoff.
    # Retain original printed K_j for this earlier-threshold supplement.
    es0=next(mm for mm in range(j,m0+1,168)
             if mm>=13 and lower_normalized(mm,W,'tight')>=K)
    gg=modes['tight'][2]
    es1=next(mm for mm in range(j,m1+1,168)
             if mm>=es0 and gg*F(mm,mm+1)>1
             and lower_normalized(mm,W,'tight')*gg**mm/mm>=1)
    kE=lower_normalized(es0,W,'tight')
    aE=lower_normalized(es1,W,'tight')*gg**es1/es1
    ck(es0<=m0 and es1<=m1 and kE>=K and aE>=1,'earlier verified thresholds')
    arow['earlier_with_original_K']={'M0':es0,'M1':es1,
         'strict_K_lower_at_M0':dec(kE,24,False),'strict_abs_lower_at_M1':dec(aE,24,False)}
    out.append(arow)
print(json.dumps({'phase':phase,'theta_tight':[str(x) for x in thetaN],'cos_window_tight':str(CW1),'growth_tight':str(modes['tight'][2]),'xi_tight':str(modes['tight'][1]),'inherited_mu_star':[str(MSL),str(MSU)],'H0':str(H0),'rest_rows':rows,'original_outer_counts':6,'exact_gauss_controls':294,'sector_coefficient_controls':32,'rate_uppers':rates,'rows':out,'scope':'Recomputed original+strengthened frozen d=7 per-residue sign/growth thresholds with same 6 outer counts, all 122 sourced rest power receipts redecided. No new raw matrices, no O_m control, frozen R prime or native BGS conclusion.'},indent=2))
