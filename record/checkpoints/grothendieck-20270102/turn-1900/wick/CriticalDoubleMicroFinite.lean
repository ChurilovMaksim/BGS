import Std
/-! Exact clock and scalar error identities, not formalization of native dynamical estimates. -/
theorem four_net (q d j e : Int) (h : q+d+j+e=0) :
    q= -(d+j+e) := by omega
theorem four_cluster_dates (d j e : Int) :
    (e+j+d)-(e+j)=d ∧ (e+j)-e=j := by omega
theorem negative_middle_gap (d j e D L : Int) (hd : -D≤d) (hd' : d≤D)
    (_he : -D≤e) (he' : e≤D) (hj : j< -(2*D+L)) :
    e+j < -L ∧ e+j+d < -L := by omega
theorem positive_middle_gap (d j e D L : Int) (hd : -D≤d) (hd' : d≤D)
    (he : -D≤e) (_he' : e≤D) (hj : j>2*D+L) :
    e+j>L ∧ e+j+d>L := by omega
theorem scalar_centered_pair (b a c : Rat) : b*c-b*a*a=b*(c-a*a) := by grind
theorem merged_conditional_scale (a n c : Rat) (ha:a≠0) (hn:n≠0) (hc:c≠0) :
    n*(a*a*c)/(n*a*a*c)=1 := by grind
#print axioms four_net
#print axioms four_cluster_dates
#print axioms negative_middle_gap
#print axioms positive_middle_gap
#print axioms scalar_centered_pair
#print axioms merged_conditional_scale
