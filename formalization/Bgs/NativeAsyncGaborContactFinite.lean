import Lean
/-! Exact finite constituent checks of the asynchronous Gabor contact theorem.
This file does not formalize Fejér estimates, packet propagation or the BGS limit. -/
namespace Bgs.NativeAsyncGaborContactFinite

def signedTerms : List Int → List Int
  | [] => [1]
  | x :: xs => signedTerms xs ++ (signedTerms xs).map (fun c => (-x)*c)

theorem sumScale (k : Int) (xs : List Int) :
    (xs.map (fun x => k*x)).sum = k*xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [ih, Int.mul_add]

theorem signedComplement (xs : List Int) :
    (signedTerms xs).sum = (xs.map (fun x => 1-x)).prod := by
  induction xs with
  | nil => simp [signedTerms]
  | cons x xs ih =>
    simp [signedTerms, sumScale, ih]; grind

theorem finiteBipartiteSingleton (h : Nat) (hh : h ≥ 1) :
    h = 1 ∨ h ≥ 2 := by omega

theorem overlapExcess (two large : Nat) (h : large ≥ 1) :
    2*(two + large)+1 ≤ 2*two + 3*large := by omega

theorem packetFrobeniusScaling (n v : Rat) (hn : n ≠ 0) :
    n*((v/n^2)^2)=v^2/n^3 := by grind

theorem twoShoreAbsSquare (a b c d : Int) :
    (a*c+b*d)^2+(b*c-a*d)^2=(a^2+b^2)*(c^2+d^2) := by grind

theorem fourGapAmgm (a b : Int) : 0 ≤ (a-b)*(a-b) :=
  by
    by_cases h : 0 ≤ a-b
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem twoGapSquareIdentity (a b : Int) :
    a*a+b*b-2*a*b=(a-b)*(a-b) := by grind

def ch : Nat → Nat → Nat
 | 0, 0 => 1
 | 0, _+1 => 0
 | _+1, 0 => 1
 | n+1, k+1 => ch n k + ch n (k+1)

-- Distinguish an occupied date of a cyclic 8-clock, with three marked dates.
theorem rootedGapsEight :
    (List.range 6).map (fun l => 8*ch (8-(l+1)-1) 1)=[48,40,32,24,16,8] ∧
    48+40+32+24+16+8=3*ch 8 3 := by decide

-- A temporal 3-star has four vertices, so it costs two powers after squaring,
-- not the three powers that a matching with three edges would cost.
theorem sharedEndpointNotMatching : 1+3 < 2*(3:Nat) := by decide

#print axioms sumScale
#print axioms signedComplement
#print axioms finiteBipartiteSingleton
#print axioms overlapExcess
#print axioms packetFrobeniusScaling
#print axioms twoShoreAbsSquare
#print axioms fourGapAmgm
#print axioms twoGapSquareIdentity
#print axioms rootedGapsEight
#print axioms sharedEndpointNotMatching
end Bgs.NativeAsyncGaborContactFinite

