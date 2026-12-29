import Lean

/-! Finite coefficient-mass bookkeeping: a uniform absolute coefficient
cap, positive origin profiles and distinct-period alias domination. K-S
entropy and all asymptotic rates remain mathematical inputs. -/
namespace Bgs.NativeScarSpectralExcisionFinite

def total (x : Nat → Rat) : Nat → Rat
 | 0 => 0
 | n+1 => total x n+x n

theorem kernelMassCap (a : Nat → Rat) (k : Rat) (n : Nat)
 (h:∀j<n,a j≤k) : total a n ≤ n*k := by
 induction n with
 | zero => simp only [total]; grind
 | succ n ih =>
   have hp := ih (fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self _)))
   have hh := h n (Nat.lt_succ_self _)
   simp only [total]; grind

/-- The probability of a restriction is at most that of the positive full tuple kernel. -/
theorem restrictedPositiveCap (a k : Nat → Rat) (n : Nat)
 (h:∀j<n,a j≤k j) : total a n ≤ total k n := by
 induction n with
 | zero => simp only [total]; grind
 | succ n ih =>
   have hp := ih (fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self _)))
   have hh := h n (Nat.lt_succ_self _)
   simp only [total]; grind

/-- One measured factor is integrated, all others replaced by a uniform cap. -/
theorem profileAggregation (p : Nat → Rat) (L : Rat) (n : Nat) :
  total (fun j => L*p j) n = L*total p n := by
 induction n with
 | zero => simp only [total]; grind
 | succ n ih => simp only [total,ih]; grind

/-- Distinct integer period translates cannot both lie inside a support of diameter <N. -/
theorem separatedAlias (x y N : Int) (_hN:0<N) (h: x+N≤y) (hwidth:y-x<N) : False := by omega

/-- Two-factor tail majorant after triangle inequality for nonnegative distances. -/
theorem tailProduct (a b d : Rat) (ha:0≤a) (hb:0≤b) (h:d≤a+b) :
     1+d≤(1+a)*(1+b) := by have hp := Rat.mul_nonneg ha hb; grind

#print axioms kernelMassCap
#print axioms restrictedPositiveCap
#print axioms profileAggregation
#print axioms separatedAlias
#print axioms tailProduct
end Bgs.NativeScarSpectralExcisionFinite
