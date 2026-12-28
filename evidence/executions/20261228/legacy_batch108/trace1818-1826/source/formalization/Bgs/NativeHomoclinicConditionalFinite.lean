import Std
import Std.Tactic

/-! Scoped algebraic integer norm, sign-preserving translation and finite
packing count. Not a formalization of Gibbs theory or disintegration. -/
namespace Bgs.NativeHomoclinicConditionalFinite

def mul (x y : Int × Int) : Int × Int :=
  (x.1*y.1+2*x.2*y.2, x.1*y.2+x.2*y.1)

def star (x : Int × Int) : Int × Int := (x.1,-x.2)

theorem quadraticNorm (a b : Int) : mul (a,b) (star (a,b)) = (a*a-2*b*b,0) := by
  simp [mul,star,Int.mul_neg]
  rw [Int.mul_comm b a]
  omega

theorem signedVertical (a b e f g : Int) (hg : g*g=1) :
  e*a+f*b+g*(-g*(e*a+f*b))=0 := by
  have h : g*(-g*(e*a+f*b)) = -(g*g)*(e*a+f*b) := by
    rw [← Int.mul_assoc, Int.mul_neg]
  rw [h,hg]
  omega

theorem finiteNormNonzero : ∀ a b : Fin 64,
  a.val*a.val=2*b.val*b.val → a.val=0 ∧ b.val=0 := by decide

#print axioms quadraticNorm
#print axioms signedVertical
#print axioms finiteNormNonzero
end Bgs.NativeHomoclinicConditionalFinite
