if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
lo,hi=Q(5828,1000),Q(5829,1000)
assert lo<3+2*Q(14142,10000)<hi
assert Q(14142,10000)**2<2<Q(14143,10000)**2
assert lo<3+2*Q(14143,10000)<hi
assert 1/hi-Q(1,20)>Q(12,100)
assert 1/lo+Q(1,20)<Q(222,1000)
assert lo-Q(1,20)>Q(577,100)
assert hi+Q(1,20)<6
assert Q(12,100)>Q(1,16) and Q(222,1000)<Q(1,4)
assert Q(577,100)>4 and 6<8
assert 384**4*10**8*15000*2*23000**9<10**63
assert Q(24,256)+Q(1,100)<Q(1,8)
assert 80**4<10**8 and 22500<23000
assert Q(1,2420)-15000*Q(1,10**65)>Q(1,2500)
print('dyadic step rational margins and Schur constant PASS; proof uses analytic estimates in supplemental review')
