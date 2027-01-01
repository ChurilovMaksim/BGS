import Std
/-! Exact finite arithmetic of the coherent even-tag polarization.
    This file does not formalize the complex, asymptotic or Fock/DPP conclusions. -/
namespace EvenTagInverse
def p22 (r : Int) : Int := 1+4*r+r^2
def p42 (r : Int) : Int := 1+8*r+6*r^2
def p222 (s : Int) : Int := s^2+20*s+46
def p422 (s : Int) : Int := s^2+16*s+34

theorem pair_elimination (r : Int) : 6*p22 r-p42 r=5+16*r := by
  unfold p22 p42
  grind

theorem pair_rigid (r : Int) (h : p22 r=6) (h' : p42 r=15) : r=1 := by
  have t := pair_elimination r
  omega

theorem triangle_elimination (s : Int) : p222 s-p422 s=4*s+12 := by
  unfold p222 p422
  grind

theorem triangle_rigid (s : Int) (h : p222 s=90) (h' : p422 s=70) : s=2 := by
  have t := triangle_elimination s
  omega

theorem six_only_false_root : p222 (-22)=90 ∧ p422 (-22)≠70 := by decide
theorem four_only_false_root : p22 (-5)=6 ∧ p42 (-5)≠15 := by decide
def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n
theorem multiplicity_counts :
  384+2*160+2*8=fac 6 ∧ 20736+2*9216+2*576=fac 8 := by decide
theorem signed_square_elimination (u v b₆ b₈ a₆ a₈ : Int) :
  (b₆+a₆*(u+v)+(u^2+v^2))-(b₈+a₈*(u+v)+(u^2+v^2))
     = b₆-b₈+(a₆-a₈)*(u+v) := by grind
#print axioms pair_elimination
#print axioms pair_rigid
#print axioms triangle_elimination
#print axioms triangle_rigid
#print axioms six_only_false_root
#print axioms four_only_false_root
#print axioms multiplicity_counts
#print axioms signed_square_elimination
end EvenTagInverse
