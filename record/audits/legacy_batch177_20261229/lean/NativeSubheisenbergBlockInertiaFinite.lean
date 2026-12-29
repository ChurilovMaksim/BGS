import Lean

/-! Exact finite pieces of signed-filter block inertia recovery.
No unitary-design estimate, min--max theorem, probability, or BGS
asymptotic is formalized by this file. -/
namespace Bgs.NativeSubheisenbergBlockInertiaFinite

/-- Scalar Rayleigh margin on a right-inverse interior subspace.
u and v are squared norms; v ≤ 2u is the projection-frame bound. -/
theorem rayleigh_survives (u v margin tail noise cut q : Rat)
    (hv : 0 < v) (hUV : v ≤ 2*u) (hm : 0 ≤ margin)
    (hgap : 2*(tail+noise+cut) < margin)
    (hq : margin*u - (tail+noise)*v ≤ q) :
    cut*v < q := by
  have hn := Rat.mul_nonneg hm (show 0 ≤ 2*u-v by grind)
  have hp := Rat.mul_pos (show 0 < margin-2*(tail+noise+cut) by grind) hv
  grind

/-- An empty exact positive subspace cannot give a false positive
when the operator-noise bound is below a strictly positive cut. -/
theorem no_spurious_direction (v noise cut q : Rat)
    (hv : 0 < v) (hnoise : noise < cut) (hq : q ≤ noise*v) :
    q < cut*v := by
  have hp := Rat.mul_pos (show 0 < cut-noise by grind) hv
  grind

/-- Sum of uncollected products in a Laurent convolution.
Collecting coefficients by equal degrees preserves this total. -/
theorem map_mul_sum (x : Rat) (b : List Rat) :
    (b.map (fun y => x*y)).sum = x*b.sum := by
  induction b with
  | nil => simp
  | cons y ys ih => simp only [List.map_cons,List.sum_cons,ih]; grind

theorem conv_mass (a b : List Rat) :
    (a.flatMap (fun x => b.map (fun y => x*y))).sum = a.sum*b.sum := by
  induction a with
  | nil => simp
  | cons x xs ih =>
    simp only [List.flatMap_cons, List.sum_append, map_mul_sum, ih, List.sum_cons]
    grind

/-- Degree budget of s Fejer factors and a single signed cosine;
the excess modulo s accounts for floor((M-1)/s). -/
theorem filter_support (s l remainder : Nat) :
    s*l+1 ≤ s*l+remainder+1 := by omega

/-- At every nonzero clock shorter than L in either direction a cyclic
block initialized in its first slot has disjoint return support. -/
theorem two_sided_no_return (L m : Nat) (hm : 0 < m) (hL : m < L) :
    m%L ≠ 0 ∧ (L-m)%L ≠ 0 := by
  rw [Nat.mod_eq_of_lt hL, Nat.mod_eq_of_lt (show L-m<L by omega)]
  omega

/-- Exact gain in the exponent rt²/Q after the sphere-net bound. -/
theorem net_slack (alpha beta delta : Rat)
    (h : 8*delta = alpha+beta-1) (hd : 0 < delta) :
    alpha-2*delta-(1-beta+2*delta) = 4*delta ∧
    0 < alpha-2*delta-(1-beta+2*delta) := by grind

/-- Only one inter-cell gap in the folded block array contributes a unit
void. Its doubled excess is exactly r−1, not r. -/
theorem double_gap_excess (r d : Rat) (hd : 2*d = r+1) :
    2*(d-1)=r-1 := by grind

end Bgs.NativeSubheisenbergBlockInertiaFinite

#print axioms Bgs.NativeSubheisenbergBlockInertiaFinite.rayleigh_survives
#print axioms Bgs.NativeSubheisenbergBlockInertiaFinite.no_spurious_direction
#print axioms Bgs.NativeSubheisenbergBlockInertiaFinite.conv_mass
#print axioms Bgs.NativeSubheisenbergBlockInertiaFinite.filter_support
#print axioms Bgs.NativeSubheisenbergBlockInertiaFinite.two_sided_no_return
#print axioms Bgs.NativeSubheisenbergBlockInertiaFinite.net_slack
#print axioms Bgs.NativeSubheisenbergBlockInertiaFinite.double_gap_excess
