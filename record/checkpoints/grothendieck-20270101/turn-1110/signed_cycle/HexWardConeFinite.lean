import Lean

namespace Bgs.HexWardConeFinite

/-- Exact anchor intersection endpoints for any finite list of offsets.
    The input a,b are the attained min and max of the offsets together with zero.
    This is the elementary combinatorial part of the continuous diameter taper,
    not a formalization of the measure-theoretic cone theorem. -/
theorem anchorExtrema (z : List Int) (L a b x : Int)
    (ha : a ≤ 0) (hb : 0 ≤ b)
    (hlo : ∀ d ∈ z, a ≤ d) (hhi : ∀ d ∈ z, d ≤ b)
    (attLo : a = 0 ∨ a ∈ z) (attHi : b = 0 ∨ b ∈ z) :
    (0 ≤ x ∧ x < L ∧ ∀ d ∈ z, 0 ≤ x+d ∧ x+d < L) ↔
      -a ≤ x ∧ x < L-b := by
  constructor
  · intro h
    obtain ⟨hx0, hxL, halls⟩ := h
    constructor
    · rcases attLo with hzero | hm
      · omega
      · have hh := halls a hm
        omega
    · rcases attHi with hzero | hm
      · omega
      · have hh := halls b hm
        omega
  · intro h
    obtain ⟨hxlo,hxhi⟩ := h
    refine ⟨by omega, by omega, ?_⟩
    intro d hd
    have hl := hlo d hd
    have hh := hhi d hd
    omega

def intRange (m : Nat) : List Int :=
  (List.range (2*m+1)).map (fun n : Nat => (Int.ofNat n)-(Int.ofNat m))

def hexLevel (u v : Int) : Nat := max (max u.natAbs v.natAbs) (u+v).natAbs

def levelPairs (m : Nat) : List (Int × Int) :=
  ((intRange m).flatMap (fun x => (intRange m).map (fun y => (x,y)))).filter
    (fun z => hexLevel z.1 z.2 == m)

def countAxis (m : Nat) : Nat :=
  ((levelPairs m).filter (fun z => z.1*z.2*(z.1+z.2) == 0)).length

def countInterior (m : Nat) : Nat :=
  ((levelPairs m).filter (fun z => !(z.1*z.2*(z.1+z.2) == 0))).length

def weight (n : Int) : Int := (n.natAbs : Int)^2 + 1

def hexSum (m : Nat) : Int :=
  ((levelPairs m).map (fun z => weight z.1 * weight z.2 * weight (-z.1-z.2))).sum

def wedgeSum (m : Nat) : Int :=
  6 * (weight 0 * weight m^2 +
    (((List.range (m-1)).map (fun k : Nat => weight (Int.ofNat (k+1)) * weight (Int.ofNat (m-k-1)))).sum)
      * weight m)

theorem levelOne : countAxis 1 = 6 ∧ countInterior 1 = 0 := by decide
theorem levelTwo : countAxis 2 = 6 ∧ countInterior 2 = 6 := by decide
theorem levelFive : countAxis 5 = 6 ∧ countInterior 5 = 24 := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem hexWeightedSeven : hexSum 7 = wedgeSum 7 := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem hexWeightedEleven : hexSum 11 = wedgeSum 11 := by decide

/-- Removing the zero-axis terms changes the exact Ward sum. -/
theorem adverseAxisFive : countInterior 5 ≠ (levelPairs 5).length := by decide

#print axioms anchorExtrema
#print axioms levelOne
#print axioms levelTwo
#print axioms levelFive
#print axioms hexWeightedSeven
#print axioms hexWeightedEleven
#print axioms adverseAxisFive
end Bgs.HexWardConeFinite
