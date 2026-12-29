import Lean
/-! Exact finite algebra in the one-scalar ordered-jet inverse. The analytic
derivatives, spectral theorem and norm estimates are not formalized here. -/
namespace Bgs.NativeScalarJetProjectiveInverseFinite

theorem ward_subtraction (l l' t t' j j' : Rat)
 (hj : l*(1-t)=j) (hj' : l'*(1-t')=j') :
 l*(t-t')=(l-l')*(1-t')+j'-j := by grind

theorem cross_block_unique (l t t' j : Rat) (hl : l ≠ 0)
 (h : l*(1-t)=j) (h' : l*(1-t')=j) : t=t' := by
 have hp : l*(t-t')=0 := by grind
 have hz := Rat.mul_eq_zero.mp hp
 grind

/-- Composition/product reconstruction completes both same-block and
cross-block matrix units for any two conventional projective phase records. -/
theorem fill_missing_block (phase other : Nat → Nat → Rat)
 (h : ∀ i j k, phase i k * phase k j = phase i j)
 (h' : ∀ i j k, other i k * other k j = other i j)
 (j k h0 : Nat) (left : phase j h0=other j h0)
 (right : phase h0 k=other h0 k) : phase j k=other j k := by
 rw [← h j k h0, ← h' j k h0, left, right]

theorem two_half_error (delta eps a b c : Rat)
 (he : eps=8*delta) (ha : a ≤ 2*eps) (hb : b ≤ 3*eps)
 (hc : c ≤ a+b) : c ≤ 40*delta := by grind

theorem halfspace_cauchy_numerator (x y : Rat) :
 29*(x*x+y*y)-(2*x+5*y)*(2*x+5*y)=(5*x-2*y)*(5*x-2*y) := by grind

/-- Cleared real Cayley inverse: writing z=x+iy of modulus one, cot(theta/2)
has y*h=1+x, and (h+i)/(h-i)=z as two real identities. -/
theorem cayley_real_part (x y h : Rat) (hn : x*x+y*y=1)
 (hh : h*y=1+x) (hy : y≠0) : x*h+y=h := by
 have hh' : (x*h+y-h)*y=0 := by grind
 have hz := Rat.mul_eq_zero.mp hh'
 grind

theorem cayley_imag_part (x y h : Rat) (hh : h*y=1+x) :
 y*h-x=1 := by grind

theorem projective_center_on_tree (a b : Nat → Int) (root : Nat)
 (h : ∀ i, a i-a root=b i-b root) :
 ∀ i, b i=a i+(b root-a root) := by
 intro i; have := h i; omega

theorem separation_constants (gamma distance delta : Rat)
 (h : distance*gamma ≤ 48*delta) (hd : distance*gamma ≥ 4) :
 1 ≤ 12*delta := by grind

end Bgs.NativeScalarJetProjectiveInverseFinite
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.ward_subtraction
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.cross_block_unique
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.fill_missing_block
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.two_half_error
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.halfspace_cauchy_numerator
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.cayley_real_part
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.cayley_imag_part
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.projective_center_on_tree
#print axioms Bgs.NativeScalarJetProjectiveInverseFinite.separation_constants
