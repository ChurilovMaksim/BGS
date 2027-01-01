import Std
namespace CanonicalDiameterFinite
/-- Integer analogue of the exact interval layer-cake; admissible left endpoints
form the interval [hi−t,lo], with open-length `(t-(hi-lo))_+`. -/
theorem layerLength (lo hi t : Int) (h : lo≤hi) (ht : 0≤t) :
  max 0 (lo-(hi-t)) = max 0 (t-(hi-lo)) := by omega

theorem intervalMembership (x t lo hi : Int) (h : lo≤hi) :
  ((x≤lo) ∧ (hi≤x+t)) ↔ ((hi-t≤x) ∧ (x≤lo)) := by omega
/-- Diameter and anchor-relative max have the exact comparability required by the slide support. -/
theorem diameterComparability (lo hi : Int) (hlo : lo≤0) (hhi : 0≤hi) :
  max (-lo) hi ≤ hi-lo ∧ hi-lo ≤ 2*max (-lo) hi := by omega

theorem separatedBins (x y a b gap : Int) (ha : x≤a) (hb : b≤y) (hg : a+gap≤b) : gap≤y-x := by omega
/-- Exact rational proxy for h=K^-1/2, mollification e=K^-2/3 local derivative
orders and e=K^-4/5 global squared-phase smoothing. Exponents are cross-multiplied. -/
theorem localAmplitudeFirst : 2*1 < 3*1 := by decide
theorem packetThirdDerivativeMargin : 2*2*2 < 3*3 := by decide
theorem packetMollificationHSMargin : 3 < 4 := by decide
theorem smoothedPhaseHSDecay : 3*5 < 4*4 := by decide
theorem smoothedDerivativeHSDecay : 4 < 5 := by decide
/-- In proxy N=B² and t=(log N)^(1/4), d=B*t³,J=B*t²,
    source count k satisfies k*d≤N; here it yields k*t³≤B. -/
theorem sourceBudget (k B t : Nat) (hB : 0<B) (h : k*(B*t^3)≤B*B) : k*t^3≤B := by
  have h' : (k*t^3)*B ≤ B*B := by
    simpa [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using h
  exact Nat.le_of_mul_le_mul_right h' hB
/-- Then the product count times a log proxy divided by J is bounded by 1/t;
    polynomial growth of t makes the strict margin. -/
theorem cutMargin (k B t : Nat) (h : k*t^3≤B) : k*t^4≤B*t := by
  have h' := Nat.mul_le_mul_right t h
  simpa [Nat.pow_succ, Nat.mul_assoc] using h'

def checkBins (x y : Nat) : Bool := if x+2≤y then x*4+3≤y*4-1 else true

theorem boundedBinSeparation : (List.range 96).all (fun x => (List.range 96).all (fun y => checkBins x y)) = true := by decide +kernel
end CanonicalDiameterFinite
