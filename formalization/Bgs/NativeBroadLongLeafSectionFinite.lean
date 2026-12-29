import Std
/- Finite arithmetic kernels for b1ea4272. No asymptotic or analytic
   universal gap is claimed to be formalized here. -/
namespace BGS.NativeBroadLongLeafSectionFinite

/-- Two local area factors pay the two square-kernel volume denominators. -/
theorem crossingKernelVolume (a b : Nat) :
    ((a*a)*(b*b))*(b*b) = (a*a)*((b*b)*(b*b)) := by
  ac_rfl

/-- Moving feasible occupation weight toward a larger eigenvalue cannot
    decrease the linear objective in the rank-rounding optimization. -/
theorem weightedExchange (a b k t : Nat) (hab : a≤b) (ht : t≤k) :
    a*k ≤ a*(k-t)+b*t := by
  have h := Nat.mul_le_mul_right t hab
  have e : a*k = a*(k-t)+a*t := by
    rw [← Nat.mul_add, Nat.sub_add_cancel ht]
  omega

/-- Once top-rank mass dominates purity, the squared rounding error has
    the same deficit bound, without a rank multiplier. -/
theorem rankRounding (den purity top : Nat)
    (hp : purity≤den) (ht : purity≤top) :
    den+purity ≤ 2*top+(den-purity) := by omega

/-- Factored projective ray defect bound: 1-c squared uses 1+c ≤2. -/
theorem projectiveDefect (a b : Nat) (h : a≤b) :
    (b-a)*(b+a) ≤ (b-a)*(2*b) := by
  have e : b+a≤2*b := by omega
  exact Nat.mul_le_mul_left (b-a) e

/-- The arithmetic exponent budgets of δ=N^-(K-κ), T=N^(K-2κ). -/
theorem scalingBudget (K k : Nat) (h : 2*k≤K) :
    K-(K-k)=k ∧ (K-k)-(K-2*k)=k ∧ K-(K-2*k)=2*k := by omega

/-- The two conditional variances and distance between means dominate
    the corresponding averaged-mean deficit (cleared denominators). -/
theorem commonMeanDeficit (a b d : Nat) :
    2*(a+b)+d≤2*(a+b+d) := by omega

end BGS.NativeBroadLongLeafSectionFinite
