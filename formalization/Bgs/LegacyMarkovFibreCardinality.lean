import Mathlib.Tactic

/-! Finite cardinality constituent of the Markov-generator no-diamond
argument used in TRACE-406. Expansivity and the no-diamond property
are not formalized by this lemma. -/
namespace Bgs.LegacyMarkovFibreCardinality

theorem endpoint_cardinality {ι α : Type*} [Fintype ι] [Fintype α]
    (ends : ι → α × α) (h : Function.Injective ends) :
    Fintype.card ι ≤ (Fintype.card α)^2 := by
  have hh := Fintype.card_le_of_injective ends h
  simpa [Fintype.card_prod, pow_two] using hh

end Bgs.LegacyMarkovFibreCardinality

#print axioms Bgs.LegacyMarkovFibreCardinality.endpoint_cardinality
