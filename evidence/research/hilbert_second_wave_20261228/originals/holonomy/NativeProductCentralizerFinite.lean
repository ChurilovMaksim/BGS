import Std

/-!
Finite algebraic guards for the native product-centralizer and dissociation proofs.
No floating point, external solver, axioms, or `sorry`. These lemmas do not
formalize Gibbs mixing, the native Fourier response, physical Egorov, or a full BGS result.
-/

namespace Bgs.NativeProductCentralizerFinite

/-- Two entries of BL=LB for L=((3,-4),(-2,3)) force the integral block shape. -/
theorem commutingBlockShape (a b c d : Int)
    (h₁ : 3*a-2*b = 3*a-4*c) (h₂ : -4*a+3*b = 3*b-4*d) :
    b = 2*c ∧ a = d := by omega

/-- For commuting blocks the response peak (7,0) detects every coefficient. -/
theorem peakDeterminesBlock (a b c d A B C D : Int)
    (h₁ : b = 2*c) (h₂ : a = d) (h₃ : B = 2*C) (h₄ : A = D)
    (h₅ : 7*a = 7*A) (h₆ : 7*b = 7*B) :
    a = A ∧ b = B ∧ c = C ∧ d = D := by omega

/-- L-fixed translations have both doubled coordinates integral (lifted relation). -/
theorem fixedTranslationLift (x y u v : Int)
    (h₁ : 2*x-4*y = u) (h₂ : -2*x+2*y = v) :
    2*y = -u-v ∧ 2*x = -u-2*v := by omega

/-- The arithmetic 7-versus-2 stabilizer test in scaled integral coordinates. -/
theorem anchorBezoutCombination (x u v : Int)
    (h₁ : 7*x = u) (h₂ : 2*x = v) :
    x = u - 3*v := by omega

/-- On any common integral probability scale 0<m/d<1, (m/d)^2<m/d. -/
theorem strictMixedRowPeak (m d : Nat) (hm : 0 < m) (hmd : m < d) :
    m*m < m*d := Nat.mul_lt_mul_of_pos_left hmd hm

/-- The first out-of-band balanced word is forced by the cat's integer recurrence. -/
theorem degreeFiveResonance (s₀ s₁ s₂ s₃ : Int)
    (h₂ : s₂ = 6*s₁-s₀) (h₃ : s₃ = 6*s₂-s₁) :
    s₃-5*s₂-5*s₁+s₀ = 0 := by omega

/-- A largest term strictly above every allowed tail cannot give zero. -/
theorem dominantDigitNoZero (head tail : Int) (h : tail < head) :
    head-tail ≠ 0 := by omega

end Bgs.NativeProductCentralizerFinite

