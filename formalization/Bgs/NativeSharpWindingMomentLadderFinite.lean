import Std
/- Audited discrete kernels of 6b1d2c85: no claim to a Lean proof of the asymptotic. -/
namespace BGS.NativeSharpWindingMomentLadderFinite

/-- Bernoulli path polynomial above the indicated threshold; integer arguments
    keep the algebraic complement valid also off the probability interval. -/
def vote : Nat → Int → Int → Int → Int
  | 0, d, _, _ => if 0 ≤ d then 1 else 0
  | n+1, d, x, y => x * vote n (d+1) x y + y * vote n (d-1) x y

/-- Recursion-level reflected-binomial identity for every length and threshold. -/
theorem voteComplement (n : Nat) (d x y : Int) :
    vote n d x y + vote n (-d-1) y x = (x+y)^n := by
  induction n generalizing d with
  | zero =>
    simp only [vote,Int.pow_zero]
    split <;> split <;> omega
  | succ n ih =>
    have hp := ih (d+1)
    have hm := ih (d-1)
    have h₁ : -d-1+1 = -(d-1)-1 := by omega
    have h₂ : -d-1-1 = -(d+1)-1 := by omega
    simp only [vote, h₁, h₂, Int.pow_succ]
    grind

/-- In a sharp interval any center admits one entire inward frequency range.
    No boundary samples or padding are allowed in this argument. -/
theorem inwardInterval (a b x r : Int) (hx : a ≤ x) (hb : x ≤ b)
    (hlen : 2*r ≤ b-a) :
  (∀ k : Int, 0 ≤ k → k ≤ r → a ≤ x+k ∧ x+k ≤ b) ∨
  (∀ k : Int, 0 ≤ k → k ≤ r → a ≤ x-k ∧ x-k ≤ b) := by
  by_cases h : x+r ≤ b
  · left; omega
  · right; omega

/-- Adding frequencies from a single inward quadrant cannot leave it. -/
theorem sumCone (a aa b bb r s : Nat) (ha : a ≤ r) (haa : aa ≤ r)
    (hb : b ≤ s) (hbb : bb ≤ s) : a+b ≤ r+s ∧ aa+bb ≤ r+s := by omega

/-- Weighted tail removed once, not once for each independent pulse. -/
theorem splitMoment (tot good high old gain small : Nat)
    (h : tot ≤ good+high) (hg : good ≤ gain*old) (hh : high ≤ small*old) :
    tot ≤ (gain+small)*old := by rw [Nat.add_mul]; omega

/-- Cover cost for a genuinely uniform per-unitary cap. -/
theorem packingCover (labels chosen cap : Nat) (h : labels ≤ chosen*cap)
    : labels / cap ≤ chosen := by
  exact Nat.div_le_of_le_mul (by simpa only [Nat.mul_comm cap chosen] using h)

/-- Finite base-group law needed for a fresh coordinate, with duplicates retained. -/
theorem regroupCoordinate (a b c d : Int) : a+(b+c)+d=a+b+(c+d) := by omega

end BGS.NativeSharpWindingMomentLadderFinite
