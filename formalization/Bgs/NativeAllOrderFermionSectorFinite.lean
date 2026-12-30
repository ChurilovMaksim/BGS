import Lean

/-! Finite constituent arithmetic of the all-order excitation-depth bound.
Not Haar representation theory, relaxation integration, or native stationarity. -/
namespace Bgs.NativeAllOrderFermionSectorFinite

/-- A single hole-exterior replacement cannot be a balanced nontrivial state. -/
theorem oneHoleImpossible (s a u : Int) (h : s-a+u=s) : a=u := by omega

/-- Total momentum determines a remaining signed coordinate uniquely. -/
theorem finalCoordinate (a b total other : Int)
    (ha : other+a=total) (hb : other+b=total) : a=b := by omega

/-- Outer depths count toward the lower depth budget. -/
theorem depthLower (holes outers l : Nat) (h : l≤outers) : l≤holes+outers := by omega

/-- Exact normalization of at most k-l additional free sea rows. -/
theorem countNormalization (N k l : Nat) (h : l≤k) :
    N^(k-l)*N^l=N^k := by
  rw [← Nat.pow_add]
  congr 1
  omega

/-- The extra exponential depth in the long-time regime splits between
the fixed minimal depth and a time-independent summable budget. -/
theorem depthSplit (t N d l : Rat) (hN : 0≤N)
    (hTN : N≤t) (hdl : l≤d) (hl : 0≤l) : N*d+t*l≤2*t*d := by
  have hd : 0≤d := Rat.le_trans hl hdl
  have ht : 0≤t := Rat.le_trans hN hTN
  have h1 := Rat.mul_le_mul_of_nonneg_right hTN hd
  have h2 := Rat.mul_le_mul_of_nonneg_left hdl ht
  grind

/-- Minimum two holes gives at least cubic counting exponent. -/
theorem cubicDepth (l : Nat) (hl : 2≤l) : 3≤2*l-1 := by omega

#print axioms oneHoleImpossible
#print axioms finalCoordinate
#print axioms depthLower
#print axioms countNormalization
#print axioms depthSplit
#print axioms cubicDepth
end Bgs.NativeAllOrderFermionSectorFinite
