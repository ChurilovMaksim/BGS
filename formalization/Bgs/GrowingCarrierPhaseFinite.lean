import Std

/-! Narrow carrier, affine-preimage, and charge-budget algebra only.
This does not formalize probability Fourier inversion, thermodynamic
estimates, phase equidistribution, or full BGS. -/
namespace Bgs.GrowingCarrierPhaseFinite

/-- One sign-balanced distinct quartet of consecutive clocks. -/
theorem quartetCarrier (a : Int) : a+(a+3) = (a+1)+(a+2) := by omega

/-- Independent balanced groups preserve the exact signed carrier. -/
theorem addCarrier (a b c d : Int) (h1 : a=b) (h2 : c=d) : a+c=b+d := by omega

/-- An equal-period ordered pair alone exceeds the good-row gcd cutoff. -/
theorem repeatedClockBad (m gcdsum T : Nat) (hm : m≤gcdsum) (ht : T<m) :
    ¬ gcdsum≤T := by omega

/-- A list of bad-row budgets (each at least T) contributes at least
T times the bad count to the total row budget. -/
theorem badBudget (xs : List Nat) (T : Nat) (h : ∀ x∈xs, T≤x) :
    xs.length*T ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as, T≤x := by
      intro x hx
      exact h x (by simp [hx])
    have hr := ih ht
    simp only [List.length_cons,Nat.add_mul,Nat.one_mul,List.sum_cons]
    omega

/-- Integer-unit Markov bookkeeping for the bad-row fraction. -/
theorem badMarkov (num T total : Nat) (h : num*T≤total) (hT : 0<T) :
    num≤total/T := (Nat.le_div_iff_mul_le hT).2 h

/-- The good-slot projection of an attained affine fiber is a preimage
coset. An additive-integer shadow of the finite toral group relation. -/
theorem affineProjection (f : Int→Int) (B : Int→Prop) (eta x x0 : Int)
    (hf : ∀ a b, f (a-b)=f a-f b)
    (hB : ∀ a b, B a→B b→B (a-b))
    (h0 : B (eta-f x0)) : B (eta-f x) ↔ B (f (x-x0)) := by
  constructor
  · intro hx
    have hb := hB (eta-f x0) (eta-f x) h0 hx
    rw [hf]
    have he : eta-f x0-(eta-f x) = f x-f x0 := by omega
    rwa [he] at hb
  · intro hx
    rw [hf] at hx
    have hb := hB (eta-f x0) (f x-f x0) h0 hx
    have he : eta-f x0-(f x-f x0) = eta-f x := by omega
    rwa [he] at hb

/-- Factored Fourier coefficient weights with one uniform bound per
charged factor: multiplying nonnegative upper bounds. -/
theorem chargeFactor (a b c d : Nat) (h1 : a≤c) (h2 : b≤d) :
    a*b≤c*d := Nat.mul_le_mul h1 h2

/-- Growth of the nonconstant remainder in a positive polynomial product
under one more normalized factor (algebra in nonnegative integer units).
A constant term a≤base and nonconstant b can be replaced by base+b. -/
theorem chargeStep (a b base total cap : Nat) (ha : a≤base) (ht : total≤cap) :
    (a+b)*total ≤ (base+b)*cap :=
  Nat.mul_le_mul (Nat.add_le_add_right ha _) ht

/-- Raw good exponential decay survives bounded bad and determinant
losses whenever their combined exponent fits the certified margin. -/
theorem rawMargin (good bad loss target : Int) (h : bad+loss≤good-target) :
    -good+bad+loss≤ -target := by omega

/-- Two decoded-law test transports plus weighted smoothing error are
combined once, not once per Fourier mode. -/
theorem transportBudget (e left right errSmooth smooth errHarmonic harmonic out : Nat)
    (hl : left≤e) (hr : right≤e) (hs : errSmooth≤smooth)
    (hh : errHarmonic≤harmonic) (ho : out≤left+right+errSmooth+errHarmonic) :
    out≤2*e+smooth+harmonic := by omega

end Bgs.GrowingCarrierPhaseFinite
#print axioms Bgs.GrowingCarrierPhaseFinite.quartetCarrier
#print axioms Bgs.GrowingCarrierPhaseFinite.addCarrier
#print axioms Bgs.GrowingCarrierPhaseFinite.repeatedClockBad
#print axioms Bgs.GrowingCarrierPhaseFinite.badBudget
#print axioms Bgs.GrowingCarrierPhaseFinite.badMarkov
#print axioms Bgs.GrowingCarrierPhaseFinite.affineProjection
#print axioms Bgs.GrowingCarrierPhaseFinite.chargeFactor
#print axioms Bgs.GrowingCarrierPhaseFinite.chargeStep
#print axioms Bgs.GrowingCarrierPhaseFinite.rawMargin
#print axioms Bgs.GrowingCarrierPhaseFinite.transportBudget
