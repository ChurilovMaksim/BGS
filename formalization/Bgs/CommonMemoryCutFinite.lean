import Lean

theorem exception_excess (m k s h : Nat) (hs : s ≤ k) (hm : 2*(k-s)+s ≤ m)
    (hh : h = m-k) : k-s ≤ h := by omega

theorem unspanned_memory_exponent (r : Nat) (hr : 1 ≤ r) :
    1+2*(r-1) = 2*r-1 := by omega

theorem spanning_memory_exponent (r : Nat) (hr : 2 ≤ r) :
    1+1+2*(r-2) = 2*(r-1) := by omega

theorem sum_exception_excess (k₁ k₂ s₁ s₂ h₁ h₂ : Nat) (hs₁ : s₁ ≤ k₁)
    (hs₂ : s₂ ≤ k₂) (h₁' : k₁-s₁ ≤ h₁) (h₂' : k₂-s₂ ≤ h₂) :
    k₁+k₂-(s₁+s₂) ≤ h₁+h₂ := by omega
