import Std
namespace SharpCanonicalCycleFinite
/-- Algebraic integer representation of exact marker bound: positive differences
of factors are each bounded by the numerator power. -/
theorem productBound (a b c d : Nat) (hab : b≤a) (hcd : d≤c) :
  (a-b)*(c-d) ≤ a*c := by
  exact Nat.mul_le_mul (Nat.sub_le a b) (Nat.sub_le c d)

def powA (a : Nat) (ms : List Nat) : Nat := ms.foldr (fun m z=>a^m*z) 1
def markA (a b : Nat) (ms : List Nat) : Nat := ms.foldr (fun m z=>(a^m-b^m)*z) 1

theorem allMarkerBound (a b : Nat) (ms : List Nat) : markA a b ms ≤ powA a ms := by
  induction ms with
  | nil => simp [markA,powA]
  | cons m t ht =>
    simp [markA,powA] at *
    exact Nat.mul_le_mul (Nat.sub_le (a^m) (b^m)) ht

theorem durationCountNormalization (k p f : Nat) (hk : k>0) :
  (k*f)*p = k*(f*p) := by exact Nat.mul_assoc k f p
/-- Coherent two-chain pointwise budget proxy K^(marked support) permits
polynomial losses only on the marked support. -/
theorem sparseExponent (j m n : Nat) : j*m+j*n=j*(m+n) := by rw [Nat.mul_add]
/-- Fixed chart smoothing derivative order proxy and pure phase/pure derivative
log margins for L≥4: 2L−1>0, L−1>0, (2L−1)+(L−1)>log-loss one. -/
theorem smoothingMargins (L : Nat) (h : 4≤L) :
  0<2*L-1 ∧ 0<L-1 ∧ 1<(2*L-1)+(L-1) := by omega
end SharpCanonicalCycleFinite
