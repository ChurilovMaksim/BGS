if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
# Independent exact interval arithmetic for the source's quantitative budgets.
from fractions import Fraction as F
from mpmath import iv
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'bgs_f_november'))
from research.coefficients import raw_symbol
iv.dps=45
cs=raw_symbol()
sym=[]
for (a,b),(r,i) in cs.items():
 sym.append((a,b,iv.sqrt(r*r+i*i)/4000))
S=sum(c for a,b,c in sym); assert S.b<iv.mpf('1.2')
for width in [iv.mpf(0),iv.mpf(1)/8]:
 Y=[]; DY=[]
 for j in (0,1):
  Y.append(sum(abs((a,b)[j])*c*iv.exp(2*iv.pi*width*(abs(a)+abs(b))) for a,b,c in sym))
  DY.append(sum(2*iv.pi*abs((a,b)[j])*(abs(a)+abs(b))*c*iv.exp(2*iv.pi*width*(abs(a)+abs(b))) for a,b,c in sym))
 assert max(z.b for z in Y)<(20 if width==0 else 60000)
 assert max(z.b for z in DY)<(1000 if width==0 else 4000000)
 print('strip',width,'norms',Y,DY)
assert cs[(0,1)]==(200,-20) and cs[(1,0)]==(-12,-16) # raw physical hopping coefficient? check below
