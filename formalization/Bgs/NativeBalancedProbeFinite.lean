import Lean

/-! Exact kernels for the connected balanced-probe cumulants theorem.
This file certifies scalar bounds, cyclic-cut selection and the explicit
quadratic clock arithmetic; it does not formalize probability cumulants,
native propagation, graph register maps or a BGS asymptotic. -/
namespace Bgs.NativeBalancedProbeFinite

/-- In a tour of length k>=3, a repeated pair has an internal occurrence
after one of its two possible starting cuts. -/
theorem repeatedCut (k d : Nat) (hk : 3 ≤ k) (hd : 1 ≤ d) (hu : d < k) :
    (1 ≤ d ∧ d ≤ k-2) ∨ (1 ≤ k-d ∧ k-d ≤ k-2) := by
  omega

/-- With right-to-left application, the last erasure of a repeated
unfixed label cannot be the rightmost (first applied) projection. -/
theorem lastInternal (k a b : Nat) (h : a < b) (hb : b ≤ k) :
    a < k := by omega

/-- Two gained row factors: cut label has row norm u and maximal norm v. -/
theorem twoRowGain (u v : Rat) (hu : 0 ≤ u) (hv : u ≤ v) :
    u*u*u*v ≤ v*v*u*u := by
  have huv := Rat.mul_le_mul_of_nonneg_right hv (show 0 ≤ v by grind)
  have := Rat.mul_le_mul_of_nonneg_left huv (Rat.mul_nonneg hu hu)
  grind

/-- An additional fixed occurrence gives a square of the cut row energy. -/
theorem twoFixedRowGain (d D : Rat) (hd : 0 ≤ d) (hD : d ≤ D) :
    d*d ≤ D*d := by
  exact Rat.mul_le_mul_of_nonneg_right hD hd

theorem contrastVariance (K d : Rat) (_hK : 0 ≤ K) (hd : 0 ≤ d)
    (hcap : 2*d ≤ K) : K ≤ 2*(K-d) ∧ 2*(K-d) ≤ 2*K := by grind

/-- Exact positive disconnected Gaussian term at order four. -/
theorem fourthDisconnected (K d : Rat) (_hK : 0 ≤ K) (hd : 0 ≤ d) (hcap : d ≤ K) :
    12*K*K+12*K-24*K*d ≤ 12*(K-d)*(K-d)+12*K ∧
    12*(K-d)*(K-d)+12*K ≤ 12*K*K+12*K := by
  have hsq := Rat.mul_nonneg hd hd
  have hmix := Rat.mul_le_mul_of_nonneg_right hcap hd
  constructor <;> grind

/-- Exact quadratic polynomial permutation-factor identity. -/
theorem permFactor (a b : Int) :
    (a+41*a*a)-(b+41*b*b)=(a-b)*(1+41*(a+b)) := by grind

/-- Rare-cluster contrast floor after Fourier-diagonal projection.
Here m is number of teeth, d copies per tooth. -/
theorem contrastRareCluster (b d m : Rat) (hd : 0 < d) (hm : 0 < m) :
    b/d*2*(d-d*d/(d*m)) = 2*b*(1-1/m) := by
  have hd' := Rat.ne_of_gt hd
  have hm' := Rat.ne_of_gt hm
  have hp : d*m ≠ 0 := by grind
  have hc := Rat.div_mul_cancel (a := d*d) hp
  have hc1 := Rat.div_mul_cancel (a := b) hd'
  have hc2 := Rat.div_mul_cancel (a := 1) hm'
  grind

#print axioms repeatedCut
#print axioms lastInternal
#print axioms twoRowGain
#print axioms twoFixedRowGain
#print axioms contrastVariance
#print axioms fourthDisconnected
#print axioms permFactor
#print axioms contrastRareCluster
end Bgs.NativeBalancedProbeFinite
