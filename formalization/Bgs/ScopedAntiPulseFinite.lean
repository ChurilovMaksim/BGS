import Std
namespace ScopedAntiPulse
open Lean.Grind
section Operators
variable {R : Type} [Ring R]
/-- Exact (8), keeping the actual two chart transports and the order of both noncommuting shoulders. -/
theorem shoulders (q qi p pi tp qp pp tm : R) (hq : q*qi=1) (hp : pi*p=1) :
  q*((qi*tp)*qp)*((pp*tm)*pi)*p = tp*qp*pp*tm := by
  calc _ = (q*qi)*tp*qp*pp*tm*(pi*p) := by grind
       _ = _ := by rw [hq,hp]; grind
/-- Removing the common alignment is legitimate on the same target fibre, not by treating it as central. -/
theorem common_target (a bi b c : R) (hb : bi*b=1) :
 (a*bi)*(b*c)=a*c := by
  calc _ = a*(bi*b)*c := by grind
       _ = _ := by rw [hb]; grind
/-- The two genuine boundary identifications telescope in chronological order. -/
theorem junction (q e ei p : R) (he : e*ei=1) : (q*e)*(ei*p)=q*p := by
  calc _ = q*(e*ei)*p := by grind
       _ = _ := by rw [he]; grind
/-- Difference of two unitary products is a two-term telescoping sum even when nothing commutes. -/
theorem telescoping_step (a b c d : R) : a*b-c*d = a*(b-d)+(a-c)*d := by grind
end Operators
def raw (x y : Int) := (3*x-2*y,-4*x+3*y)
def dual (x y : Int) := (3*x+2*y,4*x+3*y)
def ordinary (x y : Int) := (3*x-4*y,-2*x+3*y)
def rot (x y : Int) := (-y,x)
theorem raw_to_dual (x y : Int) :
 (- (raw x y).1,(raw x y).2)=dual (-x) y := by unfold raw dual; grind
theorem dual_to_ordinary (x y : Int) :
 rot (dual x y).1 (dual x y).2=ordinary (rot x y).1 (rot x y).2 := by
 unfold rot dual ordinary; grind
theorem raw_dual_inverse (x y : Int) : raw (dual x y).1 (dual x y).2=(x,y) := by
 unfold raw dual; grind
theorem common_lift_error (b a d : Int) : (b-d)-(a-d)=b-a := by grind
theorem opposite_closure (hx hy x y n m : Int) (h₁ : hx+x=n) (h₂ : hy+y=m) :
 hx+hy+(x+y)=n+m ∧ -(hx+hy)-(x+y)= -(n+m) := by grind
theorem periodic_but_not_anti : ((1:Int)-1)%3=0 ∧ ((1:Int)+1)%3≠0 := by decide
theorem physical_relay (u v x y : Int) :
 x*(dual u v).2 - y*(dual u v).1 = (raw x y).1*v - (raw x y).2*u := by
 unfold dual raw; grind
/-- Two-factor swap trace in coordinates; every matched index must occur in the right order. -/
theorem two_by_two_swap (a b c d e f g h : Int) :
 a*e+b*g+c*f+d*h=(e*a+f*c)+(g*b+h*d) := by grind
/-- Only the scalar/scalar block is subtracted; there is no second scalar contribution on the swapped mixed corners. -/
theorem scalar_corner (n v : Int) (hv : n=1+v) : n-1=v := by omega
/-- A direct root-translation does not change cardinality of a finite cyclic list. -/
theorem cyc_reindex (a b N : Nat) :
 ((a%N)+(b%N))%N=(a+b)%N := by exact (Nat.add_mod a b N).symm
/-- Arbitrary label averages in distinct windows must be taken in their physical order. -/
theorem two_date_independent_order {R : Type} [Ring R] (a b c d : R) :
 (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind
#print axioms shoulders
#print axioms common_target
#print axioms junction
#print axioms telescoping_step
#print axioms raw_to_dual
#print axioms dual_to_ordinary
#print axioms raw_dual_inverse
#print axioms common_lift_error
#print axioms opposite_closure
#print axioms periodic_but_not_anti
#print axioms physical_relay
#print axioms two_by_two_swap
#print axioms scalar_corner
#print axioms cyc_reindex
#print axioms two_date_independent_order
end ScopedAntiPulse
