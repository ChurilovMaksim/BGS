import Std
/- Finite algebraic and counting kernels. Analytic entropy, Schatten, and torus asymptotics are in the manuscript. -/
namespace BGS.NativeGeometricEndpointKyFanFinite
theorem softHeadNumerator (s t l : Int) :
   s^2*(t+l)-t^2*(s+l)=(s-t)*(s*t+l*(s+t)) := by grind
theorem resolventSlack (s t l : Nat) :
   (s+l)*(t+l)=s*t+l*(s+t)+l*l := by grind
theorem bufferMeanBound (x : List Nat) (k : Nat) (h : ∀ z ∈ x, k≤z) :
   x.length*k ≤ x.sum := by
   induction x with
   | nil => simp
   | cons a xs ih =>
     have ha : k≤a := h a (by simp)
     have hh : ∀ z ∈ xs, k ≤ z := by intro z hz; apply h z; simp [hz]
     have hs:=ih hh
     simp [Nat.add_mul]
     omega
theorem minimumBuffer (x : List Nat) (k : Nat) (h : x.sum < x.length*k) :
   ∃ z ∈ x, z<k := by
   apply Classical.byContradiction
   intro ht
   have hp : ∀ z ∈ x, k ≤ z := by
     intro z hz
     by_cases hneg : z < k
     · exact False.elim (ht ⟨z,hz,hneg⟩)
     · omega
   have hh := bufferMeanBound x k hp
   omega
theorem largeHeadAfterDrop (p small big : Nat) (h:p≤small+big) (g:4*small≤p) :
    3*p≤4*big := by omega
theorem normalizedSoftTolerance (e p t : Nat) (h:4*e≤p*t) :
    2*e≤p*t := by omega
theorem exteriorCrossBudget (z x err : Nat) (h:8*err≤z) (g:z≤x+2*err) :
    3*z≤4*x := by omega
theorem sumOfDateBlocks (l k r : Nat) : k*l+(l+r)=(k+1)*l+r := by grind
theorem lastDateBlock (l r : Nat) (h:r≤l) : l≤l+r ∧ l+r≤2*l := by omega
theorem nonzeroRankExample : (21:Nat)+79=100 ∧ 4*21<100 := by decide
theorem entropyScaleFloor (p a b e : Nat) (h:p≤a+b+e) (g:a+b≤2*e) : p≤3*e := by omega
theorem starUnionCost (r d k : Nat) : (r*d)*k=r*(d*k) := Nat.mul_assoc .. 
end BGS.NativeGeometricEndpointKyFanFinite
