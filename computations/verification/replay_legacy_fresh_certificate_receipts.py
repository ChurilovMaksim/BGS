#!/usr/bin/env python3
"""Exact scalar and byte-integrity checks of fresh certificate receipts.

This is not a fresh large-matrix calculation. Portable full commands and
raw execution boundaries are in the evidence bundles. Fail closed if
any endpoint, count, input hash, partition, or archived file is missing.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, math, re
ROOT=Path(__file__).resolve().parents[2]
E=ROOT/'evidence/executions/20261227/legacy_batch96'
def read(p):return json.loads(p.read_text())
def interval(s):
    m=re.fullmatch(r'\[([+-]?[0-9.eE+-]+)\s*\+/-\s*([0-9.eE+-]+)\]',s.strip())
    if m:
        x,y=map(F,m.groups());assert y>=0;return x-y,x+y
    x=F(s);return x,x
# Every archived digest row is checked against the exact preserved bytes.
for n in (290,295,307):
    p=E/f'trace{n}'; lines=(p/'ARCHIVE.sha256').read_text().splitlines(); assert lines
    for line in lines:
        expected,rel=line.split(maxsplit=1);q=(p/rel).resolve();assert q.is_relative_to(p.resolve()) and q.is_file();assert hashlib.sha256(q.read_bytes()).hexdigest()==expected,(n,rel)
# TRACE173 selected extreme interval subcases, padded outward exactly.
p=E/'trace173'
for name in ('fresh_000','fresh_011','hardened_000'):
    d=read(p/(name+'.json'));a=d['subcases'];assert [r['a'] for r in a]==[0,1,2,3] and all(x['valid'] for x in a)
    rho=max(F(r['rho']) for r in a)+F(1,10**7);C=sum(F(r['C']) for r in a)*F(1000001,1000000)
    assert rho<F('0.999820') and C<F('1.43e7')
# TRACE208: strict fresh E0 contour and historically matching full-array hashes.
p=E/'trace208';x=read(p/'E0_rest.json');assert x['certified'] and x['R']=='1.0' and interval(x['F_R2_str'])[1]<1
lines=(p/'verify.log').read_text().splitlines()
for fam,hist in [('E','v4_E0_rest.json'),('V','v4_V0_dom.json')]:
    prov=read(ROOT/'computations/verification/lineH/logs'/hist)['provenance']
    for tag in ('mid','rad'):assert f'{fam} {tag} {prov[tag+"_sha256"]} identical to historical' in lines
# TRACE223 exact outward common interval preserves registered growth arithmetic.
p=E/'trace223';dom=read(p/'dom.json')['best'];disc=read(p/'disc.json')['best'];rest=read(p/'rest_b0.json')
assert dom['certified'] and dom['count']==3 and interval(dom['F_str'])[1]<1
assert disc['certified'] and disc['count_in_disc']==1 and interval(disc['F_str'])[1]<1
assert F(disc['abs_lower'])>=F('1.28359503') and F(disc['abs_upper'])<=F('1.28359524')
assert F('1.9154712')*F('1.28359503')>=F('2.4586893') and F('2.4586893')/F('2.4142136')>=F('1.0184224')
assert rest['certified'] and interval(rest['F_R2_str'])[1]<1
# TRACE290 four caps, each actual run exit status.
p=E/'trace290';caps={'8V':'1.0529012','8E':'1.0519234','16V':'1.0534557','16E':'1.0529202'}
assert set((p/'runs.log').read_text().splitlines())=={f'{k} exit 0' for k in caps}
for line in (p/'check_rates.log').read_text().splitlines():
    k,x,sign,y=line.split();assert sign=='<' and F(x)<F(caps.pop(k))==F(y)
assert not caps
# TRACE295 output balls and exact rational interval coverage of the hybrid certificate.
p=E/'trace295';caps={'8V':'1.9656353','b16_schur_V_P0':'2.9413897','b16_schur_V_P1':'2.9413897','b16_schur_E_P0':'0.4474396','b16_schur_E_P1':'0.4474396','b8_schur_E':'0.4915932'}
for line in (p/'combined.log').read_text().splitlines():
    k=line.split()[0];assert interval(line.split(' bound ')[-1])[1]<F(caps.pop(k))
assert not caps
cells=[]
for name,lo,hi in [('hybrid8V.log',0,150),('hybrid8V_150_275.log',150,275),('hybrid8V_275_400.log',275,400)]:
    for line in (p/name).read_text().splitlines():
        try:r=json.loads(line)
        except ValueError:continue
        if r['kind']=='cell':
            a,b=F(r['lo']),F(r['hi'])
            if a>=F(lo,400) and b<=F(hi,400):cells.append((a,b))
cells.sort();assert len(cells)==442 and cells[0][0]==0 and cells[-1][1]==1 and all(cells[i][1]==cells[i+1][0] and cells[i][0]<cells[i][1] for i in range(len(cells)-1))
# TRACE307: evidence digest and postprocessing output, not proof equivalence.
p=E/'trace307';s=(p/'postprocess.log').read_text();assert '1560' in s and '1350' in s and '5.144750208' in s
# TRACE326/327/335: fresh D^T tail and archived aggregate in exact arithmetic.
p=E/'trace326';t=read(p/'N21/logs/tail_DT_36_60_KK16.json');f=read(ROOT/'evidence/executions/20261101/lineNgas/N21/logs/f_postC_v2.json')
assert set(t['T_by_G'])==set(map(str,range(36,61))) and t['KK']==16
up=lambda x:F(math.nextafter(x,math.inf))
tail=sum(up(t['T_by_G'][str(G)]) for G in range(37,61));rem=up(t['remainder']);box=sum(up(f['dev_by_G'][str(G)]) for G in range(16,37));low=up(f['coded_sum_abs_dev_upper_G_le_15'])
assert tail<F('1.0843e-7') and rem<F('3.1e-13') and low+box+tail+rem<F('5.0313e-6')
assert len(read(p/'fresh_samples.json'))==24
print('PASS: exact archived receipt endpoint/count/hash/partition checks; not raw full large-matrix replay.')
