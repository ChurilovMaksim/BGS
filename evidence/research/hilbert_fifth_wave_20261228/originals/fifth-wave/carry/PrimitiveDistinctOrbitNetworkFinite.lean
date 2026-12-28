import Std

/-! Finite algebraic kernels for the raw primitive distinct-orbit deletion.
The analytic W6 Fourier/pressure bounds, toral kernel size, finite-character
orthogonality, partition-lattice inversion, and clock asymptotic are supplied
by the accompanying mathematical proof, not asserted as Lean theorems here. -/
namespace Bgs.PrimitiveDistinctOrbitNetworkFinite

/-- Actual 2x2 determinant of a scalar plus a determinant-one map. -/
theorem pair_det_identity (a b p q r s : Int) (h : p*s-q*r=1) :
    (a+b*p)*(a+b*s)-(b*q)*(b*r)=a*a+b*b+a*b*(p+s) := by
  grind

/-- Choosing t or t−m controls the doubled absolute lag without rounding. -/
theorem shortest_lag (m t : Int) (ht : 0≤t ∧ t<m) :
    let d := if 2*t≤m then t else t-m;
    -m≤2*d ∧ 2*d≤m ∧ (d=0 ↔ t=0) := by
  dsimp
  split <;> omega

/-- Positive exponential margin after the shortest-lag determinant loss;
this is the doubled integer shadow of H/2−κ>0. -/
theorem exponent_margin (H kappa : Int) (h : 2*kappa<H) :
    0 < H-2*kappa := by omega

/-- Unique bounded rerooting from the action law, invertibility and genuine
least-period condition. Distinct representatives cannot count twice. -/
theorem primitive_shift_unique {α : Type} (F : Nat → α → α) (x : α)
    (m t u : Nat) (ht : t<m) (hu : u<m)
    (hadd : ∀ a b y, F (a+b) y=F a (F b y))
    (hinj : ∀ a, Function.Injective (F a))
    (hmin : ∀ d, 0<d → d<m → F d x≠x)
    (he : F t x=F u x) : t=u := by
  by_cases hn : t=u
  · exact hn
  exfalso
  rcases Nat.lt_or_gt_of_ne hn with htu|hut
  · have hpos : 0<u-t := by omega
    have hl : u-t<m := by omega
    have hh : u=t+(u-t) := by omega
    have eq1 : F t x=F t (F (u-t) x) := by
      calc
        F t x=F u x := he
        _=F t (F (u-t) x) := by rw [← hadd, ← hh]
    exact hmin (u-t) hpos hl ((hinj t eq1).symm)
  · have hpos : 0<t-u := by omega
    have hl : t-u<m := by omega
    have hh : t=u+(t-u) := by omega
    have eq1 : F u x=F u (F (t-u) x) := by
      calc
        F u x=F t x := he.symm
        _=F u (F (t-u) x) := by rw [← hadd, ← hh]
    exact hmin (t-u) hpos hl ((hinj u eq1).symm)

/-- Integer squared energy of the components in a single finite fibre. -/
def sumSq : List Int → Int
  | [] => 0
  | a::xs => a*a+sumSq xs

def relativeSq (a : Int) : List Int → Int
  | [] => 0
  | b::xs => (a-b)*(a-b)+relativeSq a xs

def pairSq : List Int → Int
  | [] => 0
  | a::xs => relativeSq a xs+pairSq xs

theorem relative_sq_expansion (a : Int) (xs : List Int) :
    relativeSq a xs = (xs.length:Int)*a*a-2*a*xs.sum+sumSq xs := by
  induction xs with
  | nil => simp [relativeSq,sumSq]
  | cons b tail ih =>
    simp only [relativeSq,sumSq,List.length_cons,Int.natCast_succ,List.sum_cons]
    rw [ih]
    grind

theorem pair_sq_identity (xs : List Int) :
    pairSq xs=(xs.length:Int)*sumSq xs-xs.sum*xs.sum := by
  induction xs with
  | nil => simp [pairSq,sumSq]
  | cons a tail ih =>
    simp only [pairSq,sumSq,List.length_cons,Int.natCast_succ,List.sum_cons]
    rw [relative_sq_expansion, ih]
    grind

theorem relative_sq_nonneg (a : Int) (xs : List Int) : 0≤relativeSq a xs := by
  induction xs with
  | nil => simp [relativeSq]
  | cons b tail ih =>
    simp only [relativeSq]
    have hb : 0≤(a-b)*(a-b) := by
      by_cases h : 0≤a-b
      · exact Int.mul_nonneg h h
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    omega

theorem pair_sq_nonneg (xs : List Int) : 0≤pairSq xs := by
  induction xs with
  | nil => simp [pairSq]
  | cons a tail ih =>
    simp only [pairSq]
    have ha := relative_sq_nonneg a tail
    omega

/-- Exact single-fibre Cauchy bound for a component of a Gaussian integer
amplitude. Apply to both real and imaginary component lists. -/
theorem fibre_cauchy (xs : List Int) : xs.sum*xs.sum≤(xs.length:Int)*sumSq xs := by
  have h := pair_sq_nonneg xs
  rw [pair_sq_identity] at h
  omega

/-- Complex two-component version, without division or floating arithmetic. -/
theorem complex_fibre_cauchy (xs ys : List Int) (h : xs.length=ys.length) :
    xs.sum*xs.sum+ys.sum*ys.sum≤(xs.length:Int)*(sumSq xs+sumSq ys) := by
  have hx := fibre_cauchy xs
  have hy := fibre_cauchy ys
  rw [← h] at hy
  grind

/-- Retaining g partial original basis slots maintains the original raw
normalization exponent. Signed integers avoid truncation of negative powers. -/
theorem partial_basis_power (r u p g s : Int)
    (hs : s=u+2*p) (hg : 2*r-2*p≤g) :
    u/2-p-g ≤ s/2-2*r := by omega

/-- An empty exact collapsed pair supplies no lag choice: all nonzero shifts
have been removed. Arithmetic shadow of the clock-identification gain. -/
theorem collapsed_pair_clock_power (u p g : Int) :
    (p+u/2)+(u-g)-(2*p+u)=u/2-p-g := by omega

end Bgs.PrimitiveDistinctOrbitNetworkFinite

#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.pair_det_identity
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.shortest_lag
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.exponent_margin
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.primitive_shift_unique
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.relative_sq_expansion
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.pair_sq_identity
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.fibre_cauchy
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.complex_fibre_cauchy
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.partial_basis_power
#print axioms Bgs.PrimitiveDistinctOrbitNetworkFinite.collapsed_pair_clock_power
