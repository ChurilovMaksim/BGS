import Std
/-! Lane counting and block determinant arithmetic for the general Jacobi companion.
The universal two-fibre and small-block Cartan kernels are in the TRACE-2037
module; the arithmetic-time and compact-group statements are not formalized. -/
namespace Bgs.ResonantJacobiGeneralFinite

theorem twoLanes (a b c : Bool) (ab : a=true ∨ b=true)
    (ac : a=true ∨ c=true) (bc : b=true ∨ c=true) :
    (a=true ∧ b=true) ∨ (a=true ∧ c=true) ∨ (b=true ∧ c=true) := by
  cases a <;> cases b <;> cases c <;> simp_all

theorem laneDifference (u v : Int)
    (hu : u=(-1) ∨ u=0 ∨ u=1) (hv : v=(-1) ∨ v=0 ∨ v=1) (h : u<v) :
    v-u=1 ∨ v-u=2 := by omega

theorem generalSlope (B C h j : Int) :
    (C+(j+B)*h^2)-(C+j*h^2)=B*h^2 := by grind

theorem twoCutWidths (h L k : Int) (hh : h*k≠4) (hL : L≠0) :
    L*h*k≠4*L := by
  intro e
  have hn : L*(h*k-4)=0 := by grind
  have hz:=Int.mul_eq_zero.mp hn
  rcases hz with h₀ | h₁
  · exact hL h₀
  · apply hh; omega
end Bgs.ResonantJacobiGeneralFinite
#print axioms Bgs.ResonantJacobiGeneralFinite.twoLanes
#print axioms Bgs.ResonantJacobiGeneralFinite.generalSlope
