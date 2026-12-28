import Std
/-! Exact finite support and entropy bookkeeping of the native compactly supported observation.
The physical Ward identity, analytic attenuation and large-dimensional conclusion are not
kernel formalized here. This file only imports Std. -/
namespace BGS.NativeFullRecordWardFinite
/-- Numerator of the L-fold convolution with the weight pattern 1,2,1. -/
def lazyMass : Nat → Int → Nat
 | 0, x => if x = 0 then 1 else 0
 | l+1, x => lazyMass l (x-1)+2*lazyMass l x+lazyMass l (x+1)

/-- Exact support of the real recorded measurement, not a probability tail. -/
theorem signed_box (l : Nat) (x : Int) (outside : x < -(l:Int) ∨ (l:Int) < x) :
    lazyMass l x = 0 := by
  induction l generalizing x with
  | zero =>
    simp only [lazyMass]
    split <;> omega
  | succ l ih =>
    simp only [lazyMass]
    have a : x-1 < -(l:Int) ∨ (l:Int)<x-1 := by omega
    have b : x < -(l:Int) ∨ (l:Int)<x := by omega
    have c : x+1 < -(l:Int) ∨ (l:Int)<x+1 := by omega
    rw [ih (x-1) a, ih x b, ih (x+1) c]

/-- Count powers of N after conditioning the physical 2m paths at k disjoint sites. -/
theorem blurred_record_net_exponent (m k : Nat) (h : 2*k ≤ m) :
    2*m - (m-2*k) - 2*k = m := by omega
theorem exact_partial_record_net_exponent (m k : Nat) (h : 2*k ≤ m) :
    (2*m-k) - (m-2*k) - k = m := by omega

/-- Explicit source constants for disjoint-pivot suppression for macroscopic high forces. -/
theorem standard_pivot_slack : 16*2*(40000:Nat)^2 < 10^11 := by decide
theorem exact_quotient_pivot_slack : 16*2*(40000:Nat)^2*41^30 < 10^65 := by decide
theorem exact_quotient_taylor_slack : 72*4*3*(79:Nat)*10^65 < 50*10^80 := by decide
theorem resolved_pair_tube (a b c : Int) (L : Nat)
    (h₁ : -(L:Int) ≤ a ∧ a ≤ (L:Int))
    (h₂ : -(2*(L:Int)) ≤ b ∧ b ≤ 2*(L:Int))
    (h₃ : -(L:Int) ≤ c ∧ c ≤ (L:Int)) :
    -(4*(L:Int)) ≤ a+b+c ∧ a+b+c ≤ 4*(L:Int) := by omega
end BGS.NativeFullRecordWardFinite
#print axioms BGS.NativeFullRecordWardFinite.signed_box
#print axioms BGS.NativeFullRecordWardFinite.blurred_record_net_exponent
#print axioms BGS.NativeFullRecordWardFinite.exact_partial_record_net_exponent
#print axioms BGS.NativeFullRecordWardFinite.standard_pivot_slack
#print axioms BGS.NativeFullRecordWardFinite.exact_quotient_pivot_slack
#print axioms BGS.NativeFullRecordWardFinite.exact_quotient_taylor_slack
#print axioms BGS.NativeFullRecordWardFinite.resolved_pair_tube
