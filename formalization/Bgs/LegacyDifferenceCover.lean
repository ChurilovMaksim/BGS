import Mathlib.Tactic

/-! The finite additive-menu injection behind the conditional TRACE639
    argument. This is a general cardinal inequality, not a formalization
    of the unavailable physical phase module or the relay construction. -/
namespace Bgs.LegacyDifferenceCover

theorem square_card_bound
    {G C D : Type*} [AddCommGroup G] [Fintype G] [Fintype C] [Fintype D]
    (u v : G → G) (c : C → G) (val : D → G)
    (hc : Function.Injective c)
    (f g : G × C → D)
    (hcover : ∀ d, u d - v d = d)
    (hu : ∀ x, val (f x) = u x.1 + c x.2)
    (hv : ∀ x, val (g x) = v x.1 + c x.2) :
    Fintype.card G * Fintype.card C ≤ Fintype.card D * Fintype.card D := by
  have hi : Function.Injective (fun x : G × C => (f x, g x)) := by
    intro a b h
    have hf : f a = f b := congrArg Prod.fst h
    have hg : g a = g b := congrArg Prod.snd h
    have huu : u a.1 + c a.2 = u b.1 + c b.2 :=
      (hu a).symm.trans ((congrArg val hf).trans (hu b))
    have hvv : v a.1 + c a.2 = v b.1 + c b.2 :=
      (hv a).symm.trans ((congrArg val hg).trans (hv b))
    have hd : a.1 = b.1 := calc
      a.1 = u a.1 - v a.1 := (hcover a.1).symm
      _ = (u a.1 + c a.2) - (v a.1 + c a.2) := by abel
      _ = (u b.1 + c b.2) - (v b.1 + c b.2) := by rw [huu, hvv]
      _ = u b.1 - v b.1 := by abel
      _ = b.1 := hcover b.1
    have hc' : c a.2 = c b.2 := by
      have he : u b.1 + c a.2 = u b.1 + c b.2 := by
        simpa only [hd] using huu
      exact add_left_cancel he
    exact Prod.ext hd (hc hc')
  simpa only [Fintype.card_prod] using
    Fintype.card_le_of_injective (fun x : G × C => (f x, g x)) hi

end Bgs.LegacyDifferenceCover

#print axioms Bgs.LegacyDifferenceCover.square_card_bound
