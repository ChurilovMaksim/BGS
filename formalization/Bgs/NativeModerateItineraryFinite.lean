import Std
/-! Exact finite scalar kernels. The toral FUP, packet representation, Gibbs
measure, analytic estimates and BGS limits are not claimed to be formalized. -/
namespace Bgs.NativeModerateItinerary

/-- Binary complex row energy; the two row phases are +i and -i. -/
theorem shifted_binary_parseval (a b c d : Int) :
    (a-d)^2+(b+c)^2+(a+d)^2+(b-c)^2=2*(a^2+b^2+c^2+d^2) := by grind

/-- Convex binary angular loss at a quarter-turn, with normalization cleared. -/
theorem binary_loss (p q : Int) : (p+q)^2-(p^2+q^2) = 2*p*q := by grind

/-- Three-letter DFT Gram loss in the ordinary squared-distance form.
Coordinates of the three phase vectors and weights are arbitrary integers;
thus subtraction of pair losses is established before specializing to unit phases. -/
theorem three_letter_variance (a b c x y z : Int) :
 (a+b+c)*(a*x^2+b*y^2+c*z^2) - (a*x+b*y+c*z)^2
    = a*b*(x-y)^2+a*c*(x-z)^2+b*c*(y-z)^2 := by grind

/-- The area-weighted absolute-mass Cauchy bound in its two-entry base case. -/
theorem two_cell_cauchy (a b : Int) : (a+b)^2 ≤ 2*(a^2+b^2) := by
  have t : 2*(a^2+b^2) - (a+b)^2 = (a-b)^2 := by grind
  have h := Int.sq_nonneg (a-b)
  omega

/-- The same modest angular damping applies when an exterior mark leaks. -/
theorem exterior_remainder (t r e : Nat) (h : t ≤ e) : r*t ≤ r*e :=
  Nat.mul_le_mul_left r h

/-- If a rotation already has m−k forced agreements, any remaining choices
fit within mismatch budget k. -/
theorem forced_agreement (m k agree mismatch : Nat) (a : agree + mismatch = m)
     (b : m ≤ agree+k) : mismatch ≤ k := by omega

/-- Opposed hard labels for every rotation leave the union graph. -/
theorem forced_disagreement (bad k total : Nat) (b : k+1 ≤ bad)
     (c : bad ≤ total) : ¬ total ≤ k := by omega

/-- A rank-one matrix may have the full exponential norm; unit-column sum is
not inferred from rank. The constant-row binary Hadamard example is exact. -/
theorem unshifted_constant_row (p q D : Int) (s : p+q = D) : (p+q)^2=D^2 := by simp [s]

/-- Word-neighborhood degree cost composes under two successive relations. -/
theorem graph_rectangular_cost (n rows m cols : Nat) (r : n ≤ rows)
    (c : m ≤ cols) : n*m ≤ rows*cols := Nat.mul_le_mul r c

#print axioms shifted_binary_parseval
#print axioms binary_loss
#print axioms three_letter_variance
#print axioms two_cell_cauchy
#print axioms exterior_remainder
#print axioms forced_agreement
#print axioms forced_disagreement
#print axioms unshifted_constant_row
#print axioms graph_rectangular_cost
end Bgs.NativeModerateItinerary
