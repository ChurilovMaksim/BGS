import Bgs.PrimitiveEdgeFourierVariance

/-! Exact finite mixed Green–Kubo coefficient, with denoms/pi stripped.
The analytic separation proof reduces to d=0,...,4 and |j|<=6. -/
set_option autoImplicit false
namespace Bgs.EdgeMixedVariance
open PrimitiveEdgeFourierVariance

abbrev Pair := Int × Int
def add (x y : Pair) : Pair := (x.1+y.1,x.2+y.2)
def scale (c : Int) (x : Pair) : Pair := (c*x.1,c*x.2)
def qmul (x y : Pair) : Pair := (x.1*y.1+2*x.2*y.2,x.1*y.2+x.2*y.1)
def cmul (x y : Pair) : Pair := (x.1*y.1-x.2*y.2,x.1*y.2+x.2*y.1)
def Tinv (n : Mode) : Mode := (3*n.1-2*n.2,-4*n.1+3*n.2)
def invIt : Nat → Mode → Mode
  | 0,n => n
  | j+1,n => Tinv (invIt j n)
def source (n : Mode) : Pair :=
  let w := n.1-n.2
  let c := coeff n
  (-w*c.2,w*c.1)
def table : Std.HashMap Mode Pair := Id.run do
  let mut h : Std.HashMap Mode Pair := {}
  for n in support do
    for j in List.range 7 do
      let p := iterate j n
      h := h.insert p (add (h.getD p (0,0)) (source n))
      if j != 0 then
        let q := invIt j n
        h := h.insert q (add (h.getD q (0,0)) (source n))
  return h

def pell : Nat → Pair
  | 0 => (1,0)
  | j+1 => qmul (pell j) (3,-2)

def sums : List Pair := Id.run do
  let h := table
  let ns := support
  let mut out : Array Pair := #[]
  for d in List.range 5 do
    let mut res : Pair := (0,0)
    for n in ns do
      for m in ns do
        let t := iterate d m
        let target := add n t
        let v := h.getD target (0,0)
        if v != (0,0) then
          let ar := -(d:Int)*(8*n.1*m.1-4*n.2*m.2)
          let br := 6*n.1*m.1+3*n.2*m.2-4*(n.1*m.2+n.2*m.1)
                       -4*(d:Int)*(n.2*m.1-n.1*m.2)
          let q := qmul (ar,br) (pell d)
          let g := cmul (coeff n) (coeff m)
          let weight := (if d==0 then 1 else 2) * dot g v
          res := add res (scale weight q)
    out := out.push res
  return out.toList

def expected : List Pair :=
  [(0,-359309920),(-344156160,143631680),(-11941632000,8439512000),(0,0),(0,0)]

set_option maxHeartbeats 100000000
set_option maxRecDepth 1000000

theorem finite_native_sum : sums = expected := by native_decide

theorem final_integer_sign :
    (expected.foldl add (0,0)) = (-12285788160,8223833760)
    ∧ (2:Nat)*51398961^2 < (512*149973)^2 := by decide

#print axioms finite_native_sum
#print axioms final_integer_sign
end Bgs.EdgeMixedVariance
