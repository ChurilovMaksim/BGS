if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse,json,math,hashlib
from pathlib import Path
from flint import arb,acb,ctx
ctx.prec=160
p=argparse.ArgumentParser(description='TRACE223/225 exact fresh phase guard; no dense products')
p.add_argument('--positive-disc',required=True,type=Path)
p.add_argument('--negative-disc',required=True,type=Path)
p.add_argument('--line-f-disc',required=True,type=Path)
a=p.parse_args()
expected=(
 'bc913ec3f1562d521a4c52149e195a697a336afefd14da648fd0544a03c2eedb',
 'ccf6bd5e9b5617da1ae6379bc6b7d048a96167acb82f76d6be3bba64b2309814',
 'c77348b666be93769dc02b940d3bfa357d5c593fac27a550868c2362b2795db1',
)
for path,sha in zip((a.positive_disc,a.negative_disc,a.line_f_disc),expected):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha, f'unreviewed receipt: {path}'
    print('SHA256',sha,path.name)
lf=json.load(a.line_f_disc.open())['sectors']['4'];assert lf['certified']
assert lf['F_R1']<1 and lf['F_R2']<1
# The exact frozen center and padded radius are the original assemble_v2.py values;
# the Line F receipt identifies the same b11 center and certified 2e-6 disk.
assert '1.3572399242659728227708727178601298' in lf['b11']
assert '-1.3516424762972735896036200390941797' in lf['b11']
m=acb(arb('1.3572399242659728227708727178601298'),arb('-1.3516424762972735896036200390941797'))
rm=arb('2e-6')+arb('1e-30');tw=2*arb.pi()
assert abs(m)+rm<arb('1.9154753')
assert arb('2.4586893')/(1+arb(2).sqrt())>arb('1.0184224')
cs=[]
for sign,path in ((1,a.positive_disc),(-1,a.negative_disc)):
    d=json.load(path.open())['best'];assert d['certified'] and d['count_in_disc']==1 and arb(d['F_str'])<1
    assert d['r']=='1e-7';z=acb(*d['center']);r=arb(d['r'])
    # Negative-sector selected representative is rotated conjugate by a cubic
    # root of unity (exact source TRACE223 antiunitary/eigen-orbit law).
    # The 168-step phase is invariant under any cube-root rotation, so conjugation
    # alone suffices here. Align the displayed centers only for separate diagnostics.
    w=z if sign==1 else z.conjugate()
    cs.append(z)
    c=168*(m.arg()+w.arg());k=math.floor(float((c/tw).mid()));assert c/tw>k and c/tw<k+1
    th=c-tw*k;u=168*((rm/(abs(m)-rm)).asin()+(r/(abs(w)-r)).asin())
    lo,hi=th-u,th+u
    assert lo>arb('1.130677114') and hi<arb('1.131054119')
    assert 6*lo>tw and 0<hi<arb.pi() and (hi/2).cos()>arb('0.8443062870')
    # Check spacing itself permits both target signs in any 6 successive steps:
    # maximum complementary circular gap max(theta,2pi−5theta)≤theta when 6theta≥2pi.
    assert 5*hi<tw and tw-5*lo<hi
    xi=(abs(m)-rm)*(abs(w)-r);assert xi>arb('2.4586893')
    print('signed',sign,'theta',lo.lower(),hi.upper(),'xi',xi.lower())
# Check the chosen representative of the − orbit matches a cube-root rotated
# conjugate center to tighter than the full two disk radius (diagnostic consistency,
# not proof of the exact antiunitary symmetry). Actual symmetry is source premise.
omega=acb(arb('-0.5'),-arb(3).sqrt()/2)
assert abs(cs[1]-omega*cs[0].conjugate())<arb('1e-12')
print('both strict phase, growth, six-step and c_win guards PASS (conservative wider interval; Line F and exact symmetry premises)')
