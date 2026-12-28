import Std

namespace Bgs.NativeAdjacentCoherentGuard

/-! Exact finite arithmetic checks for the bare-cat adjacent-clock obstruction.
    No quantum trace, Egorov, or asymptotic statement is formalized here. -/

structure Mat where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def ident : Mat := ⟨1, 0, 0, 1⟩
def cat : Mat := ⟨3, -4, -2, 3⟩

def mul (n : Int) (x y : Mat) : Mat :=
  ⟨(x.a*y.a+x.b*y.c)%n, (x.a*y.b+x.b*y.d)%n,
   (x.c*y.a+x.d*y.c)%n, (x.c*y.b+x.d*y.d)%n⟩

def powGo (n : Int) : Nat → Mat → Mat
  | 0, x => x
  | k+1, x => powGo n k (mul n x cat)

def powMat (n : Int) (k : Nat) : Mat := powGo n k ident

def subI (x : Mat) : Mat := ⟨x.a-1,x.b,x.c,x.d-1⟩
def det (x : Mat) : Int := x.a*x.d-x.b*x.c
def divMat (x : Mat) (v : Int) : Mat := ⟨x.a/v,x.b/v,x.c/v,x.d/v⟩
abbrev allDiv (x : Mat) (v : Int) : Prop :=
  x.a % v=0 ∧ x.b % v=0 ∧ x.c % v=0 ∧ x.d % v=0

theorem catOrderSeed :
    powMat 3 2 = ⟨2,0,0,2⟩ ∧ powMat 3 4 = ident ∧
    powMat 9 4 = ⟨1,3,6,1⟩ := by decide +kernel

theorem firstLinearPair :
    let n : Nat := 81
    let k : Nat := 121
    let l : Nat := 95
    let A := subI (powMat n (k-1))
    n < l ∧ l < k ∧ k < 2*n ∧
      det (subI (powMat 3 k)) % 3 ≠ 0 ∧
      det (subI (powMat 3 l)) % 3 ≠ 0 ∧
      det (subI (powMat 3 (l-1))) % 3 ≠ 0 ∧
      allDiv A 9 ∧ det (divMat A 9) % 3 ≠ 0 := by decide +kernel

theorem secondLinearPair :
    let n : Nat := 729
    let k : Nat := 1009
    let l : Nat := 935
    let A := subI (powMat n (k-1))
    n < l ∧ l < k ∧ k < 2*n ∧
      det (subI (powMat 3 k)) % 3 ≠ 0 ∧
      det (subI (powMat 3 l)) % 3 ≠ 0 ∧
      det (subI (powMat 3 (l-1))) % 3 ≠ 0 ∧
      allDiv A 27 ∧ det (divMat A 27) % 3 ≠ 0 := by decide +kernel

end Bgs.NativeAdjacentCoherentGuard

#print axioms Bgs.NativeAdjacentCoherentGuard.catOrderSeed
#print axioms Bgs.NativeAdjacentCoherentGuard.firstLinearPair
#print axioms Bgs.NativeAdjacentCoherentGuard.secondLinearPair
