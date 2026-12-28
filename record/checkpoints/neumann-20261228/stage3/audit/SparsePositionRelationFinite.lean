import Lean

/-! Finite kernels for the position-relation signed deletion: maximum-word
  zero force, no wrap, deck period modulo divisors of four, additive mask bound
  and contraction of good edges. Operator semiclassics, CI and BGS not proved. -/
namespace Bgs.SparsePositionRelationFinite

theorem noWrap (x y z b : Int) (hx1 : -b≤x) (hx2 : x≤b)
    (hy1 : -b≤y) (hy2 : y≤b) (hz1 : -b≤z) (hz2 : z≤b) :
  -(8*b)≤6*x-y-z ∧ 6*x-y-z≤8*b := by omega

theorem zeroForceMax (h : Nat) (he : 6*h≤2*h) : h=0 := by omega

/-- Three is self-inverse modulo both possible deck moduli 2 and 4. -/
theorem deckMul (z : Int) : (3*(3*z)-z)%4=0 := by omega

/-- Basic max-row-sum contraction for the two block-norm majorant. -/
theorem twoBlock (a b u v x : Nat) (hh : u≤x) (hk : v≤x) :
 a*u+b*v≤(a+b)*x := by
 have h1:= Nat.mul_le_mul_left a hh
 have h2:= Nat.mul_le_mul_left b hk
 rw [Nat.add_mul]
 omega

/-- Counting good edges multiplies their norm factor; arbitrary other edges
    have bound one. This exact finite algebra applies to rational costs. -/
def productGood (rho : Rat) : List Bool → Rat
 | [] => 1
 | c::cs => (if c then rho else 1)*productGood rho cs

def countGood : List Bool → Nat
 | [] => 0
 | c::cs => if c then countGood cs + 1 else countGood cs

theorem goodProduct (rho : Rat) : (cs : List Bool) → productGood rho cs=rho^countGood cs
 | [] => by simp [productGood,countGood]
 | false::cs => by simp [productGood,countGood,goodProduct rho cs]
 | true::cs => by simp [productGood,countGood,goodProduct rho cs,Rat.pow_succ];grind
end Bgs.SparsePositionRelationFinite
