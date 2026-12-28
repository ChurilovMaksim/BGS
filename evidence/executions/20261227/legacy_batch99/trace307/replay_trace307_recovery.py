if not __debug__:raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import argparse,sys,json,math,hashlib,zipfile,pathlib
from fractions import Fraction
import numpy as np
from collections import Counter
from flint import arb,acb,ctx
ctx.prec=160
parser=argparse.ArgumentParser(description="Replay TRACE307 robust historical coordinate and fresh core disk bounds. Requires the independently certified N21 journal and matching freshly regenerated N12 inputs.")
parser.add_argument("--repo", required=True, type=pathlib.Path, help="BGS checkout with exact historical tracked receipt inputs")
parser.add_argument("--fresh-jsonl", required=True, type=pathlib.Path, help="certified independent N21 full replay journal")
parser.add_argument("--adapted-npz", required=True, type=pathlib.Path, help="matching regenerated N12 adapted_norm_t0.0_k0.45.npz")
parser.add_argument("--aops-npz", required=True, type=pathlib.Path, help="matching regenerated N12 a_ops.npz")
args=parser.parse_args()
repo=args.repo.resolve(strict=True)
fresh=args.fresh_jsonl.resolve(strict=True)
old=repo/'computations/verification/lineN15/logs/c3_mid.jsonl'
assert old.is_file()
assert args.adapted_npz.is_file() and args.aops_npz.is_file()
# Display provenance for the caller to compare against the verified generator manifest.
# Hash streaming rather than allocating the large matrix archive.
expected=('c9589061fc40d05b44c1f9b98282c437988341c67cb92a25ceb73e825d99d978','56946112b01b589f7327975a506f9ee0c91ba5f0e27f6d0b940ab5cc3dd55f3a','a382df3a0733749d9aee4666226a43b891cb3fcf160feda5e7f13e7e27d54df7')
for path,digest in zip((fresh,args.adapted_npz,args.aops_npz),expected):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(2**20),b''): h.update(block)
    print('INPUT_SHA256', h.hexdigest(), path.name,flush=True)
    assert h.hexdigest()==digest, f'unreviewed input witness: {path.name}'

rows=[json.loads(l) for l in open(fresh)]; arch=[json.loads(l) for l in open(old)]
key=lambda r:(r['kind'],r['name'],r['h'],r['s'],r['G'],tuple(r['e']))
am={key(r):r for r in arch}
fr=[r for r in rows if key(r) in am]
assert len(arch)==len(fr)==len(am)==1560 and len({key(r) for r in fr})==1560
assert Counter(r['kind'] for r in fr)==dict(pair=1350,short=200,single=5,single_eps=5)
assert all(r[z]['conv']['n']==am[key(r)][z]['n'] for r in fr for z in 'AB')
assert len(rows)==3660 and all(math.isfinite(r[z]['conv']['rad']) and r[z]['conv']['rad']>=0 for r in fr for z in 'AB')
up=lambda x:arb(math.nextafter(float(x), math.inf))
# Exact archival receipt identity (not an independent reproduction of the old vector values).
receipt=json.load(open(repo/'evidence/executions/20261101/lineNgas/receipt.json'))['sha256']
paths=['computations/verification/lineN16/logs/conv_vec_replay.out',
       'computations/verification/lineN15/code/conv.py',
       'computations/verification/lineN12/code/a_ops.py',
       'computations/verification/lineN12/code/f_adapted.py',
       'computations/verification/lineN15/logs/c3_mid.out',
       'computations/verification/lineN12/logs/adapted_norm_t0.0_k0.45.json']
for name in paths:
    assert hashlib.sha256((repo/name).read_bytes()).hexdigest()==receipt[name]
