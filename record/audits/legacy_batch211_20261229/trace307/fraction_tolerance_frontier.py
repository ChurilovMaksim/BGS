#!/usr/bin/env python3
"""Independent rational scalar redecision of TRACE307 full fresh journal and old class."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt, nextafter, inf, isfinite
from collections import Counter
import argparse,json,hashlib,zipfile,sys,struct
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('--repo',required=True,type=Path)
p.add_argument('--fresh-jsonl',required=True,type=Path)
p.add_argument('--adapted-npz',required=True,type=Path)
p.add_argument('--aops-npz',required=True,type=Path)
p.add_argument('--wrong-old-tolerance',action='store_true')
a=p.parse_args()
def ck(x,m):
    if not x:raise ArithmeticError(m)
def hashfile(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        while b:=f.read(1<<20):h.update(b)
    return h.hexdigest()
pins=['c9589061fc40d05b44c1f9b98282c437988341c67cb92a25ceb73e825d99d978','56946112b01b589f7327975a506f9ee0c91ba5f0e27f6d0b940ab5cc3dd55f3a','a382df3a0733749d9aee4666226a43b891cb3fcf160feda5e7f13e7e27d54df7']
for f,h in zip((a.fresh_jsonl,a.adapted_npz,a.aops_npz),pins):ck(hashfile(f)==h,'authenticated input '+f.name)
receipt=json.load(open(a.repo/'evidence/executions/20261101/lineNgas/receipt.json'))['sha256']
paths=['computations/verification/lineN16/logs/conv_vec_replay.out','computations/verification/lineN15/code/conv.py','computations/verification/lineN12/code/a_ops.py','computations/verification/lineN12/code/f_adapted.py','computations/verification/lineN15/logs/c3_mid.out','computations/verification/lineN12/logs/adapted_norm_t0.0_k0.45.json','computations/verification/lineN15/logs/c3_mid.jsonl']
for n in paths:ck(hashfile(a.repo/n)==receipt[n],'original source receipt '+n)
data=json.load(open(a.repo/paths[5]));sold=tuple(F.from_float(x) for x in data['s'])
ck(sold==tuple(F.from_float(x) for x in (1.357239924265973,-1.3516424762972736)),'original s exact bits')
line=(a.repo/paths[0]).read_text().splitlines()[0].split();log=dict(zip(line[::2],line[1::2]))
ck(F(log['er'])<F('2e-11') and F(log['el'])<F('2e-11') and F(log['den'])>F('.15328'),'historical scalar premises')
c3=(a.repo/paths[4]).read_text().splitlines()[0].split();ck(F(c3[c3.index('RADT')+1])<F('5e-17'),'historical intrinsic input radius')
GRID=10**70
def ceilq(x):
    ck(x>=0,'nonnegative radius')
    return F((x.numerator*GRID+x.denominator-1)//x.denominator,GRID)
def floorq(x):return F(x.numerator*GRID//x.denominator,GRID)
def sqrtlo(x):
    ck(x>=0,'sqrt argument')
    return F(isqrt(x.numerator*GRID*GRID//x.denominator),GRID)
def sqrthi(x):return sqrtlo(x)+F(1,GRID)
def cq(x):return tuple(F.from_float(float(v)) for v in x)
def complexmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def complexsub(a,b):return (a[0]-b[0],a[1]-b[1])
def norm(a):return sqrthi(a[0]*a[0]+a[1]*a[1])
def normlo(a):return sqrtlo(a[0]*a[0]+a[1]*a[1])
def up(x):
    ck(isfinite(x) and x>=0,'finite nonnegative serialized radius')
    return F.from_float(nextafter(x,inf))
def decupper(x,n=65):
    t=(x.numerator*10**n+x.denominator-1)//x.denominator
    return str(t//10**n)+'.'+str(t%10**n).zfill(n)
def declower(x,n=65):
    t=x.numerator*10**n//x.denominator
    return str(t//10**n)+'.'+str(t%10**n).zfill(n)
def smallvecnorm(x):
    S=F(0)
    for v in x.flat:
        z=complex(v);r=F.from_float(z.real);i=F.from_float(z.imag);S+=r*r+i*i
    return sqrtlo(S),sqrthi(S)
with np.load(a.adapted_npz,allow_pickle=False) as z:
    nphi=smallvecnorm(z['Phi']);npsi=smallvecnorm(z['psi']);snew=cq((complex(z['s']).real,complex(z['s']).imag))
ck(nphi[0]>F('.999') and npsi[0]>1 and npsi[1]<7,'fresh vector norm')
ck(snew==cq((1.3572399242659734,-1.3516424762972734)),'fresh s exact bits')
# Exact streamed binary-word ceilings: each absolute component times 2^32
# rounded UP by integer bit manipulation of IEEE binary64, no BLAS.
def ceil_mantissa(bits):
    exp=(bits>>52)&2047
    if exp==2047:raise ArithmeticError('nonfinite stored component')
    man=bits&((1<<52)-1)
    if exp:man|=1<<52;shift=1043-exp
    else:shift=1042
    if not man:return 0
    if shift<=0:return man<<(-shift)
    if shift>=53:return 1
    return (man+((1<<shift)-1))>>shift
u=F(1,2**53);weighted=F(0);component_count=0;normrows=[]
ck(sys.byteorder=='little','little endian parser')
with np.load(a.aops_npz,allow_pickle=False) as z:C=z['COEF0'];RAD=F.from_float(float(z['RAD']))
with zipfile.ZipFile(a.aops_npz) as z,z.open('MS.npy') as f:
    ver=np.lib.format.read_magic(f);reader=np.lib.format.read_array_header_1_0 if ver==(1,0) else np.lib.format.read_array_header_2_0
    shape,order,dtype=reader(f);ck(shape==(61,495,495) and not order and dtype==np.dtype('complex128'),'MS layout')
    for j,c in enumerate(C):
        raw=f.read(495*495*16);ck(len(raw)==495*495*16,'complete block')
        S=0
        for w in memoryview(raw).cast('Q'):
            m=ceil_mantissa(w);S+=m*m;component_count+=1
        fro=sqrthi(F(S,2**64))
        exact_fro=(1+2*u)*fro+495*RAD*F('1.000000000001')+F('1e-250')
        z=complex(c);exact_coef=(1+2*u)*norm(cq((z.real,z.imag)))+F('1e-250')
        weighted+=ceilq(exact_fro*exact_coef)
        normrows.append({'block':j,'quantized_integer_norm_square':S,'frobenius_upper':decupper(fro),'weighted_upper':decupper(exact_fro*exact_coef)})
    ck(f.read(1)==b'','no extra MS data')
ck(component_count==61*495*495*2 and weighted<60,'exact streamed weighted norm')
gamma=lambda m:m*u/(1-m*u)
old_asm=2*gamma(63)*F('60.1')+16*u*F('60.1')+F('2e-15')
old_mv=2*gamma(497)*F('60.1')*F('1.00000000001')+F('1e-13')
ck(old_asm<F('1e-11') and old_mv<F('1e-11'),'conservative old scalar margins')
projection=28*F('1.00000000001')*F('2.3e-11')
ck(projection<F('1e-9'),'old historical conditional projection')
ds=complexsub(snew,sold);du=ceilq(norm(ds)/normlo(sold));ck(du<F('3e-16'),'fresh-old normalization')
scales={n:ceilq((1+du)**n-1) for n in range(1,55)}
dsp=ceilq(F('6.096e-15')/(normlo(snew)-F('6.096e-15')))
poles={n:ceilq((1+dsp)**n-1) for n in range(1,55)}
rows=[json.loads(l) for l in a.fresh_jsonl.read_text().splitlines()]
arch=[json.loads(l) for l in (a.repo/paths[-1]).read_text().splitlines()]
def key(x):return (x['kind'],x['name'],x['h'],x['s'],x['G'],tuple(x['e']))
am={key(x):x for x in arch};fr=[x for x in rows if key(x) in am]
ck(len(rows)==3660 and len(arch)==len(am)==len(fr)==len({key(x) for x in fr})==1560,'exact row identity')
ck(Counter(x['kind'] for x in fr)==dict(pair=1350,short=200,single=5,single_eps=5),'exact member census')
ck(all(r[z]['conv']['n']==am[key(r)][z]['n'] for r in fr for z in 'AB'),'source chain lengths')
def disk(r,z,mode):
    x=r[z];v=x['conv'];c=cq(x['mid']);R=up(v['rad']);n=v['n'];ck(1<=n<=54,'window length')
    if mode=='new':return c,R
    if mode in ('invariant-tight','invariant-pole'):
        er=F('2.561e-14');el=F('1.094e-13')
        e=(el*up(v['F_end'])+er*up(v['B0'])+el*er*up(v['GA'])+(norm(c)+R)*7*er)/F('.9999999999998')
        R=ceilq(R+e)
        if mode=='invariant-pole':R=ceilq(R+poles[n]*(norm(c)+R))
        return c,R
    if mode.startswith('old-class='):
        E=F(mode.split('=')[1])
        ev=2*(E+F('3e-14'));ew=2*(E+F('1.2e-13'))
        e=(ew*up(v['F_end'])/F('.999')+ev*up(v['B0'])+ew*ev*up(v['GA'])+(norm(c)+R)*(ev+ew))/F('.153')
        R=ceilq(R+e);R=ceilq(R+scales[n]*(norm(c)+R))
        return c,R
    raise ArithmeticError('unknown mode')
def product_disk(c,R,d,T):
    e=ceilq(norm(c)*T+norm(d)*R+R*T);return complexmul(c,d),e
def wdisk(x,mode):
    c,R=disk(x,'A',mode);d,T=disk(x,'B',mode)
    p,e=product_disk(c,R,d,T)
    # Two sequential complex product disk enclosures, not author's direct cube formula.
    q,f=product_disk(p,e,p,e);return product_disk(q,f,p,e)
out=[]
for mode in ('new','invariant-tight','invariant-pole','old-class=6.45e-10','old-class=1e-9','old-class=1.7e-9','old-class=1.8e-9','old-class=1e-8'):
    singles={(x['name'],int(x['kind']=='single_eps')):wdisk(x,mode) for x in fr if x['kind'] in ('single','single_eps')}
    ck(len(singles)==10,'ten exact singleton keys')
    total=F(0);count=0
    for x in fr:
        if x['kind']!='pair':continue
        i,j=x['name'].split('+')
        p,e=wdisk(x,mode);c,d=singles[i,0];f,g=singles[j,x['h']]
        z,T=product_disk(c,d,f,g);total+=ceilq(norm(complexsub(p,z))+e+T);count+=1
    ck(count==1350,'all pair interactions')
    passed=total<F('5.14476e-7')
    ck(passed==(mode not in ('old-class=1.8e-9','old-class=1e-8')),mode+' expected strict historical cap decision')
    out.append({'mode':mode,'strict_upper':decupper(total),'cap_pass':passed,'margin_sign':1 if passed else -1,'absolute_margin_floor':declower(abs(F('5.14476e-7')-total)),'pair_count':count})
print(json.dumps({'input_sha256':pins,'current_scalar_modes':out,'fresh_norm_Phi':[declower(nphi[0]),decupper(nphi[1])],'fresh_norm_psi':[declower(npsi[0]),decupper(npsi[1])],'streamed_norm_components':component_count,'weighted_norm_upper':decupper(weighted),'streamed_blocks':normrows,'old_assembly_upper':decupper(old_asm),'old_matvec_upper':decupper(old_mv),'historical_conditional_projection_upper':decupper(projection),'normalization_delta_upper':decupper(du),'scope':'Independent Fraction scalar recertification of existing full fresh core journal and old-witness class conditional on historical scalar premises. Not old raw data recovery, complete old independent proof, H4 or BGS asymptotic.'},indent=2))
