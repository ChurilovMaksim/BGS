import Lean

/-! Finite real-algebraic steps in the compressibility/defect argument,
not a formalization of ergodic decomposition or stochastic compactness. -/
namespace Bgs.PhysicalZeroFrequencyDefectFinite

theorem centered_square (a b : Rat) : (a-b)^2=a*a-2*a*b+b*b := by grind

theorem variance_total (u m h : Rat) (h1 : u=h+m*m) : u-m*m=h := by grind

theorem positive_missing (a b c : Rat) (h1 : a=b+c) (h2 : 0≤c) : b≤a := by grind

theorem hidden_budget (m v d b : Rat) (hv : 0≤v)
 (h : v+m*d≤m*b) : m*d≤m*b := by grind

def squarePrefix : Nat → Nat
 | 0 => 0
 | n+1 => squarePrefix n+(n+1)^2

/-- Exact triangular-Fejer Parseval coefficient sum after multiplication
by 6K², also underlying the continuum factor 2/3. -/
theorem square_prefix_value (n : Nat) :
 6*squarePrefix n=n*(n+1)*(2*n+1) := by
 induction n with
 | zero => rfl
 | succ n ih =>
   simp only [squarePrefix]
   rw [Nat.mul_add,ih]
   grind

theorem two_sided_normalization (a b r : Rat) : (2*a+2*b)*r=2*((a+b)*r) := by grind

theorem zero_offdiag_mode (b n : Nat) (h : b ≤ n) : n-b+b=n := by omega

theorem spectral_defect_upper (z m w : Rat) (hz : z≤m) (hw : 0≤w) :
 z*w≤m*w := Rat.mul_le_mul_of_nonneg_right hz hw

theorem triangular_test (x b c : Rat) :
 (b-x)*c=b*c-x*c := by grind

theorem cluster_square (m : Nat) : m*m+m=m*(m+1) := by grind

theorem one_copy_baseline (v b : Rat) (h : v=8/3+b) : v-8/3=b := by grind

theorem even_defect_spectrum (x y : Rat) : (x+y)+(x-y)=2*x := by grind

end Bgs.PhysicalZeroFrequencyDefectFinite
