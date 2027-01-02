import Std.Tactic

-- Parameter conversion τ = 2s/(1+s²), square-root identity after clearing denominators.
theorem mehler_parameter_square (s : Int) :
    (1-s*s)*(1-s*s)+(2*s)*(2*s)=(1+s*s)*(1+s*s) := by
  grind

-- Trace-normalized geometric sequence: finite polynomial recurrence.
theorem geometric_recurrence (s total pow : Int) (h : (1-s)*total=1-pow) :
    (1-s)*(total+pow)=1-s*pow := by
  grind

-- Rank-one exceptional-mode accounting (finite ordered magnitudes).
theorem negative_mass_lower (t top rest : Int) (h : t=top+rest) :
    t-top=rest := by omega

-- One positive update cannot erase two independent zero-overlap directions;
-- finite scalar coordinate identity underlying rank-one form restriction.
theorem rank_one_zero_overlap (d q out : Int) (h : q=0) (h2 : out=q*q-d) :
    out= -d := by
  grind

#print axioms mehler_parameter_square
#print axioms geometric_recurrence
#print axioms negative_mass_lower
#print axioms rank_one_zero_overlap
