import Std
-- Cumulative integer delays give exactly zero total Fourier mode on a 3-cycle.
theorem cyclicDelaySum (t1 t2 t3 : Int) : (t2-t1)+(t3-t2)+(t1-t3)=0 := by grind
-- Inverse construction for prescribed zero-sum 3-cycle modes.
theorem cumulativeDelayInverse (k1 k2 k3 : Int) (h : k1+k2+k3=0) :
  k1-0=k1 ∧ (k1+k2)-k1=k2 ∧ 0-(k1+k2)=k3 := by omega
#print axioms cyclicDelaySum
#print axioms cumulativeDelayInverse
