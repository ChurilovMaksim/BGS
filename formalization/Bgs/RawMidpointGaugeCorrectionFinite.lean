import Lean

/-! Finite algebra for the odd-dimensional modular/ordinary-midpoint change of
coordinates. No assertion here about a trace limit, or the full analytic proof. -/
namespace Bgs.RawMidpointGaugeCorrectionFinite

/-- At odd modulus `2*s+1`, the doubled phase difference is `N*k*l`. -/
theorem doubledPhase (s j k l : Int) :
    2*k*(j+(s+1)*l) - k*(2*j+l) = (2*s+1)*k*l := by grind

/-- Multiplication of the ordinary midpoint matrices in the indicated order. -/
theorem productPhase (j k l a b : Int) :
    k*(2*j+l) + a*(2*(j+l)+b) - (k+a)*(2*j+l+b) = a*l-k*b := by grind

/-- The cocycle from rephasing agrees with the symplectic parity. -/
theorem productParityLift (k l a b : Int) :
    (k+a)*(l+b)-k*l-a*b-(k*b-l*a) = 2*l*a := by grind

theorem flightParityLift (k l : Int) :
    (3*k+2*l)*(4*k+3*l)-k*l = 2*(6*k*k+8*k*l+3*l*l) := by grind

/-- Raw Fourier numerators of the odd-q part of r(q), on one transverse shore. -/
def modes : List (Int × Int) := [(-7,-2),(-1,2),(1,2),(7,-2)]

def sameClassWeight (n x : Int) : Int :=
    (modes.map (fun v => if (v.1-x)%n == 0 then v.2 else 0)).sum

/-- This double sum counts a class weight squared once (not once per representative). -/
def collisions (n : Int) : Int :=
    (modes.map (fun v => v.2 * sameClassWeight n v.1)).sum

theorem zeroAtThree : collisions 3 = 0 := by decide
theorem exceptionAtSeven : collisions 7 = 24 := by decide
theorem separatedAtFive : collisions 5 = 16 := by decide
theorem separatedAtFortyOne : collisions 41 = 16 := by decide

theorem genericNormalizedEnergy : (4*2*25*16 : Nat)*5000 = 4000^2 := by decide
theorem exceptionalNormalizedEnergy : (4*2*25*24 : Nat)*10000 = 3*4000^2 := by decide

private theorem smallNonzeroMod {n x : Int} (a : 0 < x) (b : x < n) :
    x % n ≠ 0 ∧ (-x) % n ≠ 0 := by
  constructor
  · intro h
    have := Int.le_of_dvd a (Int.dvd_of_emod_eq_zero h)
    omega
  · intro h
    have := Int.le_of_dvd a (Int.dvd_neg.mp (Int.dvd_of_emod_eq_zero h))
    omega

theorem separatedLarge {n : Int} (h : 14 < n) : collisions n = 16 := by
  obtain ⟨p2,m2⟩ := smallNonzeroMod (n:=n) (x:=2) (by omega) (by omega)
  obtain ⟨p6,m6⟩ := smallNonzeroMod (n:=n) (x:=6) (by omega) (by omega)
  obtain ⟨p8,m8⟩ := smallNonzeroMod (n:=n) (x:=8) (by omega) (by omega)
  obtain ⟨p14,m14⟩ := smallNonzeroMod (n:=n) (x:=14) (by omega) (by omega)
  simp (config := { decide := true }) [collisions, sameClassWeight, modes, List.sum, p2, m2, p6, m6, p8, m8, p14, m14]

theorem allOddFoldedWeights {n : Int} (hn : 3 ≤ n) (ho : n % 2 = 1) :
    collisions n = (if n = 3 then 0 else if n = 7 then 24 else 16) := by
  by_cases large : 14 < n
  · have ne3 : n ≠ 3 := by omega
    have ne7 : n ≠ 7 := by omega
    simp [separatedLarge large, ne3, ne7]
  · have cases : n=3 ∨ n=5 ∨ n=7 ∨ n=9 ∨ n=11 ∨ n=13 := by omega
    rcases cases with rfl | rfl | rfl | rfl | rfl | rfl <;> decide

#print axioms separatedLarge
#print axioms allOddFoldedWeights
#print axioms doubledPhase
#print axioms productPhase
#print axioms productParityLift
#print axioms flightParityLift
#print axioms zeroAtThree
#print axioms exceptionAtSeven
#print axioms separatedAtFive
#print axioms separatedAtFortyOne
#print axioms genericNormalizedEnergy
#print axioms exceptionalNormalizedEnergy
end Bgs.RawMidpointGaugeCorrectionFinite
