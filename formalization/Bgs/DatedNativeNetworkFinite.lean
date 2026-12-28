import Std

/-! Narrow algebraic/combinatorial kernels of the dated native W6 network
and primitive orbit exclusion. These do not formalize the native W6
formula, pressure, analytic decay, toral determinants or Fourier estimates. -/
namespace Bgs.DatedNativeNetworkFinite

/-- A dated leaf coefficient with an inverse pins its variable uniquely.
One leaf can be eliminated in either direction without changing solutions. -/
theorem inverse_pivot {α β : Type} (f : α → β) (g : β → α)
    (hl : ∀ x, g (f x) = x) (hr : ∀ y, f (g y) = y)
    (x : α) (y : β) : f x = y ↔ x = g y := by
  constructor
  · intro h
    rw [← h, hl]
  · intro h
    rw [h, hr]

/-- Passing to a subset of a full coordinate bijection preserves
surjectivity of the projected coordinates. This is the set-level kernel
behind a partial basis or heterogeneous carrier restriction. -/
theorem project_surjective {α β γ : Type} (f : α → β) (p : β → γ)
    (hf : ∀ b, ∃ a, f a = b) (hp : ∀ c, ∃ b, p b = c) :
    ∀ c, ∃ a, p (f a) = c := by
  intro c
  obtain ⟨b,hb⟩ := hp c
  obtain ⟨a,ha⟩ := hf b
  exact ⟨a, by rw [ha,hb]⟩

/-- In a primitive orbit with injective finite list of root positions,
the reroot lag is uniquely identified. The dynamical primitivity
establishing this injectivity belongs to the mathematical proof. -/
theorem unique_primitive_lag {α : Type} {m : Nat} (orbit : Fin m → α)
    (h : ∀ i j, orbit i = orbit j → i = j)
    (i j : Fin m) (x : α) (hi : orbit i = x) (hj : orbit j = x) :
    i = j := by
  exact h i j (hi.trans hj.symm)

/-- In an unordered endpoint class, deleting an opposite pair preserves
the balance of positive and negative copies. -/
theorem opposite_pair_balance (p n q : Nat) (h : p=n) (hq : q≤p) :
    p-q=n-q ∧ (p-q)+(n-q)=p+n-2*q := by omega

/-- Once q doublets disappear, the surviving graph has e-q edges.
Deleting q edges raises the connected-component count by at most q.
Under these exact combinatorial hypotheses the residual power cannot
exceed the original sparse graph exponent. -/
theorem residual_exponent (e v c q : Int) (h : c-1≤q) :
    -q+(e-q)-2*(v-c) ≤ e-2*(v-1) := by omega

/-- A partial basis with at least 2r−2p surviving coordinates pays no
larger power than the original two-basis bound, after p clock identifications. -/
theorem partial_basis_exponent (s u p r g : Int) (h : s=u+2*p)
    (hg : 2*r-2*p≤g) :
    u/2-p-g ≤ s/2-2*r := by omega

/-- The nonzero doublet's exponential margin, cleared of halves:
its root L² gain is (H−κ)m/2, and the square root kernel penalty Hm/4. -/
theorem doublet_margin (H kappa m : Int) (h : 2*kappa<H)
    (hm : 0<m) :
    0 < (H-2*kappa)*m := by
  have hp : 0 < H-2*kappa := by omega
  exact Int.mul_pos hp hm

/-- The exact exponent after singleton period counting and p paired-clock
choices at total normalization N^(u+2p). -/
theorem normalized_power (u p g k : Int) :
    p+k+(u-g)-(u+2*p) = k-p-g := by omega

end Bgs.DatedNativeNetworkFinite
#print axioms Bgs.DatedNativeNetworkFinite.inverse_pivot
#print axioms Bgs.DatedNativeNetworkFinite.project_surjective
#print axioms Bgs.DatedNativeNetworkFinite.unique_primitive_lag
#print axioms Bgs.DatedNativeNetworkFinite.opposite_pair_balance
#print axioms Bgs.DatedNativeNetworkFinite.residual_exponent
#print axioms Bgs.DatedNativeNetworkFinite.partial_basis_exponent
#print axioms Bgs.DatedNativeNetworkFinite.doublet_margin
#print axioms Bgs.DatedNativeNetworkFinite.normalized_power
