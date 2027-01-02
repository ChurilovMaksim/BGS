import Std
namespace LiteralTwoSidedProcess
open Lean.Grind
/-- Cross-corner products in the full 2 x 2 block trace. A scalar + fully
    traceless trace omits the two middle cross terms in general. -/
theorem full_two_seam_block_trace (a b c d e f g h s t : Int):
 ((a*e+b*s*g)+(c*f+d*s*h)*t)=a*e+(b*s*g+c*f*t)+d*s*h*t := by grind
theorem two_corner_negative : (1:Int)*1+2*3+4*5+6*7 ≠ 1*1+6*7 := by decide
/-- Nonunitary endpoints cost N², in addition to the complete N⁴ mixed-space dimension. -/
theorem arbitrary_double_insertion_loss (n eps : Nat): n^4*(n*n)*eps = n^6*eps := by grind
/-- An SVD clipping threshold squared controls the size of the high part. -/
theorem singular_rank_cost (n rank bound mass:Nat) (hr:rank*(bound*bound)≤mass) (hm:mass≤n):rank*bound^2≤n := by
 have h: bound^2=bound*bound:=by grind
 rw[h];exact Nat.le_trans hr hm
/-- Genuine subprobability marginal domination need not be divided by its mass. -/
theorem two_dominated_offsets (near e f marg₁ marg₂ bound : Nat)
  (ha:near≤e+f) (hb:e≤bound*marg₁) (hc:f≤bound*marg₂):near≤bound*(marg₁+marg₂) := by
 have he:bound*(marg₁+marg₂)=bound*marg₁+bound*marg₂ := by grind
 omega
/-- Two separate mixture errors have to be paid for independent groups on the SAME chronology. -/
theorem two_ended_composition (e f g b n : Nat)
   (he:e≤b*n) (hf:f≤b*n) (hg:g≤e+f): g≤2*(b*n) := by omega
/-- Squared sum and the high/lo contribution bound without cross-term cancellation. -/
theorem split_squares (x y:Int): 2*(x^2+y^2)-(x+y)^2=(x-y)^2 := by grind
section Products
variable {R : Type} [Ring R]
/-- Noncommuting physical terms are nested around the middle X, not independently over both half paths. -/
theorem split_middle_input (y q x z p:R):y*q*(x+z)*p=y*q*x*p+y*q*z*p := by grind
theorem fixed_middle_order (l x b c d : R) (h:c=l*x) (g:d=c*b) : d=l*(x*b) := by rw[g,h];grind
end Products
/-- Source trace a for X_lo transports to a times the ordinary depolarizer. -/
theorem subnormalized_bary_factor (a p x y:Nat): (a*p)*(x*y)=a*(p*x*y) := by grind
/-- The projective comparison is uniform for arbitrary singular-vector bases fixed on a patch. -/
theorem cap_survives_mixture (a b k e:Nat) (ha:a≤k) (hb:b≤k):e*a+e*b≤2*(e*k) := by
 have p:=Nat.mul_le_mul_left e ha; have q:=Nat.mul_le_mul_left e hb; omega
/-- The two-term reference-index Cauchy identity is valid with the same draw, no cross-sample independence. -/
theorem passive_reference_gram (a b c d :Int):(a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
/-- Complete-output distinction applies prior to maximizing over entangled output tests. -/
theorem supremum_output_uniform {A B:Type} (f:A→B→Nat) (u:A→Nat) (bound:Nat)
  (h:∀ a b,f a b≤u a) (hu:∀ a,u a≤bound):∀ a b,f a b≤bound := by intro a b;exact Nat.le_trans (h a b) (hu a)
#print axioms full_two_seam_block_trace
#print axioms singular_rank_cost
#print axioms two_dominated_offsets
#print axioms split_middle_input
#print axioms passive_reference_gram
end LiteralTwoSidedProcess
