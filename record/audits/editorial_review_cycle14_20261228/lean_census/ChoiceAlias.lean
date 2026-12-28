import Lean
open Classical
noncomputable def choiceNameFixture (h : Nonempty α) : α := choice h
#print axioms choiceNameFixture
set_option pp.fullNames true in
#print axioms choiceNameFixture
