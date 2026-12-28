import Std
namespace BGS.NativeUniformChargeWindowsFinite

/-- A common spectral cut pays the peri-time inverse-power terms repeatedly
but pays the large marginal and initial-cell defects exactly once. -/
theorem oneCommonLoss (base term clocks : Nat) (hc : 1≤clocks) :
    base+clocks*term ≤ clocks*(base+term) := by
  rw [Nat.mul_add]
  have h := Nat.mul_le_mul_right base hc
  simp at h
  omega

/-- Positive compression: an individual term cannot exceed the sum of
nonnegative terms, regardless of commutation at the operator level. -/
theorem eachPositiveTerm (xs : List Nat) (a : Nat) (ha : a∈xs) : a ≤ xs.sum := by
  induction xs with
  | nil => simp at ha
  | cons b xs ih =>
    simp at ha
    rcases ha with hab|ht
    · simp [hab]
    · have h := ih ht
      simp
      omega

/-- A moving bad direction is invisible to each normalized trace separately.
An entire near-full subspace cannot give it small probability at every time. -/
theorem diagonalNegative (diag : List Nat) (cap : Nat)
    (h : ∀j∈diag,j≤cap) : diag.sum≤diag.length*cap := by
  induction diag with
  | nil => simp
  | cons a xs ih =>
    have h₁ := h a (by simp)
    have h₂ := ih (fun q hq => h q (by simp [hq]))
    simpa [Nat.add_mul, Nat.add_comm] using Nat.add_le_add h₁ h₂

/-- An M-part equal-rank partition has total dimension m and larger
pieces have one additional basis coordinate. -/
theorem balancedPartition (m M : Nat) (hM : 0<M) :
    (M-(m%M))*(m/M) + (m%M)*(m/M+1) = m := by
  have hr := Nat.mod_lt m hM
  have he := Nat.mod_add_div m M
  rw [Nat.mul_add, Nat.mul_one]
  rw [←Nat.add_assoc, ←Nat.add_mul]
  have h : M-m%M + m%M = M := by omega
  rw [h]; omega

/-- Self-relative half-net: consuming an additive constant 1/2 of the
unknown norm supremum doubles the maximum of the finite sample. -/
theorem halfNet (M f : Int) (h : 2*M ≤ 2*f+M) : M ≤ 2*f := by omega

/-- Exact rejection budget for large bad cells plus individual bad lines. -/
theorem twoTrimLoss (badCells badLines total cap : Nat)
    (h : badCells*cap≤total) (hg : 16*badLines*cap≤total) :
    16*((badCells+badLines)*cap)≤17*total := by
  have hh := Nat.mul_le_mul_left 16 h
  have hhg : 16*(badLines*cap) ≤ total := by simpa [Nat.mul_assoc] using hg
  rw [Nat.add_mul, Nat.mul_add]
  omega

/-- Genuine hyperbolic cocycle B=(3,2;4,3), L=B^-T preserves the
frequency/charge pairing exactly, before passing to the torus quotient. -/
theorem physicalPairing (k l x y : Int) :
   (3*k+2*l)*(3*x-4*y)+(4*k+3*l)*(-2*x+3*y)=k*x+l*y := by grind

/-- Probability comparison of two separated cells via the two square
root effects (the Hilbert space Cauchy step is upstream). -/
theorem separatedCells (p initial arrival : Nat) (h : p ≤ initial+arrival) :
    p^2 ≤ (initial+arrival)^2 := Nat.pow_le_pow_left h 2

/-- Uniform per-row spectral discrepancy summed by actual ranks, rather
than multiplied by the number of phase-space cells. -/
theorem weightedDisc (m : List (Nat×Nat)) (b : Nat) (h : ∀p∈m,p.1≤b*p.2) :
    (m.map Prod.fst).sum ≤ b*(m.map Prod.snd).sum := by
  induction m with
  | nil => simp
  | cons v xs ih =>
    have a := h v (by simp)
    have t := ih (fun z hz => h z (by simp [hz]))
    simpa [Nat.mul_add] using Nat.add_le_add a t

/-- Generic Markov accounting for the whole sum of absolute errors of each
eigenvector; no factor equal to the phase-space grid size. -/
theorem exceptionalBasisMass (bad total cut : Nat) (h : bad*cut≤total)
    (hc : 0<cut) : bad ≤ total/cut := (Nat.le_div_iff_mul_le hc).2 h

end BGS.NativeUniformChargeWindowsFinite
