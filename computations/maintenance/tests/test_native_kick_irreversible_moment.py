"""Exact Fourier replay of the actual kick transition's asymmetric moment."""
import unittest
import sympy as s
from collections import defaultdict

class NativeKickIrreversibleMoment(unittest.TestCase):
    def test_exact_rational_fourier_moment(self):
        I=s.I; R=s.Rational
        r={0:s.Integer(1),1:R(1,2),-1:R(1,2),7:-R(1,2),-7:-R(1,2),6:-R(1,4),-6:-R(1,4),8:-R(1,4),-8:-R(1,4)}
        c={}
        for k in range(-9,10):
            c[k,0]=r.get(k,s.Integer(0))/10+(r.get(k-1,0)-r.get(k+1,0))/(200*I)+R(int(abs(k)==7),2)-R(int(k==0),10)
        for k,v in r.items():
            b=(-1)**abs(k)*v
            c[k,-1]=b*(-3+4*I)/1000
            c[k,1]=b*(-3-4*I)/1000
        c={k:s.expand(v) for k,v in c.items() if v!=0}
        d=defaultdict(lambda:s.Integer(0))
        for (k,l),v in c.items():
            for (p,q),w in c.items():d[k+p,l+q]+=v*w
        d={k:s.expand(v) for k,v in d.items()}
        neg_st=lambda v:(-3*v[0]-2*v[1],-4*v[0]-3*v[1])
        i12=s.expand(sum(c.get(neg_st(v),0)*w for v,w in d.items()))
        i21=s.expand(sum(d.get(neg_st(v),0)*w for v,w in c.items()))
        self.assertEqual(i12,-R(271,10**8))
        self.assertEqual(i21,-R(289,10**8))
        self.assertEqual(i12-i21,R(9,50000000))
if __name__=='__main__':unittest.main()
