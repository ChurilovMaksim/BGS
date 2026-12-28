import Std

/-! Finite 32-site winding and protected action arithmetic for a true
second-clock parity projection. No quantum stationary phase or limiting
circle dynamics is formalized here. -/
namespace Bgs.SecondClockProtectedParityFinite

def winding (i j : Int) : Int × Int := (4*i-3*j,-3*i+2*j)
def color (i j : Int) : Int × Int := ((winding i j).1 % 2,(winding i j).2 % 2)
def sites : List (Int × Int) := (List.range 4).flatMap (fun i => (List.range 8).map (fun j => (Int.ofNat i,Int.ofNat j)))
def bare (i j : Int) : Int :=
  let q := 2*i
  let p := j
  let x := 3*q-4*p
  let y := -2*q+3*p
  let z := 3*x-4*y
  let np := (winding i j).2
  (-(3*x*x-2*x*q+3*q*q)-(3*z*z-2*z*x+3*x*x)-64*np*q) % 512

def countColor (c : Int × Int) : Nat := (sites.filter (fun z => color z.1 z.2 == c)).length

def countBare (c : Int × Int) (a : Int) : Nat :=
  (sites.filter (fun z => color z.1 z.2 == c && bare z.1 z.2 == a)).length

theorem allColors : countColor (0,0)=8 ∧ countColor (1,0)=8 ∧
  countColor (0,1)=8 ∧ countColor (1,1)=8 := by decide

theorem colorFormula :
  (sites.all (fun z => color z.1 z.2 == (z.2 % 2,z.1 % 2))) = true := by decide

-- All protected bare actions at denominator 512; 1/4 -> 128, etc.
theorem pureActions : countBare (0,0) 0=2 ∧ countBare (0,0) 128=2 ∧
  countBare (0,0) 256=2 ∧ countBare (0,0) 384=2 := by decide

theorem mixedActions : countBare (1,0) 416=4 ∧ countBare (1,0) 160=4 := by decide

theorem halfResidue : (416:Nat) - 160 = 512 / 2 := by decide

theorem widthMargin : 9 * (10:Nat)^69 * 100000 + 2 * 100000 * 1000000
    < 1000000 * (10:Nat)^69 := by decide

#print axioms allColors
#print axioms colorFormula
#print axioms pureActions
#print axioms mixedActions
#print axioms halfResidue
#print axioms widthMargin
end Bgs.SecondClockProtectedParityFinite
