import Std
/-! Finite algebraic gates for 9544b71c. -/
namespace HierarchicalGibbsFinite
theorem structuralEqualityAfterTilt (baseU baseV tiltU tiltV : Int)
 (hb : baseU=baseV) (ht : tiltU=tiltV) : baseU+tiltU=baseV+tiltV := by omega

theorem finiteStrictOrderMargin (a b da db margin : Int)
 (hg : 2*margin+1≤b-a) (hu : da≤margin) (hv : -margin≤db) :
 a+da<b+db := by omega

theorem oppositeTiltEveryBlock (q f h : Int) :
 q*(f+h)+q*(f-h)=2*q*f := by grind

theorem equalCountsOnBipartiteTier (q a b f : Int) :
 q*(f+a)+q*(f+b)=2*q*f+q*(a+b) := by grind

theorem freeTierKeepsBoth (u v eu ev : Int) :
 (u+eu)+(v+ev)-(u+v)=eu+ev := by omega

theorem twoShorePrefixIntegerCalibration (N f src ref d : Int) :
 (N*f-src-ref)+src+(ref-d)+d=N*f := by omega

theorem sumOfTierBounds (n : List Int) (h : ∀ a ∈ n, 0≤a) : 0≤n.sum := by
 induction n with
 | nil => simp
 | cons a t ih =>
   have ha := h a (by simp)
   have ht := ih (fun n hn => h n (by simp [hn]))
   simp only [List.sum_cons]; omega

theorem weightedEmpiricalTier (rho n k w : Int) :
 rho*n-rho*k+k*w=rho*n+k*(w-rho) := by grind

#print axioms structuralEqualityAfterTilt
#print axioms finiteStrictOrderMargin
#print axioms oppositeTiltEveryBlock
#print axioms equalCountsOnBipartiteTier
#print axioms freeTierKeepsBoth
#print axioms twoShorePrefixIntegerCalibration
#print axioms sumOfTierBounds
#print axioms weightedEmpiricalTier
end HierarchicalGibbsFinite
