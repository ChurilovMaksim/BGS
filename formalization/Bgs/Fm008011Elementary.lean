import Mathlib.Tactic

/-! Historical finite algebra kernels only.
No p-adic extensions, transcendence, cyclotomic exhaustion, matrix
eigenbasis minors, Roy bound or full discriminant theorem are proved here.
-/
namespace Bgs.Fm008011Elementary

/-- FM-008: an unequal residue occupancy pair can be balanced with strictly
fewer pairs. Multiplication by 2 removes the binomial denominators. -/
theorem balance_pair (a b : ℤ) (h : b + 2 ≤ a) :
    (a-1)*(a-2)+(b+1)*b < a*(a-1)+b*(b-1) := by
  nlinarith

/-- FM-008: exact range of the diagonal weight increment. -/
theorem valuation_increment (r : ℚ) (h0 : 0 ≤ r) (h1 : r ≤ 1/2) :
    1/4 ≤ 3/4-r ∧ 3/4-r ≤ 3/4 := by
  constructor <;> linarith

/-- FM-010: Pell norm flips sign for multiplication by 1+sqrt(2). -/
theorem pell_step (u v : ℤ) :
    (u+2*v)^2-2*(u+v)^2 = -(u^2-2*v^2) := by ring

/-- FM-010: odd Pell norm makes the scalar diagonal factor 2u^2. -/
theorem pell_odd_diagonal (u v : ℤ) (h : u^2-2*v^2 = -1) :
    u^2+2*v^2-1 = 2*u^2 := by linarith

/-- FM-010: even Pell norm makes the scalar diagonal factor 4v^2. -/
theorem pell_even_diagonal (u v : ℤ) (h : u^2-2*v^2 = 1) :
    u^2+2*v^2-1 = 4*v^2 := by linarith

/-- FM-010: explicit margin in raw frequency coefficient orbit. -/
theorem coefficient_margin : (9:ℚ)/20-14/125=169/500 := by norm_num

/-- FM-009, FM-010 companion: elementary prime-power factor inequality
behind the universal odd-order bound phi(n)^2 >= n. The remaining
multiplicative number-theoretic argument is not formalized by this lemma. -/
theorem odd_prime_factor_squared (p : ℤ) (hp : 3 ≤ p) :
    p ≤ (p-1)^2 := by nlinarith [mul_nonneg (show 0 ≤ p-3 by linarith)
      (show 0 ≤ p-1 by linarith)]

end Bgs.Fm008011Elementary
