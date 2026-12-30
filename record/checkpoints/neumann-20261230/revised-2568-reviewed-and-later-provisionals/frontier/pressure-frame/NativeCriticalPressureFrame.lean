import Lean

/-! Exact finite algebraic constituent lemmas for the global sampling inverse and the
    rounding-window exclusion. Not a mechanization of Paley-Wiener or the native trace formula. -/
namespace Bgs.NativeCriticalPressureFrame

/-- Two atoms of an isometric sampling measure have this two-column Gram defect. -/
theorem atom_gram_determinant (m n g : Rat) :
   (1-m)*(1-n)-m*n*g^2 = 1-m-n+m*n*(1-g^2) := by grind

/-- A saturated atom is incompatible with a second positive atom off a cardinal zero. -/
theorem saturated_atom_off_zero (n g : Rat) (hn : 0<n)
    (h : 0 ≤ (1-(1:Rat))*(1-n)-1*n*g^2) : g=0 := by
  apply Classical.byContradiction
  intro ng
  have sq : 0 < g^2 := by
    have sn : 0 ≤ g^2 := Lean.Grind.OrderedRing.sq_nonneg
    have nz : g*g≠0 := by
      intro hh
      rcases Rat.mul_eq_zero.mp hh with nz | nz <;> exact ng nz
    grind
  have pos := Rat.mul_pos hn sq
  grind

/-- Pythagoras for a normalized cardinal family after dividing by its anchor. -/
theorem cardinal_ratio (a b c u v t : Rat) (h1 : a^2+b^2+c^2=1)
    (h2 : b=a*u) (h3 : c=a*v) (h4 : t=1+u^2+v^2) : a^2*t=1 := by grind

/-- The diagonal gain at the next degree produces an actual positive cluster deficit. -/
theorem adding_next_degree (e r load d c : Rat) (hd : 0<d)
    (he : 1-load≤e) (h1 : (1+d)*load≤1+c*r)
    (hn : 1/2≤load) : d/2 ≤ e+c*r := by
  have gg := Rat.mul_nonneg (show 0≤d by grind) (show 0≤load-1/2 by grind)
  grind

/-- The two-sided spectral corner costs one block norm (quadratic real slice). -/
theorem offdiagonal_block_floor (a b s : Rat) (hs : 0≤s) :
    -s*(a^2+b^2) ≤ 2*s*a*b := by
  have sq : 0≤(a+b)^2 := Lean.Grind.OrderedRing.sq_nonneg
  have h := Rat.mul_nonneg hs sq
  grind

/-- A single defect e concentrated in total frame mass q controls unweighted off-grid mass. -/
theorem total_mass_normalization (off load q w e : Rat) (hq : 0<q)
    (h : load=q*off) (hbound : w^2*load≤q^2*e) : w^2*off≤q*e := by
  apply Classical.byContradiction
  intro hn
  have d : 0< w^2*off-q*e := by grind
  have p := Rat.mul_pos hq d
  have hw : q*(w^2*off-q*e)=w^2*load-q^2*e := by rw [h]; grind
  rw [hw] at p
  grind

/-- Exact cutoff constants for the elementary five-level spacing argument; the shortest
    arc containing three points from 0,δ,2δ,3δ,4δ exceeds one quarter turn. -/
theorem three_of_five (d : Rat) (lo : 213/1000≤d) (hi : d≤220/1000) :
    1/4<2*d ∧ 1/4<1-3*d := by grind

/-- After rescaling, choosing w^3=q e balances union length and off-grid cost exactly. -/
theorem microscopic_balance (w q e p a : Rat) (hw : w^3=q*e)
    (hm : p*w^2≤a*(w^3+q*e)) : p*w^2≤2*a*w^3 := by grind

/-- The area Jacobian at the physically enlarged cutoff cannot be inverted. -/
theorem expanded_atom_cap (a g : Rat) (h : g*a≤1) (hg : 1<g) : a<1 := by
  apply Classical.byContradiction
  intro hn
  have ha : 1≤a := by grind
  have pos := Rat.mul_nonneg (show 0≤g by grind) (show 0≤a-1 by grind)
  grind

/-- Near-identity physical Grams convert a finite strongly larger band into a strict
    deficit at the nominal band, including a nonzero radial tolerance. -/
theorem extended_load (x y g r c : Rat) (hg : g*x≤y) (hy : y≤1+c*r) :
    g*(1-x)≥g-1-c*r := by grind

/-- Unit-normalized atoms under rescaling: product identity for two distinct sites. -/
theorem scaled_two_atom (m n g s : Rat) :
    (1-g*m)*(1-g*n)-g^2*m*n*s^2 = 1-g*(m+n)+g^2*m*n*(1-s^2) := by grind

end Bgs.NativeCriticalPressureFrame
