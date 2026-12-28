import Std

/-! Exact finite guards only, not a formalization of Egorov, Anosov or Sine₂. -/
namespace FixedPhysicalArithmeticCover
set_option maxHeartbeats 0
set_option maxRecDepth 10000

abbrev V := Nat × Nat

def allLabels : List V :=
  (List.range 41).flatMap (fun x => (List.range 41).map (fun y => (x,y)))

def c (v : V) : V :=
  ((3*v.1+2*v.2)%41,(4*v.1+3*v.2)%41)

def cdual (v : V) : V :=
  ((3*v.1+37*v.2)%41,(39*v.1+3*v.2)%41)

def iter (f : V → V) : Nat → V → V
  | 0, v => v
  | n+1, v => f (iter f n v)

def negative (v : V) : V := ((41-v.1)%41,(41-v.2)%41)

def fixedCount (m : Nat) : Nat :=
  (allLabels.filter (fun v => iter c m v == v)).length

def labelId (v : V) : Nat := 41*v.1+v.2

def orbitMin (v : V) : Nat :=
  ((List.range 5).map (fun j => labelId (iter cdual j v))).foldl min (41*41)

def nonzeroReps : List V :=
  allLabels.filter (fun v => labelId v != 0 && labelId v == orbitMin v)

theorem exactFixedCounts :
    (List.range 5).map (fun j => fixedCount (j+1)) = [1,1,1,1,1681] := by
  decide

theorem noNonzeroAntipodalOrbit :
    allLabels.all (fun v =>
      labelId v == 0 || (List.range 5).all (fun j => iter cdual j v != negative v)) = true := by
  decide

theorem nonzeroOrbitRepresentatives : nonzeroReps.length = 336 := by
  decide

theorem oppositeOrbitPairs :
    (nonzeroReps.filter (fun v => orbitMin v < orbitMin (negative v))).length = 168 := by
  decide

theorem lowerMultiplicityRounded : (7*5 < 41-4) ∧ (41+4 ≤ 9*5) := by
  decide

theorem fixedPhysicalErrorMargin :
    (14 * (2*10^9 : Nat) < 10^80) ∧
    (3*7*2*200000 < (10^10 : Nat)) := by
  decide

-- 1/4 - 1/(2*41^2) - 4/1000 > 24/100
theorem continuousLawGapCrossMultiplied :
    6 * (2*41^2 : Nat) > 1000 := by
  decide

-- (1 - 41^-2)/2 > 1/4
theorem abelGapCrossMultiplied :
    4*(41^2-1 : Nat) > 2*41^2 := by
  decide

#print axioms exactFixedCounts
#print axioms noNonzeroAntipodalOrbit
#print axioms nonzeroOrbitRepresentatives
#print axioms oppositeOrbitPairs
#print axioms lowerMultiplicityRounded
#print axioms fixedPhysicalErrorMargin
#print axioms continuousLawGapCrossMultiplied
#print axioms abelGapCrossMultiplied
end FixedPhysicalArithmeticCover
