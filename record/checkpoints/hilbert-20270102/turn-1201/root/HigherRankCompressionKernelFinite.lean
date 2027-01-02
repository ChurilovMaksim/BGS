import Lean
/-! Exact integer kernels for determinant-calibrated interlacing. -/
namespace Bgs.HigherRankCompressionKernelFinite
def clamp (lo hi c : Int) : Int := max lo (min hi c)
theorem clampInterlace (lo hi c : Int) (h : lo≤hi) :
    lo≤clamp lo hi c ∧ clamp lo hi c≤hi := by
  unfold clamp
  omega
theorem clampUpperGuard (lo hi c : Int) (h : c≤hi) :
    c≤clamp lo hi c := by unfold clamp; omega
theorem clampLowerGuard (lo hi c : Int) (h : lo≤c) :
    clamp lo hi c≤c := by unfold clamp; omega
theorem clampsDescend (a b c t : Int) (hab : b≤a) (hbc : c≤b) :
    clamp c b t≤clamp b a t := by unfold clamp; omega
theorem intervalCriterion (a b : Int) :
    (∃ c : Int, b≤c ∧ c≤a) ↔ b≤a := by
  constructor
  · intro h
    obtain ⟨c,hc1,hc2⟩ := h
    omega
  · intro h
    exact ⟨b,by omega,h⟩
theorem constantZeroRow (a b : Int) (h1 : 0≤b) (h2 : a≤0) (h3 : b≤a) :
    a=0 ∧ b=0 := by omega
theorem firstInvisibleDegree (N r nNeg k : Nat)
    (h : N-r+1≤nNeg) (hk : nNeg≤k) : N-r+1≤k := by omega
theorem restorationIndex (N r : Nat) (h : 2*r≤N+1) : r≤N-r+1 := by omega
theorem balancedAdverse (N r k : Nat) (hr : 2≤r) (h : k=N-r+1) (hrn : r≤N) :
    1+(r-2)+k=N := by omega
#print axioms clampInterlace
#print axioms clampUpperGuard
#print axioms clampLowerGuard
#print axioms clampsDescend
#print axioms intervalCriterion
#print axioms constantZeroRow
#print axioms firstInvisibleDegree
#print axioms restorationIndex
#print axioms balancedAdverse
end Bgs.HigherRankCompressionKernelFinite
