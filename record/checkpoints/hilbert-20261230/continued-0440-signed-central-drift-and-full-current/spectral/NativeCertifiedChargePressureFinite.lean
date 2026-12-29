import Lean
/-! Exact finite carry lemmas plus an independent executable Nat/Int check of the
FULL 3025-state upper witness, from the two nineteen-coefficient real-symbol tables.
No floating point, finite-width matrices, analytic entropy oracle, or sorry. -/
namespace Bgs.NativeCertifiedChargePressure

def encode (a b : Int) : List Int → List Int
 | [] => []
 | z :: zs => (a-6*b+z) :: encode b z zs
def decode (a b : Int) : List Int → List Int
 | [] => []
 | k :: ks => (k-a+6*b) :: decode b (k-a+6*b) ks
theorem decode_encode (xs : List Int) (a b : Int) :
 decode a b (encode a b xs)=xs := by
 induction xs generalizing a b with
 | nil => rfl
 | cons z zs ih =>
   simp only [encode,decode]
   have h : a-6*b+z-a+6*b=z := by omega
   rw [h,ih]
theorem positive_largest_carry (u v z H : Int)
 (hu : u≤v) (hz : z≤v) (hk : -H≤u-6*v+z) : 4*v≤H := by omega
theorem negative_largest_carry (u v z H : Int)
 (hu : v≤u) (hz : v≤z) (hk : u-6*v+z≤H) : 4*(-v)≤H := by omega
theorem carry_zero_word (a b z : Int) (h : a-6*b+z=0) :
 z=6*b-a := by omega
theorem transfer_iteration (A : Nat → Nat) (r : Nat) (v : Nat → Nat)
 (update : ∀ i, A (v i)≤r*v (i+1)) (j : Nat) (h : v (j+1)≤v j) :
 A (v j)≤r*v j :=
 Nat.le_trans (update j) (Nat.mul_le_mul_left r h)
theorem capped_cost_dual (j k p q t g s : Rat)
 (h : t*p-j≤g) (a : -(t*q)-k≤s) : t*(p-q)-(g+s)≤j+k := by grind
theorem linear_lower_bracket (p b slope t c e : Rat)
 (base : p≥b-c*t-e) (tangent : b≥slope*t+e) :
 p≥(slope-c)*t := by grind
theorem canonical_margin (cost cap e : Rat) (h : cap+e<cost) :
 2*cap-2*cost < -(2*e) := by grind

abbrev GI := Int × Int
def plus (x y : GI) : GI := (x.1+y.1,x.2+y.2)
def times (x y : GI) : GI := (x.1*y.1-x.2*y.2,x.1*y.2+x.2*y.1)
def scaled (x : GI) (k : Int) : GI := (k*x.1,k*x.2)
def conv (x y : Array GI) : Array GI := Id.run do
 let mut a := Array.replicate (x.size+y.size-1) ((0,0):GI)
 for i in [0:x.size] do
  for j in [0:y.size] do
   a := a.set! (i+j) (plus a[i+j]! (times x[i]! y[j]!))
 return a
/-- Multiplying G_+ and -G_- in the manuscript by 800, Fourier k=-9,...,9. -/
def up : Array GI := #[(0,-1),(-22,-2),(364,0),(-22,2),(0,1),(0,0),(0,0),(0,2),(36,4),
 (8,0),(36,-4),(0,-2),(0,0),(0,0),(0,-1),(-22,-2),(364,0),(-22,2),(0,1)]
def down : Array GI := #[(0,1),(18,2),(-356,0),(18,-2),(0,-1),(0,0),(0,0),(0,-2),(-44,-4),
 (8,0),(-44,4),(0,2),(0,0),(0,0),(0,1),(18,2),(-356,0),(18,-2),(0,-1)]
def fac : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fac n
def denom : Nat := fac 13 * 6400^13
def weightVector (g : Array GI) : Array Nat := Id.run do
 let mut num := Array.replicate 217 ((0,0):GI)
 let mut pow : Array GI := #[(1,0)]
 for j in [0:13] do
  let c := denom / ((6400^j)*(fac j)) * 13^j
  for k in [0:pow.size] do
   let i:=108-9*j+k
   num := num.set! i (plus num[i]! (scaled pow[k]! (Int.ofNat c)))
  pow := conv pow g
 num := num.set! 108 (plus num[108]! (Int.ofNat (8*(80*143)^13),0))
 return num.map (fun x =>
  let z:=10^16*(x.1.natAbs^2+x.2.natAbs^2)
  let a:=Nat.sqrt (z/(denom^2))
  if (a*denom)^2==z then a else a+1)
def nextVec (w old : Array Nat) (d : Nat) : Array Nat := Id.run do
 let mut out := #[]
 for u in [0:55] do
  for v in [0:55] do
   let mut row := 0
   for z in [0:55] do
    let pos:=u+z+216
    if 6*v≤pos && pos-6*v≤216 then
     row := row+w[pos-6*v]!*old[55*v+z]!
   out := out.push (max 1 ((row+d-1)/d))
 return out
/-- Search for one strictly positive integer dual witness W v <= d v.
An upward rounded update which is componentwise <= old already certifies it. -/
def certificate (g : Array GI) (d : Nat) : Nat := Id.run do
 let w:=weightVector g
 let mut v:=Array.replicate 3025 (10^8)
 for step in [0:18] do
  let u:=nextVec w v d
  let mut ok:=true
  for i in [0:3025] do
   if u[i]!>v[i]! then ok:=false
  if ok then return step+1
  v:=u
 return 0
end Bgs.NativeCertifiedChargePressure
#print axioms Bgs.NativeCertifiedChargePressure.decode_encode
#print axioms Bgs.NativeCertifiedChargePressure.positive_largest_carry
#print axioms Bgs.NativeCertifiedChargePressure.negative_largest_carry
#print axioms Bgs.NativeCertifiedChargePressure.carry_zero_word
#print axioms Bgs.NativeCertifiedChargePressure.transfer_iteration
#print axioms Bgs.NativeCertifiedChargePressure.capped_cost_dual
#print axioms Bgs.NativeCertifiedChargePressure.linear_lower_bracket
#print axioms Bgs.NativeCertifiedChargePressure.canonical_margin
open Bgs.NativeCertifiedChargePressure in
#eval do
 let p:=certificate up 166100000
 let q:=certificate down 170800000
 unless p==11 && q==14 do
  throw (IO.userError s!"integer witnesses failed: {p}, {q}")
 IO.println s!"Exact positive-dual certificates from 3025-state arbitrary-precision arithmetic: {p}, {q}."
