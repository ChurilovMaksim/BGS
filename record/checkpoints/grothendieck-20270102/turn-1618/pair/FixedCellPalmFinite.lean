import Std.Tactic

-- Two-date Bernoulli designated-success integral, multiplied by 2.
-- The miss weights p,q and success weights a,b sum to the same unit.
theorem two_date_palm (p q a b : Int) (hp : p+a=1) (hq : q+b=1) :
  (2*a*q+a*b)+(2*b*p+a*b)=2*(1-p*q) := by
  grind

-- Three-date polynomial derivative partition: 6 times the exact integral.
theorem three_date_palm (p q r a b c : Int)
    (hp : p+a=1) (hq : q+b=1) (hr : r+c=1) :
  (6*a*q*r+3*a*(b*r+q*c)+2*a*b*c)+
  (6*b*p*r+3*b*(a*r+p*c)+2*a*b*c)+
  (6*c*p*q+3*c*(a*q+p*b)+2*a*b*c)=6*(1-p*q*r) := by
  grind

#print axioms two_date_palm
#print axioms three_date_palm
