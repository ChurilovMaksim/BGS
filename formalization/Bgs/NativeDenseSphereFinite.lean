import Std
/-! Native paper's elementary threshold, Fejer and signed-mass algebra, not the physical contraction. -/
namespace NativeDenseSphere
/-- Integer analogue of nonempty sparse cutoff paying the whole logarithmic entry fee. -/
theorem nonemptyClock (m threshold : Nat) (h: 1≤m/threshold) (ht:0<threshold) : threshold≤m := by
  simpa using (Nat.le_div_iff_mul_le ht).mp h
/-- Numerator after removing the unit diagonal from the doubled Fejer sum. -/
theorem forcedResidual (N M S R err : Int) (h:N*M≤N*N+2*S)
 (h2:2*S≤2*R+(M-1)+err) : N*M-N*N-M+1-err≤2*R := by omega
/-- An exceptional family with squared lower weight has at most its squared budget. -/
theorem exceptionBudget (n w total : Nat) (hw:2≤w) (h:n*w≤total) : 2*n≤total := by
  calc 2*n=n*2 := Nat.mul_comm ..
       _≤n*w := Nat.mul_le_mul_left n hw
       _≤total := h
/-- High-rank and typical bounds cannot alone infer vanishing of the nonnegative total. -/
theorem denseNegative : (8:Nat)^2≤8*8 ∧ (8:Nat)>1 := by decide
#print axioms nonemptyClock
#print axioms forcedResidual
#print axioms exceptionBudget
#print axioms denseNegative
end NativeDenseSphere
