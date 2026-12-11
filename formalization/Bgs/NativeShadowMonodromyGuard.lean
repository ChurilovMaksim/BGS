import Lean

namespace Bgs.NativeShadowMonodromy

/-- Iterate the finite deck lift, before taking its integer modulus. -/
def flow (d : Int) : List Int → Int → Int
 | [], z => z
 | w::ws, z => flow d ws (d*z-w)

theorem flow_difference (d : Int) (ws : List Int) (a b : Int) :
    flow d ws a-flow d ws b = d^ws.length*(a-b) := by
  induction ws generalizing a b with
  | nil => simp [flow]
  | cons w tail ih =>
    simp only [flow, List.length_cons]
    rw [ih]
    simp [Int.pow_succ]
    grind

theorem flow_affine (d : Int) (ws : List Int) (z : Int) :
    flow d ws z = d^ws.length*z+flow d ws 0 := by
  have v := flow_difference d ws z 0
  simp at v
  omega

/-- The two incident raw frequencies annihilate a deck character. -/
theorem source_generator (b d k l v u h : Int) (hb : h ∣ b)
    (hu : h ∣ d*u-v) : h ∣ u*(b*k+d*l)-v*l := by
  rcases hb with ⟨B,hB⟩
  rcases hu with ⟨T,hT⟩
  exact ⟨u*(B*k)+T*l, by grind⟩

/-- Exact, deliberately conservative two-speed tilt and orbit-count margins. -/
theorem alias_exp_majorant : (68 : Nat)^173 < 2*10^75*25^173 := by decide
theorem alias_rate_margin : (416 : Nat) < (240-239)*1000 := by decide
theorem initial_plateau_margin : (177 : Nat)*27<239*20 := by decide

end Bgs.NativeShadowMonodromy

#print axioms Bgs.NativeShadowMonodromy.flow_difference
#print axioms Bgs.NativeShadowMonodromy.flow_affine
#print axioms Bgs.NativeShadowMonodromy.source_generator
#print axioms Bgs.NativeShadowMonodromy.alias_exp_majorant
#print axioms Bgs.NativeShadowMonodromy.alias_rate_margin
#print axioms Bgs.NativeShadowMonodromy.initial_plateau_margin
