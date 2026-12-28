/- Finite permutation/trace and instrument cost guards. No asymptotic gap or reference to unmarked BGS is formalized here. -/
import Std
namespace BGS.NativeClosedHistorySparseDateFinite

def bit : Bool → Nat | true => 1 | false => 0

/-- The only two imbalanced mate edges with equal outgoing/incoming shore counts
become internal after exchanging the two mates (the critical distance-one step). -/
theorem twoCrossingsBecomeInternal (a b u v : Bool) (x : a ≠ u) (y : b ≠ v)
    (balance : bit a + bit b = bit u + bit v) : a = v ∧ b = u := by
  cases a <;> cases b <;> cases u <;> cases v <;> simp_all [bit]

/-- Scalar phases in the doubled Gram vanish when each contributing cycle
has an integral multiple of one common exponent and the exponents sum to zero. -/
def scaleSum (q : Int) : List Int → Int
  | [] => 0
  | a :: xs => q*a + scaleSum q xs

theorem phaseSum (q : Int) (xs : List Int) : scaleSum q xs = q * xs.sum := by
  induction xs with
  | nil => simp [scaleSum]
  | cons a xs ih => simp [scaleSum, ih, Int.mul_add]

theorem scalarPhaseVanishes (q : Int) (xs : List Int) (h : xs.sum = 0) :
    scaleSum q xs = 0 := by rw [phaseSum,h]; simp

/-- A gcd-annihilator in two independent coordinates carries squared cardinality. -/
theorem twoCoordinateAnnihilatorSize (g n : Nat) (hg : g ≤ n) : g*g ≤ n*n :=
  Nat.mul_le_mul hg hg

/-- If a marked alphabet loses one of d labels, its discrete support contains
exactly (d-1)^q q-tuples; this finite difference is a positive obstruction. -/
theorem missingOneTuple (d q : Nat) (hd : 1 ≤ d) (hq : 0 < q) :
    (d-1)^q < d^q := by
  exact Nat.pow_lt_pow_left (by omega) (by omega)

/-- Costs from CP/Hermitian contraction add over segments instead of multiplying
by the number of possible classical records. -/
theorem telescopedCost (e : Nat → Nat) (c : Nat) (h : ∀ i, e (i+1) ≤ e i + c)
    (i : Nat) : e i ≤ e 0 + i*c := by
  induction i with
  | zero => simp
  | succ i ih => calc
      e (i+1) ≤ e i + c := h i
      _ ≤ (e 0 + i*c) + c := Nat.add_le_add_right ih c
      _ = e 0 + (i+1)*c := by simp [Nat.add_mul, Nat.add_assoc]

end BGS.NativeClosedHistorySparseDateFinite