line=(repo/paths[0]).read_text().splitlines()[0].split()
log=dict(zip(line[::2],line[1::2]))
assert arb(log['er'])<arb('2e-11') and arb(log['el'])<arb('2e-11') and arb(log['den'])>arb('.15328')
c3=(repo/paths[4]).read_text().splitlines()[0].split()
rt=arb(c3[c3.index('RADT')+1]);assert rt<arb('5e-17')
st=json.load(open(repo/paths[5]))['s']
assert st==[1.357239924265973,-1.3516424762972736]
# Fresh physical vectors: tiny arrays only; exact binary64 entry norm in Arb.
cache=args.adapted_npz
with np.load(cache) as z:
    norm=lambda q:sum((abs(acb(complex(v)))**2 for v in q.flat),arb(0)).sqrt()
    nphi=norm(z['Phi']);npsi=norm(z['psi'])
    assert nphi>arb('.999') and npsi>arb(1) and npsi<arb(7)
    assert complex(z['s'])==complex(1.3572399242659734,-1.3516424762972734)
# Stream one 495x495 block at a time through vector norm, never initialize large matrices.
# Standard CA-fp norm error for 245025 binary64 complex entries is far below 1e-8.
npz=args.aops_npz
with np.load(npz) as z: C=z['COEF0']; rad_float=float(z['RAD'])
u=arb(2)**-53
with zipfile.ZipFile(npz) as z,z.open('MS.npy') as f:
    version=np.lib.format.read_magic(f)
    hdr=np.lib.format.read_array_header_1_0 if version==(1,0) else np.lib.format.read_array_header_2_0
    shape,order,dtype=hdr(f)
    assert shape==(61,495,495) and not order and dtype==np.dtype('complex128')
    sabs=arb(0)
    for c in C:
        vec=np.frombuffer(f.read(495*495*16),dtype=dtype)
        assert len(vec)==495*495 and np.isfinite(vec).all()
        # 8d u/(1-8du) < 1e-8, includes the dot/norm and final sqrt.
        assert 8*len(vec)*u/(1-8*len(vec)*u)<arb('1e-8')
        fro=arb(float(np.linalg.norm(vec)))*arb('1.00000001')+arb('1e-250')
        # Full fresh input_bridge checks the entry and weight midpoint bounds.
        exact_fro=(1+2*u)*fro+495*arb(rad_float)*arb('1.000000000001')+arb('1e-250')
        exact_coef=(1+2*u)*abs(acb(complex(c)))+arb('1e-250')
        sabs+=exact_fro*exact_coef
    assert f.read(1)==b''
assert sabs<60
print('original receipts hash-verified; fresh norm Phi',nphi,'psi',npsi,'weighted Frobenius cap',sabs.upper())
# Independent arithmetic slack, conditional on archived scalar residual receipts and input-generation model.
# Old normalized residual computed by conv.py is <=1e-12 from er/el<2e-11, RA>27.
# Standard complex dot gamma bound, generously inflated margins for normalization, products/subtraction.
gamma=lambda m:m*u/(1-m*u)
g61=arb(2)*gamma(63);g495=arb(2)*gamma(497)
old_asm=g61*arb('60.1')+16*u*arb('60.1')+arb('2e-15')
old_mv=g495*arb('60.1')*arb('1.00000000001')+arb('1e-13')
assert old_asm<arb('1e-11') and old_mv<arb('1e-11')
assert 28*arb('1.00000000001')*arb('2.3e-11')<arb('1e-9')
print('conditional old assembly upper',old_asm.upper(),'matvec upper',old_mv.upper(), 'total projection residual generous',28*arb('1.00000000001')*arb('2.3e-11'))

