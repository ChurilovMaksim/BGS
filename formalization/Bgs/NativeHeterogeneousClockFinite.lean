import Std
/-! Finite bounds underlying heterogeneous small-window and distinct Gaussian-atom splitting. -/
namespace Bgs.NativeHeterogeneousClock

def sumPower (k : Nat) (xs : List Nat) : Nat := (xs.map (fun x => x^k)).sum

theorem cubeTail (xs : List Nat) (m : Nat) (h : ∀ x∈xs,x≤m) :
    sumPower 3 xs ≤ m*sumPower 2 xs := by
  induction xs with
  | nil => simp [sumPower]
  | cons a xs ih =>
    have ha:=h a (by simp); have ht:=ih (fun u hu => h u (by simp [hu]))
    have h1:=Nat.mul_le_mul_right (a^2) ha
    have h2 : a^3≤m*a^2 := by simpa [Nat.pow_succ,Nat.mul_comm] using h1
    simpa [sumPower,Nat.mul_add] using Nat.add_le_add h2 ht

theorem stableMassSplit (v w x y : Nat) (h : v=w+x+y) :
    v-w=x+y := by omega

theorem macroVarianceGap (n q : Nat) (positive : 0<q) (less : q<n) :
    n-q<n := by omega

theorem zeroSquareSum (xs : List Nat) (h : sumPower 2 xs=0) :
    ∀ x∈xs,x=0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have h0 : a^2+sumPower 2 xs=0 := h
    have ha : a^2=0 := by omega
    have haz : a=0 := by
      have hh : a*a=0 := by simpa [Nat.pow_succ] using ha
      rcases Nat.mul_eq_zero.mp hh with t|t <;> exact t
    have ht:=ih (by omega)
    intro x hx
    rcases List.mem_cons.mp hx with hx | hx
    · exact hx.trans haz
    · exact ht x hx
end Bgs.NativeHeterogeneousClock
#print axioms Bgs.NativeHeterogeneousClock.cubeTail
#print axioms Bgs.NativeHeterogeneousClock.stableMassSplit
#print axioms Bgs.NativeHeterogeneousClock.macroVarianceGap
#print axioms Bgs.NativeHeterogeneousClock.zeroSquareSum
