import Lean

/-! Exact finite rational inequality kernels for the reciprocal-Gamma
companion to TRACE-2069. They establish the finite-mean variance budget
and the power-coordinate lower bound used in the heavy-tail maximum.
Gamma integration, probabilistic limits, topology and the reference
GMC identity are not formalized here. -/
namespace Bgs.ReciprocalGammaRigidityFinite

def sumP : List Rat → Rat
  | [] => 0
  | p::ps => p+sumP ps
def sumP2 : List Rat → Rat
  | [] => 0
  | p::ps => p*p+sumP2 ps
def InRange (eta : Rat) : List Rat → Prop
  | [] => True
  | p::ps => 0 ≤ p ∧ p ≤ eta ∧ InRange eta ps

/-- The weighted truncated variance is governed by the maximal mass. -/
theorem sumSquaresBound (eta : Rat) (ps : List Rat)
    (h : InRange eta ps) :
    sumP2 ps ≤ eta*sumP ps := by
  induction ps with
  | nil => simp [sumP,sumP2]
  | cons p ps ih =>
    change 0 ≤ p ∧ p ≤ eta ∧ InRange eta ps at h
    rcases h with ⟨hp0, hp, hps⟩
    have hu := Rat.mul_le_mul_of_nonneg_right hp hp0
    have hv := ih hps
    unfold sumP2 sumP
    grind

/-- Let h=t^(a/2), b=q_i^a, y=b/h, x=b/h^2. If q_i<sqrt(t),
then y is bounded by both 1 and x; hence by their minimum. We
formalize the rational power coordinates, not arbitrary real powers. -/
theorem heavyTailTruncation (h b y x : Rat)
    (hh0 : 0 < h) (hh1 : h ≤ 1) (hx0 : 0 ≤ x)
    (hy : h*y=b) (hx : y=h*x) (hb : b ≤ h) :
    y ≤ 1 ∧ y ≤ x := by
  constructor
  · apply Rat.le_of_mul_le_mul_left _ hh0
    rw [hy]
    simpa using hb
  · have h' := Rat.mul_le_mul_of_nonneg_right hh1 hx0
    rw [hx]
    simpa using h'

/-- The normalization in the atom-survival event. -/
theorem maxAtomBound (M Q W t L : Rat) (hWQ : W*Q=M)
    (ht : t ≤ M) (hQL : Q ≤ L) (hW0 : 0 ≤ W) :
    t ≤ W*L := by
  have hh := Rat.mul_le_mul_of_nonneg_left hQL hW0
  rw [hWQ] at hh
  exact Rat.le_trans ht hh

/-- If the budget of small labels is at most eps times the total
and the large-label normalized weight is W, then W≥1-eps. -/
theorem finiteAtomMassBudget (Q S L eps W : Rat)
    (hQ : 0 < Q) (hSum : S+L=Q) (hsmall : S ≤ eps*Q)
    (hW : Q*W=L) :
    1-eps ≤ W := by
  apply Rat.le_of_mul_le_mul_left _ hQ
  rw [hW]
  grind

end Bgs.ReciprocalGammaRigidityFinite