A=lambda x:arb(str(x))
# fresh recorded source s and old printed exact binary64 s (JSON roundtrips)
snew=acb(1.3572399242659734,-1.3516424762972734)
sold=acb(1.357239924265973,-1.3516424762972736)
du=(abs(snew-sold)/abs(sold)).upper()
assert du<A('3e-16')
# Since snew and sold are fixed source scalars, true exact normalization ratio.
scale=lambda n:((1+du)**n-1).upper()
def rb(r,z,mode,old_er=A('2e-11'),old_el=A('2e-11')):
    w=r[z];cv=w['conv']; mid=acb(*w['mid']);rad=up(cv['rad'])
    if mode=='new':
        return mid,rad
    # exact projection intermediate using freshly independently certified ER,EL.
    # (old-error mode uses phase align, see review)
    if mode=='invariant':
        # Conservative freshly reproduced conversion certificate's err_proj.
        # No actual s_A exact denominator conversion needed when defining invariant r^{snew}.
        return mid,rad+up(cv['err_proj'])
    if mode in ('invariant-tight','invariant-exact-pole'):
        # fresh proof direct residual bounds <2.561e-14, <1.094e-13;
        # fresh denominator >=.99999999999983 and npsi<7.
        er=A('2.561e-14');el=A('1.094e-13');den=A('.9999999999998')
        extra=(el*up(cv['F_end'])+er*up(cv['B0'])+el*er*up(cv['GA'])+(abs(mid)+rad)*7*er)/den
        rr=rad+extra.upper()
        if mode=='invariant-exact-pole':
            ds=A('6.096e-15')/(abs(snew)-A('6.096e-15'))
            rr+=((1+ds)**cv['n']-1).upper()*(abs(mid)+rr)
        return mid,rr.upper()
    if mode=='old-conditional':
        # Old unit-norm projection residual caps are independent premises.
        # phase-align left and right old/fresh using exact spectral rank-one lines.
        # Fresh normalized projection residual conservatively <=3e-14 right,1.2e-13 left,
        # each vector norm >.999 and old normalized overlap >.153.
        ev=2*(old_er+A('3e-14'));ew=2*(old_el+A('1.2e-13'))
        f=up(cv['F_end'])/A('.999')
        # fresh dual norm >=1, so B0 is a valid conservative normalised left bound.
        b=up(cv['B0'])
        # difference of normalized denominator: <=ev+ew
        extra=(ew*f+ev*b+ew*ev*up(cv['GA'])+(abs(mid)+rad)*(ev+ew))/A('.153')
        rr=rad+extra.upper()
        rr+=scale(cv['n'])*(abs(mid)+rr)
        return mid,rr.upper()
    raise AssertionError(mode)
def wdisc(r,mode,eo=A('2e-11'),el=A('2e-11')):
    a,ra=rb(r,'A',mode,eo,el);b,rb0=rb(r,'B',mode,eo,el)
    # radius of ab, then cube by exact binomial.
    p=a*b;rp=abs(a)*rb0+abs(b)*ra+ra*rb0
    w=p**3;rw=3*abs(p)**2*rp+3*abs(p)*rp**2+rp**3
    return w,rw.upper()
def total(mode,eo=A('2e-11'),el=A('2e-11')):
    one={(r['name'],int(r['kind']=='single_eps')):wdisc(r,mode,eo,el) for r in fr if r['kind'] in ('single','single_eps')}
    assert len(one)==10
    out=arb(0);mt=arb(0);num=0
    for r in fr:
      if r['kind']=='pair':
        i,j=r['name'].split('+');p,dp=wdisc(r,mode,eo,el);a,da=one[i,0];b,db=one[j,r['h']]
        mid=abs(p-a*b);out+=mid+dp+abs(a)*db+abs(b)*da+da*db;mt+=mid;num+=1
    assert num==1350
    print(mode,'er_old',eo,'el_old',el,'center',mt.upper(),'upper',out.upper(),'slack',(A('5.14476e-7')-out).lower(),flush=True)
    return out
print('fresh-old scale bound',du)
for mode in ['new','invariant','invariant-tight','invariant-exact-pole','old-conditional']:
    total(mode)
for x in ['1e-10','1e-9','1e-8','1e-7']:
    total('old-conditional',A(x),A(x))
assert total('new').upper()<A('5.14476e-7')
assert total('invariant-tight').upper()<A('5.14476e-7')

assert total('invariant-exact-pole').upper()<A('5.14476e-7')
assert total('old-conditional',A('1e-9'),A('1e-9')).upper()<A('5.14476e-7')
