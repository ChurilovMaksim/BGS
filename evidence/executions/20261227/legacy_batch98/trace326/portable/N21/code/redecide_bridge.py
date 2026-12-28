if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import pathlib,json,math
from flint import arb,ctx
ctx.prec=160
P=pathlib.Path('/tmp/legacy-recheck326')
d=json.load(open(P/'coord_bridge.json'));assert [r['k'] for r in d['samples']]==list(range(512))
U=lambda s:math.nextafter(float(arb(s).upper()),math.inf)
Rm=arb(max(U(r['resolvent']) for r in d['samples']))
rn=arb(max(U(r['residual']) for r in d['samples']))
assert rn<arb('.5')
h=arb.pi()*arb('.6')/512;assert h*Rm<1
R=Rm/(1-h*Rm)
assert R<arb(d['RA_old'])
print('strict redecision of all 512 printed outward values; Rmax',Rm,'RA full',R.upper(),'old',d['RA_old'])
# All derived source constants preserved including tight lower pole.
assert arb(d['disk_upper'])<arb(d['mus_old'])
