"""Independent rational beta-integral evaluation of TRACE1026 §3, not native V_N."""
from fractions import Fraction as F
from math import comb,factorial
from collections import defaultdict
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

def add(p,q,scale=F(1)):
    for e,c in q.items():p[e]+=scale*c

def beta_piece(A,B,above):
    """Polynomial in u of integral v^A*(u-v)^B*min(v,1), 0<=v<=u."""
    p=defaultdict(F,{A+B+2:F(factorial(A+1)*factorial(B),factorial(A+B+2))})
    if above:
        for j in range(B+1):
            c=F((-1)**j*comb(B,j));a=A+j+2;b=A+j+1
            # subtract integral_{1}^{u} (v-1)v^(A+j) u^(B-j)
            p[B-j+a]-=c/a;p[B-j+b]+=c/b;p[B-j]+=c/a-c/b
    return p

def per_grade(k):
    out=[]
    for above in (False,True):
        p=defaultdict(F);pref=F(factorial(k-1));
        for l in range(1,k):
            b=k-l
            I=(F(2,k+1)-F(((-1)**l+(-1)**b)*factorial(l)*factorial(b),factorial(k+1)))/(l*b)
            if l>=2 and b>=2:
                p[k-3]+=pref*I*F(comb(2*l-2,l-1)*comb(2*b-2,b-1),2*factorial(k-3))
            for h in range(l):
                for d in range(b):
                    if h+d==0:continue
                    coeff=F(comb(l+h-1,h)*comb(b+d-1,d),factorial(l-1-h)*factorial(b-1-d)*factorial(h+d-1))
                    add(p,beta_piece(k-2-h-d,h+d-1,above),pref*I*coeff)
        beta=F(2**(k+1)-2,k*(k+1));p[k-2 if above else k-1]+=beta
        out.append(p)
    alpha=1-F(7*k,100);cut=1/alpha;result=F(0)
    for left,right,sgn in ((F(5,4),F(3,2),1),(F(3,2),F(7,4),-1)):
        weight={2:16*(1-6*sgn)**2,3:128*sgn*(1-6*sgn),4:256}
        for p,a,b in ((out[0],left,min(right,cut)),(out[1],max(left,cut),right)):
            if a>=b:continue
            for e,c in p.items():
                for f,w in weight.items():
                    n=e+f+1;result+=c*alpha**e*w*(b**n-a**n)/n
    return result

def reference():return {k:per_grade(k) for k in range(2,15,2)}
ROOT=Path(__file__).resolve().parents[3]
REPLAY=ROOT/'computations/verification/native_uncharged_two_cycle_cue.py'
EXPECTED_TOTAL=F('27381743899773272054625050396072346760153988634671/17466212353992450048000000000000000000000000000')

class TwoCycleCUE(unittest.TestCase):
    def test_symbolic_replay_equals_independent_rational_beta_integrals(self):
        expected=reference()
        self.assertEqual(expected[2],F(361,60))
        self.assertEqual(sum(expected.values()),EXPECTED_TOTAL)
        data=subprocess.check_output([sys.executable,str(REPLAY)],cwd=ROOT,text=True,timeout=90)
        rows={}
        for line in data.splitlines():
            name,value,_=line.split();rows[name]=F(value)
        self.assertEqual(rows,{str(k):v for k,v in expected.items()} | {'total':EXPECTED_TOTAL})

    def test_corrupted_grade_fails_under_normal_and_optimized(self):
        source=REPLAY.read_text()
        old=' if res != S.Rational(EXPECTED[k]) or res <= 0:'
        self.assertIn(old,source)
        corrupt=source.replace(old,' res += 1\n'+old,1)
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'corrupt.py';path.write_text(corrupt)
            for flags in ([],['-O']):
                with self.subTest(flags=flags):
                    result=subprocess.run([sys.executable,*flags,str(path)],cwd=ROOT,capture_output=True,text=True,timeout=30)
                    self.assertNotEqual(result.returncode,0)
                    self.assertIn('disagrees with exact independent reference',result.stderr)

    def test_corrupted_total_fails_under_optimized(self):
        source=REPLAY.read_text()
        old='if total != EXPECTED_TOTAL:'
        self.assertIn(old,source)
        corrupt=source.replace(old,'total += 1\n'+old,1)
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'corrupt_total.py';path.write_text(corrupt)
            result=subprocess.run([sys.executable,'-O',str(path)],cwd=ROOT,capture_output=True,text=True,timeout=90)
        self.assertNotEqual(result.returncode,0)
        self.assertIn('disagrees with exact source reference',result.stderr)

if __name__=='__main__': unittest.main()
