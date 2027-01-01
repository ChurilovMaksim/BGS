import Lean
namespace Bgs.StationaryOverlapFinite

def pell : Nat → Nat × Nat
 | 0 => (1,0)
 | m+1 => let (a,b) := pell m; (3*a+2*b,4*a+3*b)

def a (m : Nat) : Nat := (pell m).1
def b (m : Nat) : Nat := (pell m).2

def validHarmonic (k l : Int) : Bool :=
  decide (Int.natAbs k ≤ 9 ∧ Int.natAbs l ≤ 1 ∧ (l ≠ 0 → Int.natAbs k ≤ 8))

def uniqueHarmonic (m j : Nat) (k l : Int) : Bool :=
  let qnum := Int.ofNat (b (m-j)+b j)
  let pnum := Int.ofNat (a (m-j)) - Int.ofNat (a j)
  let target := Int.ofNat (8*b m+a m-1)
  if validHarmonic k l && decide (k*qnum+l*pnum=target) then
    decide (j=m ∧ k=8 ∧ l=(-1))
  else true

def harmonicCheck : Bool :=
  (List.range 70).all fun m0 =>
    let m:=m0+1
    (List.range m).all fun j0 =>
      let j:=j0+1
      (List.range 19).all fun k0 =>
        (List.range 3).all fun l0 =>
          uniqueHarmonic m j (Int.ofNat k0-9) (Int.ofNat l0-1)

theorem actual_seventy_unique_harmonics : harmonicCheck = true := by native_decide

def separatedCheck : Bool :=
  (List.range 69).all fun k =>
    let m:=k+1
    let x:= (a (m+1)-1)*b m
    let y:= (a m-1)*b (m+1)
    decide (2*(x-y)*6^70 > b m*b (m+1))

theorem bare_hessian_separation : separatedCheck = true := by native_decide

theorem literal_branch_remainder_small :
    400*10^9*70*6^70 < (10:Nat)^80 := by decide

theorem literal_cross_hessian_remainder_small :
    2*10^12*6^70 < (10:Nat)^80 := by decide

theorem matrix_elementary_recurrence (x y : Nat) :
    4*(3*x+2*y)+3*(4*x+3*y) = 6*(4*x+3*y)-y := by omega

end Bgs.StationaryOverlapFinite
