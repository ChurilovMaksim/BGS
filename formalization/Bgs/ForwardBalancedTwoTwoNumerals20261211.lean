import Std

/-! Literal integer guards for the signed two-step position return. The finite
Fourier enumeration below is executable Lean, not a formalization of WKB or
of convergence of the unnormalized physical traces. -/
namespace Bgs.ForwardBalancedTwoTwoNumerals20261211

abbrev Z2 := Int × Int
def add (a b : Z2) : Z2 := (a.1+b.1, a.2+b.2)
def sub (a b : Z2) : Z2 := (a.1-b.1, a.2-b.2)
def mul (a b : Z2) : Z2 := (a.1*b.1-a.2*b.2, a.1*b.2+a.2*b.1)
def times (t : Int) (a : Z2) : Z2 := (t*a.1,t*a.2)
def det (a b : Z2) : Int := a.1*b.2-a.2*b.1
def r (k : Int) : Int :=
  if k.natAbs == 0 then 4 else if k.natAbs == 1 then 2 else
  if k.natAbs == 7 then -2 else if k.natAbs == 6 || k.natAbs == 8 then -1 else 0
def native (v : Z2) : Z2 := Id.run do
  let (k,l) := v
  if l == 0 then
    let x := (if k.natAbs == 7 then 2000 else 0) + 100*r k -
             (if k == 0 then 400 else 0)
    return (x,-5*(r (k-1)-r (k+1)))
  else if l.natAbs == 1 then
    return times (1-2*((k*l)%2)) (-3*r k,-4*l*r k)
  else return (0,0)
def freq (b : Bool) (v : Z2) : Z2 :=
  if b then (3*v.1+2*v.2,4*v.1+3*v.2) else v
def coefficient (b : Bool) (v : Z2) : Z2 :=
  if b then native (3*v.1-2*v.2,-4*v.1+3*v.2) else native v
def labels : List Z2 := (List.range 19).flatMap fun i =>
  ([-1,0,1] : List Int).filterMap fun j =>
    let v := (Int.ofNat i-9,j)
    if native v != (0,0) then some v else none

def walk (u amplitude target : Z2) : List Bool → Z2
  | [] => if u == target then amplitude else (0,0)
  | b::bs => Id.run do
    if bs.isEmpty then
      let v := sub target u
      return times (det u v) (mul amplitude (coefficient b v))
    let mut total : Z2 := (0,0)
    for k in labels do
      let v := freq b k
      let a := times (det u v) (mul amplitude (native k))
      if a != (0,0) then total := add total (walk (add u v) a target bs)
    return total

def value (n : Int) (m j : Nat) : Z2 :=
  walk (n,0) (1,0) (17*n,24*n) (List.replicate j false ++ List.replicate (m-j) true)
def expected (n : Int) (m j : Nat) : Z2 :=
  if n == 1 && m == 3 && j == 1 then (-342160,-26880)
  else if n == 1 && m == 3 && j == 2 then (749760,63320) else (0,0)
def exhaustive : Bool := [1,2,3].all fun m =>
  (List.range (m+1)).all fun j =>
  ([1,2,3,4] : List Int).all fun n => value n m j == expected n m j

-- #guard evaluates the whole sequence of degree-at-most-three row sums.
#guard exhaustive
theorem sum_real :
  2 * (749760 - 342160 : Int) * 160000000 =
      1019 * (2 * 4000^3) := by decide
theorem sum_imag :
  (63320 - 26880 : Int) * 3200000000 = 911 * (2 * 4000^3) := by decide
theorem lower_guard :
  (3:Nat) * 160000000 * 5^3 * 10^80 + 1200000000000000000000000000000000 *
    160000000 * 5^3 * 2000 <
  1019 * 31^3 * 2000 * 10^80 := by decide
theorem upper_guard :
  (1019:Nat) * 44^3 * 10000 * 10^80 + 1200000000000000000000000000000000 *
    160000000 * 7^3 * 10000 <
  17 * 160000000 * 7^3 * 10^80 := by decide
#print axioms sum_real
#print axioms sum_imag
#print axioms lower_guard
#print axioms upper_guard
end Bgs.ForwardBalancedTwoTwoNumerals20261211
