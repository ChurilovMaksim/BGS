import Std

/-! Exact finite parity graph support and rational exponent margins.
No formalization of Gibbs pressure, complex analytic response, or quantum rank. -/
namespace Bgs.NativeStrictShannonCollisionFinite

set_option exponentiation.threshold 400

def chi (b : Bool) : Int := if b then -1 else 1

def picked (m i : Nat) (b : Bool) : Int :=
  if m.testBit i then chi b else 1

def graphWeight (m n : Nat) : Int :=
  let a := n.testBit 0
  let b := n.testBit 1
  let c := n.testBit 2
  picked m 0 a * picked m 1 b * picked m 2 c * picked m 3 (a ^^ b ^^ c)

def numerator (m : Nat) : Int :=
  ((List.range 8).map (fun n => chi (n.testBit 0 ^^ n.testBit 1) * graphWeight m n)).sum

def denominator (m : Nat) : Int :=
  ((List.range 8).map (graphWeight m)).sum

/-- Only the two full-shore masks survive in the finite parity graph moment. -/
theorem finiteSameShoreSupport :
    (List.range 16).map numerator = [0,0,0,8,0,0,0,0,0,0,0,0,8,0,0,0] := by
  decide

/-- Normalization's first mixed term uses all four sites. -/
theorem finiteNormalizationSupport :
    (List.range 16).map denominator = [8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8] := by
  decide

/-- Exact integer check underlying the literal Cauchy tail margin. -/
theorem cauchyTailMargin :
    (6 : Nat) * 10^60 < 7 * (10^60-1) := by decide

/-- Cross-multiplied pressure margin: (9e-157)^2/(4*1.2e27)>1e-341. -/
theorem strictPressureMargin :
    (9 : Nat)^2 * 10^341 > 4 * 12 * 10^(2*157+26) := by decide

/-- A single good nonnegative cell obeys its contribution to the trimmed mass cap. -/
theorem typicalTrimCell (p budget : Nat) (h : p ≤ budget) :
    p*p ≤ budget*p := Nat.mul_le_mul_right p h

end Bgs.NativeStrictShannonCollisionFinite

