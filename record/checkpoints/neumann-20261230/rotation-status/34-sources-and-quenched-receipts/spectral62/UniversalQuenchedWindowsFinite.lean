import Lean

/-! Finite off-diagonal gauge, block and averaging identities only. -/
namespace Bgs.UniversalQuenched

def sumZ : List Int → Int
  | [] => 0
  | a::r => a+sumZ r

inductive PointLe : List Int → List Int → Prop where
 | nil : PointLe [] []
 | cons {x y : Int} {r s : List Int} : x≤y → PointLe r s → PointLe (x::r) (y::s)

theorem sum_pointwise_le (xs ys : List Int) (h : PointLe xs ys) : sumZ xs≤sumZ ys := by
  induction h with
  | nil => simp [sumZ]
  | cons h ht ih => simp only [sumZ]; omega

theorem inverse_slope_increment (u v su sv : Int) (h : v-u≤2*(sv-su)) :
    2*(su-sv)≤u-v := by omega

theorem gauge_coboundary_telescopes (a b c d : Int) : (b-a)+(c-b)+(d-c)=d-a := by omega

theorem determinant_two_block_difference (a b c d : Int) : (a*d-b*c)-a*d = -(b*c) := by grind

theorem diagonal_gauge_cross_powers_cancel (x y : Int) : (x-y)+(y-x)=0 := by omega

theorem remove_vacuum_window (f g p : Nat) (h : f≤g+p) : f-g≤p := by omega

theorem same_realization_two_sample (p q ref sq err cross : Int)
    (h1 : sq=p-2*q+ref) (h2 : p-ref≤err) (h3 : ref-q≤cross) : sq≤err+2*cross := by omega

theorem remote_pole_union_cost (k near seam : Nat) (h : seam≤2*k) (g : near≤k) : seam+near≤3*k := by omega

theorem sharp_lower_divided (t : Int) : 2*t-t*t=t*(2-t) := by grind

#print axioms sum_pointwise_le
#print axioms inverse_slope_increment
#print axioms gauge_coboundary_telescopes
#print axioms determinant_two_block_difference
#print axioms diagonal_gauge_cross_powers_cancel
#print axioms remove_vacuum_window
#print axioms same_realization_two_sample
#print axioms remote_pole_union_cost
#print axioms sharp_lower_divided
end Bgs.UniversalQuenched
