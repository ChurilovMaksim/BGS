import Std

/-! Discrete arithmetic kernels of the count-profile overcrowding theorem.
Clearing a common positive denominator permits the spacing result to be used
on rational boxes; no analytic determinant identity, Sine₂ probability or
native pin estimate is asserted as formalized. -/
namespace Bgs.CountProfileFinite

/-- When centered diagonal entries have diagonal variance d and common
off-diagonal covariance c, exchangeability with zero sum gives (k−1)c=−d.
This is the consequent variance calculation, after clearing denominators. -/
theorem center_covariance (k mass d c : Int) (h : (k-1)*c = -d) :
    (k-1)*(d*mass - c*mass) = k*d*mass := by grind

def rangeProd (f : Nat → Nat) : Nat → Nat
  | 0 => 1
  | n+1 => rangeProd f n * f n

theorem rangeProd_mono (f g : Nat → Nat) (n : Nat)
    (h : ∀ i, i<n → f i ≤ g i) : rangeProd f n ≤ rangeProd g n := by
  induction n with
  | zero => simp [rangeProd]
  | succ n ih =>
    exact Nat.mul_le_mul (ih (by intro i hi; exact h i (by omega))) (h n (by omega))

/-- Successive spacing propagates to every pair. -/
theorem span (x : Nat → Nat) (c : Nat) (hg : ∀ i, x i + c ≤ x (i+1))
    (i d : Nat) : x i + d*c ≤ x (i+d) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have hstep := hg (i+d)
    rw [Nat.succ_mul, ← Nat.add_assoc]
    simpa [Nat.add_assoc] using Nat.le_trans (Nat.add_le_add_right ih c) hstep

def vander (x : Nat → Nat) : Nat → Nat
  | 0 => 1
  | n+1 => vander x n * rangeProd (fun i => x n - x i) n

def lowerVander (c : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => lowerVander c n * rangeProd (fun i => (n-i)*c) n

/-- Product of all pairwise integer gaps is at least the equally spaced
product, not merely a power of the nearest-neighbor separation. -/
theorem vander_spacing (x : Nat → Nat) (c n : Nat)
    (hg : ∀ i, x i + c ≤ x (i+1)) : lowerVander c n ≤ vander x n := by
  induction n with
  | zero => simp [lowerVander,vander]
  | succ n ih =>
    apply Nat.mul_le_mul ih
    apply rangeProd_mono
    intro i hi
    have hh := span x c hg i (n-i)
    have hindex : i+(n-i)=n := by omega
    rw [hindex] at hh
    omega

/-- Alternating mass slices leave at least j-i full slices between selected
odd slices i<j; this includes adjacent chosen slices. -/
theorem odd_slice_gap (i j : Nat) (h : i<j) : j-i ≤ (2*j+1) - (2*i+2) := by omega

end Bgs.CountProfileFinite
#print axioms Bgs.CountProfileFinite.center_covariance
#print axioms Bgs.CountProfileFinite.rangeProd_mono
#print axioms Bgs.CountProfileFinite.span
#print axioms Bgs.CountProfileFinite.vander_spacing
#print axioms Bgs.CountProfileFinite.odd_slice_gap

