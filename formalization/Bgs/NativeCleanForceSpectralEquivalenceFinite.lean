import Std
/- The exact two-edge and nonnormal splitting algebra in the physical
   clean-force theorem. No assumptions of asymptotic estimates are disguised
   as a formalized native analytic proof. -/
namespace BGS.NativeCleanForceSpectralEquivalenceFinite

/-- Two consecutive finite Weyl innovations obey the Cayley-Hamilton identity
    before residue reduction. -/
theorem innovationSecondCoordinate (k b e₁ e₂ f₂ : Int) :
    (4*(3*k+2*b+e₁)+3*(4*k+3*b+e₂)+f₂)-6*(4*k+3*b+e₂)+b
      = 4*e₁-3*e₂+f₂ := by omega

theorem innovationFirstCoordinate (k b e₁ e₂ f₁ : Int) :
    (3*(3*k+2*b+e₁)+2*(4*k+3*b+e₂)+f₁)-6*(3*k+2*b+e₁)+k
      = -3*e₁+2*e₂+f₁ := by omega

theorem forceMargin (h a b c : Int)
    (a₁ : -h ≤ a) (a₂ : a ≤ h) (b₁ : -h ≤ b) (b₂ : b ≤ h)
    (c₁ : -h ≤ c) (c₂ : c ≤ h) :
    -8*h ≤ 4*a-3*b+c ∧ 4*a-3*b+c ≤ 8*h := by omega

/-- The nonnormal slow projection as a map; no dimension, linearity or
    scalar field assumption is necessary for the hard algebraic identities. -/
def slow {E H : Type} (j : E → H) (r : E → E) (c : H → E) (l : H → H)
    (v : H) : H := j (r (r (c (l v))))

section Memory
variable {E H : Type} (j : E → H) (q r : E → E) (c : H → E) (l : H → H)
variable (forget : ∀ x, c (j x) = q x) (inter : ∀ x, l (j x) = j (q x))
variable (mem₂ : ∀ v, l (l v) = j (c (l v)))
variable (left : ∀ x, r (q x) = x) (right : ∀ x, q (r x) = x)

include forget inter left in
theorem slowFix (x : E) : slow j r c l (j x) = j x := by
  simp only [slow, inter, forget, left]

include forget inter left in
theorem projection (v : H) :
    slow j r c l (slow j r c l v) = slow j r c l v := by
  exact slowFix j q r c l forget inter left _

include forget inter mem₂ left right in
theorem commutation (v : H) :
    slow j r c l (l v) = l (slow j r c l v) := by
  simp only [slow, mem₂, inter, forget, left, right]

include inter mem₂ right in
theorem nilpotenceByTwo (v : H) :
    l (l (slow j r c l v)) = l (l v) := by
  calc
    l (l (slow j r c l v)) = j (c (l v)) := by simp only [slow, inter, right]
    _ = l (l v) := (mem₂ v).symm

include inter mem₂ right in
theorem fastSquare (v zero : H) (h : slow j r c l v = zero) (lz : l zero = zero) :
    l (l v) = zero := by
  rw [← nilpotenceByTwo j q r c l inter mem₂ right v, h, lz, lz]

end Memory

theorem scalarRemaining (n slowCount : Nat) (h : n ≤ slowCount) :
    n-1 ≤ slowCount-1 := by omega

/-- Rational form of 2(2.72)(79/50)9/1000 < .08. -/
theorem nativeTailPrice : (2*272*79*9*100 : Nat) < 8*100*50*1000 := by decide
end BGS.NativeCleanForceSpectralEquivalenceFinite
