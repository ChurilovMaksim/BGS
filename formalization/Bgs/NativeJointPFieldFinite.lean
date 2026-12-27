import Std
/-! An exact constituent Laurent cubic and 5-adic sign-comparison arithmetic.
The secular monodromy proof is analytic/algebraic and separate. -/
namespace Bgs.NativeJointPFieldFinite
set_option maxRecDepth 10000
set_option maxHeartbeats 0
abbrev CInt := Int × Int
def add (a b : CInt) : CInt := (a.1+b.1,a.2+b.2)
def mul (a b : CInt) : CInt := (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def sc (a : Int) (b : CInt) : CInt := (a*b.1,a*b.2)
abbrev L := List (Int × CInt)
def prod (a b : L) : L := a.flatMap fun p => b.map fun q => (p.1+q.1,mul p.2 q.2)
def at0 (a : L) : CInt := (a.filter fun p => p.1 == 0).foldl (fun c p => add c p.2) (0,0)
def scale (a : Int) (l : L) : L := l.map fun p => (p.1,sc a p.2)
-- Ck numerator has denominator 2, S1 numerator has denominator 2i.
def c (k : Int) : L := [(k,(1,0)),(-k,(1,0))]
def sn : L := [(1,(0,-1)),(-1,(0,1))]
def r4 : L := prod ([(0,(2,0))] ++ scale (-1) (c 7)) ([(0,(2,0))] ++ c 1)
-- 800*d=400*C7num +20*r4+r4*Snum−80
def d800 : L := scale 400 (c 7) ++ scale 20 r4 ++ prod r4 sn ++ [(0,(-80,0))]
theorem cubic_exact : at0 (prod (prod d800 d800) d800) = (-6988800,0) := by decide
theorem cubic_denominator : (6988800 : Nat)*20000=273*800^3 := by decide
theorem hop_margin : 6*77*20000 < 273*50^3 := by decide
theorem sign_unit : (2 : Nat)%5≠0 := by decide
#print axioms cubic_exact
#print axioms cubic_denominator
#print axioms hop_margin
#print axioms sign_unit
end Bgs.NativeJointPFieldFinite
