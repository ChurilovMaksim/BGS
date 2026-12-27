import Std

/-! Exact finite arithmetic kernels for the native polynomial same-offset gap.
Not a formalization of the weighted analytic algebra, spectral norm or Egorov. -/
namespace Bgs.NativeEqualOffsetPolynomialGapFinite

/-- Only one momentum-dependent source can alias into the transformed -1 hop. -/
theorem transformedNegativeStripe (a b : Int)
    (ha : a = -1 ∨ a=0 ∨ a=1) (h : 3*a+4*b = -1) :
    a = 1 ∧ b = -1 := by omega

theorem transformedPositiveStripe (a b : Int)
    (ha : a = -1 ∨ a=0 ∨ a=1) (h : 3*a+4*b = 1) :
    a = -1 ∧ b = 1 := by omega

/-- Actual bare recurrence coordinates. -/
theorem bareChronologicalRecurrence :
    (3*4+4*3 : Int)=24 ∧ (2*4+3*3 : Int)=17 ∧
    24=6*4-0 ∧ 17=6*3-1 := by decide

/-- Exact opposite-hop crossing. -/
theorem transformedMixedMode :
    (3*1+4*(-1) : Int) = -1 ∧ (2*1+3*(-1) : Int) = -1 := by decide

/-- Native ratio r=(-7+24i)/25, so |1-r|=8/5. -/
theorem phaseRatioSquared :
    (-7-25 : Int)^2+24^2 = 1600 ∧ (8:Nat)^2*25 = 1600 := by decide

/-- Exact leading symplectic forms for the primitive commutator construction. -/
theorem primitiveBracketForms :
    ((-1)*0-(-1)*1 : Int)=1 ∧ (0*1-(-1)*1 : Int)=1 ∧
    (1*0-1*(-1) : Int)=1 ∧ (0*(-1)-1*(-1) : Int)=1 := by decide

/-- Distinct limiting interpolation nodes have integer spacing in b. -/
theorem interpolationSpacing (b c s : Int) :
    (4*b-3*s)-(4*c-3*s)=4*(b-c) := by omega

/-- Uniform nested commutator support-growth arithmetic. -/
theorem nestedSupportBound (j : Nat) :
    82+68*j ≤ 150*(j+1) := by omega

/-- Explicit eight-factor norm budget. -/
theorem interpolationBudget :
    (50 : Nat)^8 * 10^16 < 10^30 := by decide

/-- Weighted commutator absorption (after multiplication by two). -/
theorem halfAbsorption (M B : Nat) (h : 2*M ≤ 2*B+M) :
    M ≤ 2*B := by omega

/-- Squared degree exponent bookkeeping. -/
theorem squaredGapExponent : (11 : Nat)*2 =22 := by decide

end Bgs.NativeEqualOffsetPolynomialGapFinite

