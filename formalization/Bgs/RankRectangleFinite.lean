import Std
/-! Exact algebraic identity underlying the all-free duration graph.
No analytic pole/growth estimate, geometry or physical spectral approximation. -/
namespace Bgs.RankRectangleFinite

theorem graph_decomposition (r l k A B C D : Rat) (h : k = l+r) :
    l*A^2*B + (r+1)*A*B^2 - k*A*B*(C+D) + r*A*C*D + (l-1)*B*C*D =
    (l*A+(r+1)*B)*(A*B-C*D)-k*(A*B*(C+D)-C*D*(A+B)) := by
  grind

theorem numerator_product_difference (x T U : Rat) :
    (1-x*T)*(1-x*U)-(1-x)*(1-x*T*U) = x*(1-T)*(1-U) := by
  grind

theorem matched_relation (R A B C D : Rat) (hc : R*C*D=A*B) :
    R*(A*B-C*D)=R*A*B-A*B := by grind

theorem reciprocal_bracket (A B C D a b c d : Rat)
    (ha : A*a=1) (hb : B*b=1) (hc : C*c=1) (hd : D*d=1) :
    A*B*C*D*(c+d-a-b)=A*B*(C+D)-C*D*(A+B) := by
  grind

theorem cutoff_reciprocal_numerator (x I J : Rat) :
    I*(1-x*((1:Rat))) + J*(1-x) - (1-x) - I*J*(1-x) =
      -(1-x)*(1-I)*(1-J) := by
  grind

theorem separate_monomial_numerator (x T U I J : Rat) :
    I*(1-x*T)+J*(1-x*U)-(1-x)-I*J*(1-x*T*U) =
      -(1-I)*(1-J) + x*(1-I*T)*(1-J*U) := by
  grind

theorem no_independent_poles_numerator
    (r l k A B C D R : Rat) (hk : k=l+r) (hc : R*C*D=A*B) :
    R*(l*A^2*B+(r+1)*A*B^2-k*A*B*(C+D)+r*A*C*D+(l-1)*B*C*D) =
    (l*A+(r+1)*B)*(R*A*B-A*B)-k*(R*A*B*(C+D)-A*B*(A+B)) := by
  rw [graph_decomposition r l k A B C D hk]
  grind

/-- Ratio of normalized reciprocal-binomial beta factor after a one-step
power change. Factorials are kept as exact integers before rational division. -/
def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

theorem beta_step_numerator (i j : Nat) :
    fact (i+1)*fact j*(j+1) = (i+1)*fact i*fact (j+1) := by
  simp [fact,Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]

end Bgs.RankRectangleFinite
#print axioms Bgs.RankRectangleFinite.graph_decomposition
#print axioms Bgs.RankRectangleFinite.numerator_product_difference
#print axioms Bgs.RankRectangleFinite.matched_relation
#print axioms Bgs.RankRectangleFinite.reciprocal_bracket
#print axioms Bgs.RankRectangleFinite.cutoff_reciprocal_numerator
#print axioms Bgs.RankRectangleFinite.separate_monomial_numerator
#print axioms Bgs.RankRectangleFinite.no_independent_poles_numerator
#print axioms Bgs.RankRectangleFinite.beta_step_numerator
