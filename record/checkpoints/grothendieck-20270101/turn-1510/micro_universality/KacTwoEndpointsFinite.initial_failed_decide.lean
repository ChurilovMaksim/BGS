import Lean

/- Bounded exact rational checks only. The stationary/probabilistic and
   analytic proofs of the Kac endpoints are outside this finite kernel. -/

theorem kac_finite_min_tail :
  ((1 : Rat) + 3/4 + 1/2) = 1*(1/4) + 2*(1/4) + 3*(1/2) := by decide

theorem kac_finite_normalized_HS_survival :
  (1 : Rat) - ((1/4)*1 + (1/4)*2 + (1/2)*2)/5 = 1 - (1+3/4)/5 := by decide

theorem kac_zero_atom_unit :
  (((1 : Rat)-1)^2+0^2)/(((1 : Rat)+1)^2+0^2) = 0 := by decide

theorem kac_zero_atom_vacuum_escaped_gauge :
  (((0 : Rat)-1)^2+(7/3)^2)/(((0 : Rat)+1)^2+(7/3)^2) = 1 := by decide

theorem kac_zero_atom_nonunit :
  (((1/2 : Rat)-1)^2+(2/3)^2)/(((1/2 : Rat)+1)^2+(2/3)^2) >
  (((1/2 : Rat)-1)^2)/(((1/2 : Rat)+1)^2) := by decide

#print axioms kac_finite_min_tail
#print axioms kac_finite_normalized_HS_survival
#print axioms kac_zero_atom_unit
#print axioms kac_zero_atom_vacuum_escaped_gauge
#print axioms kac_zero_atom_nonunit
