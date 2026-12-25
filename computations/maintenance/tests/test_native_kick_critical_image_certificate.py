"""Exact replay of the finite critical-image separation certificate.

This checks symbolic Laurent polynomials and a prime-field resultant via
multiplication matrices. It does not prove a classical or quantum Markov gap.
"""
import unittest
import sympy as s


class NativeKickCriticalImageCertificate(unittest.TestCase):
    def test_exact_gcd_and_f101_norms(self):
        x, E = s.symbols('x E')
        I = s.I
        def c(j):
            return (x**j+x**(-j))/2
        sin = (x-x**-1)/(2*I)
        A = s.expand(c(7)+(1-c(7))*(1+c(1))/10+(1-c(7))*(1+c(1))*sin/100-s.Rational(1,10))
        B = s.expand((1+c(7))*(1-c(1))/100)
        bp = s.Poly(s.expand(x**8*B), x, extension=I)
        Cs = {}
        for u in (1,-1):
            a = s.Poly(s.expand(x**10*s.diff(A+u*B,x)),x,extension=I)
            self.assertEqual(s.gcd(bp,a).monic().as_expr(),x*x-1)
            q = a.exquo(s.Poly(x*x-1,x,extension=I)).monic()
            self.assertEqual(q.degree(),16)
            self.assertEqual(q.TC(),-1)
            for z in q.all_coeffs():
                for part in z.as_real_imag():
                    self.assertNotEqual(int(s.denom(part))%101,0)
            Cs[u]=q
        p, ii = 101, 10
        self.assertEqual(ii*ii%p,p-1)
        def mod(v):
            return int(s.numer(v))*pow(int(s.denom(v)),-1,p)%p
        def fpoly(expr,var):
            q=s.Poly(expr,var,domain=s.QQ)
            return s.Poly.from_dict({k:mod(v) for k,v in q.terms()},var,modulus=p)
        def coeffs(q):
            return [int(v)%p for v in q.all_coeffs()]
        CM={u:fpoly(s.expand(q.as_expr().subs(I,ii)),x) for u,q in Cs.items()}
        self.assertEqual(coeffs(CM[1]),[1,29,54,6,31,6,31,28,13,28,75,50,75,50,52,3,100])
        self.assertEqual(coeffs(CM[-1]),[1,72,4,56,82,56,82,78,100,78,25,100,25,100,2,46,100])
        def laurent(expr,q):
            expr=s.expand(expr.subs(I,ii));result=fpoly(0,x)
            xp=fpoly(x,x);invx=s.invert(xp,q)
            for term in expr.as_ordered_terms():
                k=int(term.as_powers_dict().get(x,0));cf=s.cancel(term/x**k)
                self.assertTrue(cf.is_Rational)
                base=xp if k>=0 else invx;k=abs(k);z=fpoly(1,x)
                while k:
                    if k&1:z=(z*base).rem(q)
                    base=(base*base).rem(q);k//=2
                result+=z*mod(cf)
            return result.rem(q)
        def normpoly(q,res):
            n=q.degree();cur=res;cols=[]
            for _ in range(n):
                cols.append([int(cur.nth(i))%p for i in range(n)])
                cur=(cur*fpoly(x,x)).rem(q)
            return fpoly(s.Matrix(list(map(list,zip(*cols)))).charpoly(E).as_expr(),E)
        F=fpoly((E-s.Rational(9,10))*(E+s.Rational(11,10)),E)
        for u,q in CM.items():
            F*=normpoly(q,laurent(A+u*B,q))
        self.assertEqual(coeffs(F),[1,27,22,12,76,84,52,22,72,94,96,87,98,59,47,16,52,82,10,2,49,40,18,22,57,77,48,12,88,22,15,59,34,8,69])
        expected={1:[1,19,62,1,10,2,73,51,79,24,90,100,58,5,92,76,37,4,63,26,82,15,77,37,9,20,67,59,4,95,20,60,95],-1:[1,7,15,48,23,28,87,49,5,91,49,66,6,15,93,74,80,41,89,20,17,11,34,20,86,40,59,10,60,71,43,7,97]}
        zeta=s.Rational(-3,5)+s.Rational(4,5)*I;zm=mod(s.expand(zeta.subs(I,ii)))
        for e in (1,-1):
            G=fpoly(1,E)
            for u,q in CM.items():
                ym=(u*zm)%p;xp=pow(ym,4*e,p)*x**3;yp=pow(ym,3,p)*x**(2*e)
                expr=A.subs(x,xp)+B.subs(x,xp)*(pow(zm,-1,p)*yp+zm/yp)/2
                G*=normpoly(q,laurent(expr,q))
            self.assertEqual(coeffs(G),expected[e])
            a,b=F,G
            while not b.is_zero:
                a,b=b,a.rem(b)
            self.assertEqual(a.degree(),0)
            self.assertEqual(int(a.TC())%p,75 if e==1 else 48)
            self.assertEqual(a.monic().as_expr(),1)


if __name__ == '__main__':
    unittest.main()
