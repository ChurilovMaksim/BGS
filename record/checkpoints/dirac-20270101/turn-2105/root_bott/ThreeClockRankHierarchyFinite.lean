import Std
namespace Bgs.ThreeClockRankHierarchyFinite

-- Elementary occupation coefficient kernels. Independence of actual
-- frequencies and exact triangle asymmetry are the written proof.
theorem triple_repeat_forces_diagonal (a x : Int) (ha : a ≠ 0)
    (h : 3*a*a*x=0) : x=0 := by
  have h3 : 3*(a*a) ≠ 0 := Int.mul_ne_zero (by decide) (Int.mul_ne_zero ha ha)
  have hp : (3*(a*a))*x = 0 := by simpa [Int.mul_assoc] using h
  exact (Int.mul_eq_zero.mp hp).resolve_left h3

theorem repeated_pair_forces_skew (a b c x y : Int)
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (h : (3*a*b*c)*(x+y)=0) : x = -y := by
  have hn : (3*a*b*c)≠0 := Int.mul_ne_zero (Int.mul_ne_zero (Int.mul_ne_zero (by decide) ha) hb) hc
  have hxy := (Int.mul_eq_zero.mp h).resolve_left hn
  omega

theorem triple_asymmetry_forces_curl (a b x y z : Int) (hab : a ≠ b)
    (h : 3*(a-b)*(x+y+z)=0) : x+y+z=0 := by
  have hn : 3*(a-b)≠0 := Int.mul_ne_zero (by decide) (by omega)
  exact (Int.mul_eq_zero.mp h).resolve_left hn

theorem edge_potential {α : Type} (t : α → α → Int) (o : α)
    (skew : ∀ i j, t i j = -t j i) (curl : ∀ i j k, t i j+t j k+t k i=0)
    (i j : α) : t i j = t i o-t j o := by
  have h1 := skew o i
  have h2 := curl i j o
  omega

theorem rank_three_formula (n : Int) : n*n-(n-1)=n*n-n+1 := by omega

end Bgs.ThreeClockRankHierarchyFinite
