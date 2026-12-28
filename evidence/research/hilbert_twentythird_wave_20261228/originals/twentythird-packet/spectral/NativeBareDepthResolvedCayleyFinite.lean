import Lean

/-! Constituent finite identities for depth-resolved Cayley cut estimates.
The character-sum root bound, Hermitian Schur complement theorem, and asymptotic
factorial/canonical convergence are not Lean-formalized here. -/
namespace Bgs.NativeBareDepthResolvedCayleyFinite

theorem quadraticNumerator (b c e u h a : Rat) :
    b*u*(h*u+a)+c*(h*u+a)+e*u = b*h*u^2+(b*a+c*h+e)*u+c*a := by grind

-- A shift by a unit cannot preserve nonzero depth, stated as the basic mod-41 identity.
theorem unitShiftMod (a x : Nat) (hx : x%41=0) (ha : a%41≠0) : (x+a)%41≠0 := by
  rw [Nat.add_mod, hx]; simpa [Nat.mod_mod] using ha

-- Inner linearization sampling: ell-r ≥ K when 2ell ≥ n+r.
theorem samplingExponent (n r ell K : Nat) (h1 : n=ell+K) (h2 : n+r≤2*ell) : K≤ell-r := by omega

-- Depth exponent identity with all denominators cleared.
theorem lowDepthExponent (n r k : Rat) :
    (n-r)*(k-1)+2*r = n*(k-1)-r*(k-3) := by grind

theorem highDepthThreshold (n r : Rat) (h : 3*r≥n) : r≥n/3 := by grind

theorem kTwoGeometric (n r : Rat) (hr : r≥0) : (n-r)+2*r≥n := by grind

theorem kThreeExact (n r : Rat) : 2*(n-r)+2*r=2*n := by grind

-- Given the nonnegative cutoff poles, the deterministic pole jump cancels
-- exactly when comparing counts in the two spectra.
theorem poleDefectDifference (l r L R p : Int) : (l-r+p)-(L-R+p)=(l-L)-(r-R) := by omega

theorem jumpMultiplicity (rp z : Int) : -(rp-z)+rp=z := by omega

-- Scalar powers combine exactly; this uses the same δN parameter as cut proof.
theorem tanRemainderScale (u n d : Rat) (h : d*n=u) : d^6*n^3*n^3=u^6 := by grind

end Bgs.NativeBareDepthResolvedCayleyFinite
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.quadraticNumerator
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.unitShiftMod
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.samplingExponent
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.lowDepthExponent
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.highDepthThreshold
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.kTwoGeometric
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.kThreeExact
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.poleDefectDifference
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.jumpMultiplicity
#print axioms Bgs.NativeBareDepthResolvedCayleyFinite.tanRemainderScale
