import Std

/-! Exact finite arithmetic checks for the physical pair-support theorem.
No formalization of semiclassical measures, invariant support or Lie flow. -/
namespace Bgs.NativeCollectiveTotalHopPairSupportFinite

def dirs : List (Int × Int) := [(1,0),(-1,0),(0,1),(0,-1)]
def sub (a b : Int × Int) : Int × Int := (a.1-b.1,a.2-b.2)
def det (a b : Int × Int) : Int := a.1*b.2-a.2*b.1
def canBuild (n : Nat) (a : Int × Int) : Bool :=
  if dirs.contains a then true else
    match n with
    | 0 => false
    | n+1 => dirs.any (fun w => det (sub a w) w != 0 && canBuild n (sub a w))

/-- All 40 nonzero Fourier targets of degree at most four, within the
signed unimodular basis, generated in at most 5 nested brackets. -/
theorem finiteLieReach :
  ∀ a : Fin 9, ∀ b : Fin 9,
    let x := (a.val : Int)-4
    let y := (b.val : Int)-4
    0 < x.natAbs+y.natAbs → x.natAbs+y.natAbs≤4 →
      canBuild 5 (x,y)=true := by decide

theorem primitiveBasis:
  (5*(-4)+3*7 : Int)=1 ∧ (5*3+3*(-5) : Int)=0 ∧
  (7*(-4)+4*7 : Int)=0 ∧ (7*3+4*(-5) : Int)=1 := by decide

/-- Separated denominator ≥8/110², reciprocal <1513. The product of
three degree-one D_j factors has ordinary Fourier mass <10^12. -/
theorem interpolationDenominator : (8 : Nat)*1513>110^2 := by decide
theorem interpolationMass : (4 : Nat)^3*1513^3 < 10^12 := by decide

/-- At most six pair events of Haar measure 1/25. -/
theorem positiveSeparatedMass : (6 : Nat)<25 := by decide

/-- Analytic bracket error budget, starting at 2e−46, after five
factors 4e4 remains below 3e−23. -/
theorem bracketErrorBudget : 2*(40000 : Nat)^5 < 3*10^23 := by decide

/-- First-jet antipodal obstruction: odd exponents and multiples of four
are the only powers detected by the transformed native first coordinate
mod 4 (preserved by multiplication by 3). -/
theorem quarterCongruence :
  ∀ a : Fin 4, (a.val=0 ∨ a.val=1 ∨ a.val=3) →
    (3*a.val)%4=0 ∨ (3*a.val)%4=1 ∨ (3*a.val)%4=3 := by decide

end Bgs.NativeCollectiveTotalHopPairSupportFinite
