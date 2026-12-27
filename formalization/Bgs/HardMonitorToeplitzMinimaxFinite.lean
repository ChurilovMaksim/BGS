import Lean

/-! Finite stationary-Gram, exact rounded-clock and observation identities;
  not a formalization of matrix spectral factorization or the native pressure theorem. -/
namespace Bgs.HardMonitorToeplitzMinimaxFinite

theorem shiftedGramOffset {X : Type} (C : Int → X) (i j : Int) :
    C ((j+1)-(i+1))=C (j-i) := by congr 1; omega

/-- Null relations survive the isometric shift. -/
theorem stationaryNull {X : Type} (left right : X→Nat) (same : ∀x, left x=right x)
    (x : X) (h : left x=0) : right x=0 := by rw [←same x]; exact h

def ciel (h b : Nat) := h/b + (if h%b=0 then 0 else 1)

theorem exactCeilingCorridor (h b : Nat) (hb : 0<b) :
    h ≤ ciel h b*b ∧ ciel h b*b < h+b := by
  have hm := Nat.mod_lt h hb
  have he := Nat.mod_add_div h b
  rw [Nat.mul_comm b (h / b)] at he
  by_cases hz : h%b=0
  · simp [ciel,hz]; omega
  · simp only [ciel,hz,if_false,Nat.add_mul,Nat.one_mul];omega

theorem evenProductTime (q s : Nat) : (2*q)*s=2*(q*s) := by rw [Nat.mul_assoc]

theorem sineMixLoss (g t : Rat) : 1-(1-t)*g=(1-g)+t*g := by grind

def obs (f : Nat→Rat) : Nat→Rat | 0 => 0 | n+1 => obs f n+f n-f (n+1)

theorem telescopedObservation (f : Nat→Rat) (n : Nat) : obs f n+f n=f 0 := by
  induction n with
  | zero => simp only [obs];grind
  | succ n ih => simp only [obs];grind

theorem lastTermsUniform (a b e : Rat) (ha : a≤e) (hb : b≤e*e) :
    a+b≤e+e*e := by grind

theorem criticalRankIntersection (k r : Nat) (hr : r<k) : 0<k-r := by omega

theorem nonGeometricTwoLag (x : Int) (h : x=0) : x*x≠1 := by simp [h]

#print axioms shiftedGramOffset
#print axioms stationaryNull
#print axioms exactCeilingCorridor
#print axioms evenProductTime
#print axioms sineMixLoss
#print axioms telescopedObservation
#print axioms lastTermsUniform
#print axioms criticalRankIntersection
#print axioms nonGeometricTwoLag
end Bgs.HardMonitorToeplitzMinimaxFinite
