import Mathlib

/-! Finite algebra identities only; no formalization of inner winding,
projection differential operators, weak-law passage, or Tonelli bounds. -/
namespace Bgs.NativeMovingBlaschkeFinite

theorem beta_first_exponent (kap p N : ℝ) :
    -kap*p*(p+N-1)+kap*p*N+kap*p*p=kap*p := by ring

theorem beta_convolution_exponent (kap p k N : ℝ) :
    -kap*p*(p+N-1)+kap*p*(p-1-k)+kap*p*N+kap*p*k=0 := by ring

theorem beta_tail_exponent (kap p N : ℝ) :
    -kap*p*(p+N-1)+kap*p*(p+N-1)=0 := by ring

theorem stoploss_difference (p k : ℤ) :
    max 0 (p-k)-max 0 (k-p)=p-k := by
  simp only [max_def]
  split_ifs at * <;> omega

theorem pair_flux_cancel (i j q : ℝ) :
    (i-j)*q+(j-i)*q=0 := by ring

theorem moving_counter_mean (t : ℝ) :
    (1/2)*0+(1/4)*t+(1/4)*(4-t)=1 := by ring

theorem laplace_branch_equivalence (x y b h : ℝ) (hh : b^2-h^2 ≠ 0) :
    x+h^2*(x-y)/(b^2-h^2)=y+b^2*(x-y)/(b^2-h^2) := by
  field_simp
  ring

end Bgs.NativeMovingBlaschkeFinite
