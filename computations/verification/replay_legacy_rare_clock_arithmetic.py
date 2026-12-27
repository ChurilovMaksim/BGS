if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
if __name__ == '__main__':
    D=10**80
    for n in range(26,30):
        N=41**n
        assert N<D and N**5*10**12<845**2*D**2*(D-N)
    assert (1-F(3,1000)**2)*F(16*2228,1681)>F(212,10)
    assert -(-7925304600)>0>-108944361120
    assert 300**2<100000
    print('Four exact one-Abel rational guards, canonical floor, sign labels and denominator margin PASS.')
