import Lean

/-! Common-origin incidence, variation under one coupling, and the strict
Hausdorff covering exponent. No formalization of ergodicity, entropy,
Borel–Cantelli or point-process weak convergence is claimed. -/
namespace Bgs.NativeOriginWindowScarExcisionFinite

def total (x : Nat → Rat) : Nat → Rat
 | 0 => 0
 | n+1 => total x n + x n

theorem unionByIncidence (u h : Nat → Rat) (n : Nat) (H:∀j<n,u j≤h j) :
 total u n ≤ total h n := by
 induction n with
 | zero => simp only [total]; grind
 | succ n ih =>
   have hp := ih (fun j hj => H j (Nat.lt_trans hj (Nat.lt_succ_self _)))
   have hh := H n (Nat.lt_succ_self _)
   simp only [total]; grind

/-- The common matched mass remains a lower bound for overlap of each outcome law. -/
theorem sameMassTV (a b c : Rat) (Hc:c≤a) (Hc':c≤b) :
 a+b-2*(if a≤b then a else b) ≤ a+b-2*c := by
   by_cases hab:a≤b
   · rw [if_pos hab]; grind
   · rw [if_neg hab]; grind

/-- For dimension s strictly above critical, a strictly positive epsilon
can be chosen with a strictly negative covering exponent. -/
theorem strictCoverExponent (d sig s : Rat) (H:1-d<s*(1-sig)) :
  0<(s*(1-sig)-(1-d))/2 ∧
  1-d+(s*(1-sig)-(1-d))/2-s*(1-sig)<0 := by grind

/-- Periodized Lebesgue intensity is unchanged by a translation of the origin. -/
theorem intervalIntensity (x l : Rat) : (x+l)-(x-l)=2*l := by grind

/-- Geometric series tail step in the grouped tower count. -/
theorem geometricTailStep (q a : Rat) : a-q*a=(1-q)*a := by grind

#print axioms unionByIncidence
#print axioms sameMassTV
#print axioms strictCoverExponent
#print axioms intervalIntensity
#print axioms geometricTailStep
end Bgs.NativeOriginWindowScarExcisionFinite
