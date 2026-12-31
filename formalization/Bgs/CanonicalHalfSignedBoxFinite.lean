import Lean

/-! Exact finite summation-by-parts kernel behind the signed box inverse.
    No asymptotic analytic estimate or physical spectral conjecture is
    represented by these rational identities. -/
namespace Bgs.CanonicalHalfSignedBoxFinite

def prefixSum : Nat → (Nat → Rat) → Rat
  | 0, _ => 0
  | n+1, f => prefixSum n f + f n

theorem partialCongr (n : Nat) (f g : Nat → Rat)
    (h : ∀ i, f i = g i) : prefixSum n f = prefixSum n g := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [prefixSum, ih, h]

theorem partialZero (n : Nat) : prefixSum n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [prefixSum, ih]; grind

theorem partialAdd (n : Nat) (f g : Nat → Rat) :
    prefixSum n (fun i => f i + g i) = prefixSum n f + prefixSum n g := by
  induction n with
  | zero => simp only [prefixSum]; grind
  | succ n ih => simp only [prefixSum, ih]; grind

theorem exchange (n m : Nat) (f : Nat → Nat → Rat) :
    prefixSum n (fun i => prefixSum m (f i)) =
    prefixSum m (fun j => prefixSum n (fun i => f i j)) := by
  induction n with
  | zero => simpa [prefixSum] using (partialZero m).symm
  | succ n ih =>
    simp only [prefixSum, ih]
    exact (partialAdd m (fun j => prefixSum n (fun i => f i j)) (f n)).symm

theorem endCorrectedAbel (n : Nat) (A f : Nat → Rat) :
    prefixSum n (fun i => (A (i+1)-A i)*f i) =
    prefixSum n (fun i => A (i+1)*(f i-f (i+1))) + A n*f n-A 0*f 0 := by
  induction n with
  | zero => simp only [prefixSum]; grind
  | succ n ih => simp only [prefixSum, ih]; grind

theorem boundaryZeroAbel (n : Nat) (A f : Nat → Rat)
    (h₀ : A 0 = 0) (h₁ : f n = 0) :
    prefixSum n (fun i => (A (i+1)-A i)*f i) =
    prefixSum n (fun i => A (i+1)*(f i-f (i+1))) := by
  rw [endCorrectedAbel, h₀, h₁]; grind

theorem signedRectangleAbel (n m : Nat) (B f : Nat → Nat → Rat)
    (bl : ∀ j, B 0 j = 0) (bb : ∀ i, B i 0 = 0)
    (fr : ∀ j, f n j = 0) (ft : ∀ i, f i m = 0) :
    prefixSum n (fun i => prefixSum m (fun j =>
      ((B (i+1) (j+1)-B i (j+1)) - (B (i+1) j-B i j)) * f i j)) =
    prefixSum n (fun i => prefixSum m (fun j =>
      B (i+1) (j+1) * ((f i j-f i (j+1))-(f (i+1) j-f (i+1) (j+1))))) := by
  calc
    _ = prefixSum n (fun i => prefixSum m (fun j =>
          (B (i+1) (j+1)-B i (j+1))*(f i j-f i (j+1)))) := by
        apply partialCongr; intro i
        exact boundaryZeroAbel m (fun j => B (i+1) j-B i j) (f i)
          (by simp only [bb]; grind) (ft i)
    _ = prefixSum m (fun j => prefixSum n (fun i =>
          (B (i+1) (j+1)-B i (j+1))*(f i j-f i (j+1)))) := exchange n m _
    _ = prefixSum m (fun j => prefixSum n (fun i =>
          B (i+1) (j+1) * ((f i j-f i (j+1))-(f (i+1) j-f (i+1) (j+1))))) := by
        apply partialCongr; intro j
        exact boundaryZeroAbel n (fun i => B i (j+1))
          (fun i => f i j-f i (j+1)) (bl (j+1)) (by simp only [fr]; grind)
    _ = _ := (exchange n m _).symm

theorem signedCountsDoNotRequireSmallUnsignedCount (a b k : Int) :
    (a+k)-(b+k) = a-b := by omega

theorem pedestalComparison (w g t c : Rat) (h : w ≤ g) (ht : 0 ≤ t+c) :
    w*(t+c) ≤ g*(t+c) := Rat.mul_le_mul_of_nonneg_right h ht

#print axioms partialCongr
#print axioms partialZero
#print axioms partialAdd
#print axioms exchange
#print axioms endCorrectedAbel
#print axioms boundaryZeroAbel
#print axioms signedRectangleAbel
#print axioms signedCountsDoNotRequireSmallUnsignedCount
#print axioms pedestalComparison
end Bgs.CanonicalHalfSignedBoxFinite
