import Lean

/-! Finite algebra of the prescribed-macro/point/field construction. Poletsky,
ergodic facts, analytic/vague convergence and the native conjecture are not
formalized in this file. -/
namespace Bgs.CompleteMacroJoint

theorem carrier_protects_low_modes (n K m B j : Int) (hn : 1 ≤ n) (hK : 0 ≤ K)
  (hj : j+B<K) (hm : -B≤m) : j<n*K+m := by
  have t := Int.mul_nonneg (a := n-1) (b := K) (by omega) hK
  grind

theorem negative_conjugate_protected (n K m B j : Int) (hn : 1 ≤ n) (hK : 0≤K)
  (hj : j+B<K) (hm : -B≤m) : -(n*K+m) < -j := by
  have := carrier_protects_low_modes n K m B j hn hK hj hm
  omega

theorem explicit_bad_carrier (K : Int) : 1*K + (-(K+1)) = -1 := by omega

def tot : List Rat → Rat
 | [] => 0
 | a::xs => a+tot xs

def scaled : Rat → List Rat → List Rat
 | _, [] => []
 | c, x::xs => (c*x)::scaled c xs

theorem weighted_total (b : Rat) (ws : List Rat) : tot (scaled b ws) = b*tot ws := by
 induction ws with
 | nil => simp [tot,scaled]
 | cons x xs h => simp [tot,scaled,h,Rat.mul_add]

theorem convex_center (b g : Rat) : b*g+(1-b)*g=g := by grind

theorem genuine_positive_blend (p x y : Rat) (hp : 0≤p) (hq : p≤1)
 (hx : 0<x) (hy : 0<y) : 0<p*x+(1-p)*y := by
  by_cases hz : p=0
  · subst p
    have he : (0:Rat)*x+(1-0)*y=y := by
     calc (0:Rat)*x+(1-0)*y = 0*y+(1-0)*y := by rw [Rat.zero_mul,Rat.zero_mul]
          _ = y := convex_center 0 y
    rw [he]; exact hy
  · have h1 : 0<p*x := Rat.mul_pos (by grind) hx
    have h2 : 0≤(1-p)*y := Rat.mul_nonneg (by grind) (by grind)
    grind

theorem frozen_disintegration (b : Rat) (m₁ m₂ x₁ x₂ : Rat) :
  b*(m₁*x₁+m₂*x₂)=m₁*(b*x₁)+m₂*(b*x₂) := by grind

theorem kernel_dependence_visible (p : Rat) (hp : 0<p) (hq : p<1) :
  (2*p-1)*(2*p-1)<1 := by
  have h := Rat.mul_pos hp (show 0<1-p by grind)
  grind

theorem finite_count_rigidity (n : Nat) (h : n<1) : n=0 := by omega

theorem unfolded_root_gap (t e w : Int) (ht : e≤t) (hw : 2*w≤e) :
  e ≤ 2*(t-w) := by omega

theorem affine_field_identified (a b x y : Rat) (hx : a*x+b=0) (hy : a*y+b=0)
 (hn : x≠y) : a=0 ∧ b=0 := by
  have h : a*(x-y)=0 := by grind
  have h' := Rat.mul_eq_zero.mp h
  grind

theorem singular_boundary_cannot_hide_positive_mass (u v : Nat) (h : u+v=0) :
 u=0 ∧ v=0 := by omega
end Bgs.CompleteMacroJoint
#print axioms Bgs.CompleteMacroJoint.carrier_protects_low_modes
#print axioms Bgs.CompleteMacroJoint.negative_conjugate_protected
#print axioms Bgs.CompleteMacroJoint.explicit_bad_carrier
#print axioms Bgs.CompleteMacroJoint.weighted_total
#print axioms Bgs.CompleteMacroJoint.convex_center
#print axioms Bgs.CompleteMacroJoint.genuine_positive_blend
#print axioms Bgs.CompleteMacroJoint.frozen_disintegration
#print axioms Bgs.CompleteMacroJoint.kernel_dependence_visible
#print axioms Bgs.CompleteMacroJoint.finite_count_rigidity
#print axioms Bgs.CompleteMacroJoint.unfolded_root_gap
#print axioms Bgs.CompleteMacroJoint.affine_field_identified
#print axioms Bgs.CompleteMacroJoint.singular_boundary_cannot_hide_positive_mass
