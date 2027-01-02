import Std
/-! An actual strict, computable finite witness. This file checks the divisor sum
    and elementary signed-crowd obligations; it is not a Lean formalization
    of point-process convergence, the sine process, or the Fourier integral. -/
namespace Bgs.GenuinePowerSieve
set_option maxRecDepth 100000
set_option maxHeartbeats 1000000

def prepare (b : Nat) : Array Int × Array Int := Id.run do
  let mut m := Array.replicate (b+1) (0:Int)
  let mut a := Array.replicate (b+1) (0:Int)
  m := m.set! 1 1
  for d in [1:b+1] do
    a := a.set! d (a[d]! + (d*d : Nat))
    for j in [2:b/d+1] do
      let k := d*j
      m := m.set! k (m[k]! - m[d]!)
      a := a.set! k (a[k]! - a[d]!)
  return (m,a)

def witness (b : Nat) : Nat × Int × Int := Id.run do
  let (m,a) := prepare b
  let den : Nat := 10^18
  let mut lo : Int := 0
  let mut hi : Int := 0
  let mut sz := 0
  for g in [1:b+1] do
    sz := sz + (m[g]!).natAbs
    let mut x : Int := 0
    for v in [1:b/g+1] do
      let d := g*v
      x := x + m[d]! * (den/(d*d) : Nat)
    let err : Int := (b/g:Nat)
    let xl := max 0 ((x.natAbs: Int)-err)
    let xh := (x.natAbs:Int)+err
    lo := lo + a[g]!*xl*xl
    hi := hi + a[g]!*xh*xh
  return (sz,lo,hi)

theorem bounded_clamp_square (a b : Int) (h : 0 ≤ a) (hh : a ≤ b) :
    a*a≤b*b := by
  have t : 0 ≤ (b-a)*(b+a) := Int.mul_nonneg (by omega) (by omega)
  have e : (b-a)*(b+a) = b*b-a*a := by grind
  omega

theorem positive_R_lower_is_strict :
    ((60800792585:Rat)/10^11) < 60800792587/10^11 := by native_decide
theorem exact_R_upper_gives_negative :
    19*((60800792587:Rat)/10^11) - 1505498101301/130310230050 < -1033/10^6 := by native_decide
theorem exact_R_lower_gives_negative :
    (-1034:Rat)/10^6 < 19*(60800792585/10^11) -1505498101301/130310230050 := by native_decide
theorem arithmetic_margin : (-1:Rat)/1000+24/1000000 < -9/10000 := by native_decide
theorem cutoff_union (p a b k : Int) (h : a ≤ p*b) (g : p*b ≤k) : a ≤ k := by omega
theorem lcm_profiles_are_not_gcd_profiles : Nat.lcm 12 18=36 ∧ Nat.gcd 12 18=6 := by native_decide
theorem maximum_power : 4096*4096=16777216 := by native_decide
theorem clipping_transfer (x m : Nat) (h : x≤m) : min m x=x := by omega
theorem subset_sum_cost (a b c d : Int) (h : a ≤ b+c) (j : b ≤ d) : a ≤ d+c := by omega
theorem half_margin (q v e : Int) (h : 2*v ≤ q) (g : q ≤ v+e) : q≤2*e := by omega
def boundedInterval : Bool := Id.run do
  let (n,lo,hi) := witness 4096
  return (n == 2491) && (60800792585*10^36 < lo*10^11) && (hi*10^11 < 60800792587*10^36)

theorem full_sieve_interval : boundedInterval = true := by native_decide
#check full_sieve_interval
#check exact_R_upper_gives_negative
#check arithmetic_margin
#check half_margin
end Bgs.GenuinePowerSieve
