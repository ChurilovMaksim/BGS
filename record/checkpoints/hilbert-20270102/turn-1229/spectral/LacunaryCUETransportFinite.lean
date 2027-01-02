import Std
/-! Mathematical core of the output-sensitive collision charge and matching
lower examples in the lacunary, sparse-clock and CUE transport theorems. -/
namespace BGS.LacunaryCUETransport

/-- If at least one quarter of a bin is supplied by one old site, then its
square is charged to that site's multiplicity times its delivered labels. -/
theorem oneDeepSite (k m sent : Nat) (hs : k≤4*sent) (hm : sent≤m) :
 k*k≤16*m*sent := by
 have h1 := Nat.mul_le_mul_right k hs
 have h2 := Nat.mul_le_mul_left (4*sent) hs
 have h3 := Nat.mul_le_mul_right (16*sent) hm
 grind

/-- Separate counting of another expensive bin cannot charge an old label
twice when summing the deeply supplied sites. -/
theorem transportCapacity (m : Nat) (x : List Nat) (h : x.sum≤m) :
 (x.map (fun k => m*k)).sum≤m*m := by
 suffices e : (x.map (fun k => m*k)).sum=m*x.sum by
  rw [e]; exact Nat.mul_le_mul_left m h
 induction x with
 | nil => simp
 | cons z zs ih =>
   have hh : z+zs.sum≤m := by simpa [List.sum_cons] using h
   have h' : zs.sum≤m := by omega
   have e := ih h'
   simp [List.sum_cons,e,Nat.mul_add]

/-- Every k≤K endpoint bin costs K times the moved count. -/
theorem smallDestinations (k K : Nat) (h : k≤K) :
 k*k≤K*k := Nat.mul_le_mul_right k h

/-- The large-bin outside-label alternative supplies the true quadratic cost. -/
theorem longMovesPay (k n a cost : Rat) (ha : 0≤a) (hk : 0≤k)
 (ho : k≤2*n) (hc : a*k*n≤cost) :
 a*k*k ≤ 2*cost := by
 have pp : (a*k)*(2*n-k)≥0 := Rat.mul_nonneg (Rat.mul_nonneg ha hk) (by grind)
 grind

/-- Removing the fine levels leaves at least one quarter of k labels from a
single coarse tooth whenever at least half started nearby. -/
theorem coarseAlternative (k localCount fine coarse : Nat)
 (h : k≤2*localCount) (hf : 4*fine≤k) (hs : localCount≤fine+coarse) :
 k≤4*coarse := by omega

/-- Dyadic target penalty, now at the CUE crowding scale K. -/
theorem scaledCharge (k M cost : Rat) (h : k*k≤32*M*cost) :
 k^2≤32*(M*cost) := by grind

/-- Mean displacement may be small when collapsing sqrt N nearby seed labels. -/
theorem cloudBudget (M density len : Rat) (h : density*len=M) :
 density*(M*len)=M^2 := by grind

/-- Fair selectors add a nonnegative variance term; no deterministic
off-diagonal cancellation is assumed for the Fourier lower witness. -/
theorem oneFairSelector (a v : Rat) :
 (a^2+(a+v)^2)/2=(a+v/2)^2+v^2/4 := by grind

/-- A nonzero probability of each of the two opposite window crossings is
precisely squared count times seen probability, not variance of iid labels. -/
theorem hardWindowCost (p m : Rat) : p*m^2+p*(-m)^2=2*p*m^2 := by grind

/-- A true r-port correction cancels the r original complete fundamental tracks. -/
theorem torusCorrection (x old new untouched : Rat) :
 (x+new+untouched)-(x+old+untouched)=new-old := by grind

end BGS.LacunaryCUETransport
