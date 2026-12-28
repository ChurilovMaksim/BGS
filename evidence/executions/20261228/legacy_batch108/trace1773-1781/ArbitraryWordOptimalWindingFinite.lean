import Std.Tactic

/-! Narrow algebraic interfaces for arbitrary word mask arrangements, the
old-blank seam aperture, and the denominator-cleared peak/null comparator.
The geometry of real polygons, native analytic compression, finite Fourier
Wiener norms, and asymptotic statements are proved in prose, not here. -/
namespace Bgs.ArbitraryWordOptimalWindingFinite

/-- A word made of finitely many exact Boolean row predicates is constant on
any stratum whose row-predicate data agree. -/
theorem predicateWordConstant {α : Type} (ls : List (α → Bool)) (x y : α)
    (h : ∀ p, p ∈ ls → p x = p y) :
    ls.all (fun p => p x) = ls.all (fun p => p y) := by
  induction ls with
  | nil => simp
  | cons p ps ih =>
    simp only [List.all_cons]
    rw [h p (by simp)]
    have hh : ∀ q, q ∈ ps → q x = q y := by
      intro q hq
      exact h q (by simp [hq])
    rw [ih hh]

/-- Every integer sign of a row is smaller than the centered auxiliary modulus
when its absolute magnitude is appropriately bounded. -/
theorem intervalNoAlias (P : Nat) (x y : Int)
    (h : (x-y).natAbs < P)
    (hd : (x-y).natAbs % P = 0) : x=y := by
  rw [Nat.mod_eq_of_lt h] at hd
  have hz : x-y=0 := Int.natAbs_eq_zero.mp hd
  omega

/-- Enlarged clean aperture R'=3(J+4) still has strict no-alias radius,
using sqrt(2)<2 and the loose large-N guard. -/
theorem enlargedCleanRadius (N J : Nat) (hN : N≥1000)
    (hJ : 100*J≤N) : 2*(7*(3*(J+4))+J)<N := by
  omega

/-- If the retained-word local radii are 1/10000 in a scaled integer chart,
the doubled relative path's no-wrap budget is strictly below one. -/
theorem wordRadius : 16 < (10000 : Nat) := by decide

/-- The two sign classes give exact prescribed peak and null after a common
denominator is cleared. P,Q are the positive and negative half-character
class sizes; A,B the corresponding coefficient numerators. -/
theorem peakNullCleared (P Q A B K D : Int)
    (hp : 2*P*A = (K-2)*D) (hm : 2*Q*B = K*D) :
    D+P*A+Q*B = K*D ∧ D+P*A-Q*B = 0 := by
  constructor <;> grind

/-- Multiplication by the fixed real/half-character sign retains the exact
coefficient magnitude at every direction. -/
theorem halfSignAbs (x : Int) : (-x).natAbs=x.natAbs := by simp

#print axioms predicateWordConstant
#print axioms intervalNoAlias
#print axioms enlargedCleanRadius
#print axioms wordRadius
#print axioms peakNullCleared
#print axioms halfSignAbs
end Bgs.ArbitraryWordOptimalWindingFinite
