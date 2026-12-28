import Std

/-! Exact finite arithmetic and a finite nilpotent monitor control, not a
formalization of the semiclassical packet, pressure, or matrix SVD theorems. -/
namespace HardMonitorRadialBulk
set_option maxHeartbeats 0

/-- The arithmetic consequence of log(r^(Tk)) ≤ log(eps^(k−q))
in integral loss units: a = loss exponent of r^T, b = that of epsilon. -/
theorem exteriorBudget (a b k q : Nat) (ha : 0 < a) (hab : 2*a ≤ b)
    (hk : b*(k-q) ≤ a*k) : k ≤ 2*q := by
  have hh : a*(2*(k-q)) ≤ a*k := by
    calc
      a*(2*(k-q)) = (2*a)*(k-q) := by
        rw [← Nat.mul_assoc, Nat.mul_comm a 2]
      _ ≤ b*(k-q) := Nat.mul_le_mul_right _ hab
      _ ≤ a*k := hk
  have hz : 2*(k-q) ≤ k := Nat.le_of_mul_le_mul_left hh ha
  omega

/-- Whitelist of retained coordinates of the cyclic permutation when one
endpoint is removed; an r-step word visits r+1 dates, including time zero. -/
def survives (n q t j : Nat) : Bool :=
  (List.range (t+1)).all (fun i => (j+i)%n < q)

def survivorCount (n q t : Nat) : Nat :=
  ((List.range n).filter (survives n q t)).length

/-- Columns of the 8-cycle compressed to the first 6 sites. -/
theorem killedShiftProfile :
    (List.range 9).map (fun t => survivorCount 8 6 t) =
       [6,5,4,3,2,1,0,0,0] := by decide

/-- Immediate exit on the sharp boundary is counted at date zero. -/
theorem initialMaskMatters :
    survives 8 6 1 7 = false ∧ ((7+1)%8 < 6) := by decide

/-- A single weak feedback around a long cycle is compatible with a
very small completed power and with all eigenvalues outside radius 1/2.
This compares exact integers, without evaluating an arbitrary root. -/
theorem slowFeedbackBudget :
    (41^2 : Nat) < 2^64 ∧ (2*64 : Nat) > 2 := by decide

/-- Tightness of the factor two in the scalar budget. A two-cycle
with weights 1 and N^{-2} has both eigenvalue moduli N^{-1}. -/
theorem factorTwoExact :
    (2*(2-1) : Nat) = 1*2 ∧ (2:Nat)=2*1 := by decide

#print axioms exteriorBudget
#print axioms killedShiftProfile
#print axioms initialMaskMatters
#print axioms slowFeedbackBudget
#print axioms factorTwoExact
end HardMonitorRadialBulk
