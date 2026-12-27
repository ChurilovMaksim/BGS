import Mathlib.Tactic

/-! Arithmetic kernels only for historical FM-024–027.
No algebraic-number valuation, rank lift, analytic Schur argument,
Lindemann-Weierstrass, matrix simplicity or WKB proof is formalized. -/
namespace Bgs.Fm024027Elementary

/-- FM-024: multiplicity arithmetic after the characteristic-zero cubic
identity and trace computation. -/
theorem seven_multiplicities (a b c : ℤ)
    (hs : a+b+c=7) (ha : a-c=1) (hb : b-c=0) :
    a=3 ∧ b=2 ∧ c=2 := by
  constructor
  · omega
  constructor <;> omega

theorem seven_commutant_dim : (3:ℕ)^2+2^2+2^2=17 := by norm_num

/-- FM-025: updated weighted-interval denominator cost, with p=5^s. -/
theorem interval_toll (s p : ℤ) :
    5*((4*s-1)*p+1)+4*(5*p-1)=(4*(s+1)-1)*(5*p)+1 := by ring

/-- FM-025: lower bound from raw interval weight minus denominator toll. -/
theorem interval_margin (s p : ℤ) :
    56*(s+1)*p-((4*s-1)*p+1)=(52*s+57)*p-1 := by ring

/-- FM-025: new diagonal self-energy minus parameter scale. -/
theorem analytic_parameter_gain (s p : ℤ) :
    2*((52*s+57)*p-1)-(5*p-1)-(25*p-1)=(104*s+84)*p := by ring

theorem spectral_gain (s p : ℤ) (hs : 0 ≤ s) (hp : 1 ≤ p) :
    0 < 2*((52*s+57)*p-1)-2*(5*p-1)-1 := by
  have h : 0 ≤ s*p := mul_nonneg hs (by omega)
  nlinarith

/-- FM-026: one partial orbit contributes deficit 32 in either case. -/
theorem partial_orbit_deficits :
    7*7-(3^2+2^2+2^2:ℕ)=32 ∧
    7*14-(4^2+5^2+5^2:ℕ)=32 := by norm_num

end Bgs.Fm024027Elementary
