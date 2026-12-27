import Lean

/-! Exact algebraic constituents for the counterexample and the four-party
polarization test. Neither torus rigidity nor semiclassical convergence is
formalized by this file. No non-native comparison is an actual native gap. -/
namespace Bgs.MonomialNativePolarizationFinite

/-- Two ordered pairs with the same unordered multiset are directly
aligned or transposed. The unique overlap is precisely the all-equal case. -/
theorem aligned_overlap {α : Type} (a b c d : α)
    (h : (a=b ∧ c=d) ∧ (a=d ∧ c=b)) :
    a=b ∧ b=c ∧ c=d := by grind

/-- Squared unnormalized norm recovered from the diagonal and off-diagonal
Schmidt eigenvalues of (n+1)R-(I+S). -/
theorem schmidt_norm_cleared (n : Int) :
    (n-1)*n*n+n*(n-1)=n*(n*n-1) := by grind

/-- The Haar projection of R has coefficient 1/(n+1) on both I and S:
the two independent Gram equations yield only these coefficients. -/
theorem haar_gram (n a b : Rat) (h1 : n*a+b=1) (h2 : a+n*b=1)
    (hn : 1<n) : a=b ∧ (n+1)*a=1 := by
  have he : (n-1)*(a-b)=0 := by grind
  have haa : a=b := by
    rcases (Rat.mul_eq_zero.mp he) with h | h <;> grind
  grind

/-- For a common displacement, the symmetric Fourier phase vanishes for
all actual integer harmonics of total modulation zero. -/
theorem common_phase (a b c d shift : Int) (h : a+b+c+d=0) :
    a*shift+b*shift+c*shift+d*shift=0 := by grind

/-- Under the strictly sublinear size bound modular resonance cannot be a
nonzero multiple of the modulus. -/
theorem no_alias (n t : Int) (h : n ∣ t) (hs : t.natAbs<n.natAbs) :
    t=0 := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs h hs

/-- Determinant-one change of the integer product of two Fourier indices;
modulo 2 the mixed term disappears. -/
theorem symplectic_product (a b c d u v : Int) (h : a*d-b*c=1) :
    (a*u+c*v)*(b*u+d*v)-u*v =
      a*b*u*u+c*d*v*v+2*b*c*u*v := by
  have he : a*d=1+b*c := by omega
  calc
    _ = a*b*u*u+c*d*v*v+(a*d+b*c-1)*u*v := by grind
    _ = _ := by rw [he]; grind

/-- For unit templates and phase-minimized overlaps, simultaneous
separation in expectations converts into a positive squared norm sum. -/
theorem two_phase_defects (k₁ k₂ c : Rat) (h : c≤(1-k₁)+(1-k₂)) :
    2*c≤(2-2*k₁)+(2-2*k₂) := by grind

#print axioms aligned_overlap
#print axioms schmidt_norm_cleared
#print axioms haar_gram
#print axioms common_phase
#print axioms no_alias
#print axioms symplectic_product
#print axioms two_phase_defects
end Bgs.MonomialNativePolarizationFinite
