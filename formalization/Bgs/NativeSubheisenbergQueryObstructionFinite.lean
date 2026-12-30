import Lean

/-! Finite algebraic kernels for the barycentric clustering obstruction.
The contraction map, quantum trace-norm hybrid and microscopic limit are
analytic arguments in the accompanying proof, not formalized here. -/
namespace Bgs.NativeSubheisenbergQueryObstructionFinite

/-- Replacing a pair by symmetric offsets keeps its barycentre. -/
theorem pairBarycentre (a b d : Rat) :
    ((a+b)/2-d)+((a+b)/2+d)=a+b := by grind

/-- Uniform displacement bound times a group span controls square cost. -/
theorem spanSquare (g h : Rat) (hg : 0≤g) (hh : g≤h) :
    g*g≤h*g := Rat.mul_le_mul_of_nonneg_right hh hg

/-- Each bad interval consumes more than the chosen threshold. -/
theorem badGroupBound (cnt K n : Rat) (h0 : 0≤n) (h : cnt*K≤n) :
    cnt*K*n≤n*n := Rat.mul_le_mul_of_nonneg_right h h0

/-- Cumulative-count errors at two endpoints add. -/
theorem countDifference (a b c d k : Int)
    (h1 : a-c≤k) (h2 : c-a≤k) (h3 : b-d≤k) (h4 : d-b≤k) :
    b-a-(d-c)≤2*k ∧ d-c-(b-a)≤2*k := by omega

/-- Integer count divisibility is unaffected by removing whole groups. -/
theorem groupDivisibility (k a b : Nat) : k ∣ k*a+k*b := by
  refine ⟨a+b, ?_⟩
  exact (Nat.mul_add k a b).symm

/-- Elementary scalar quadratic upper bound for cost comparison. -/
theorem twiceSquare (a b : Rat) : (a+b)^2≤2*a^2+2*b^2 := by
  have h : 0≤(a-b)*(a-b) := by
    by_cases hab : 0≤a-b
    · exact Rat.mul_nonneg hab hab
    · have hba : 0≤b-a := by grind
      have hbb := Rat.mul_nonneg hba hba
      grind
  grind

/-- Hybrid distinction error adds linearly over calls. -/
theorem hybridStep (l : Nat) (eps acc delta : Rat)
    (h1 : acc≤(l:Rat)*eps) (h2 : delta≤eps) :
    acc+delta≤((l+1:Nat):Rat)*eps := by
  have hcast : ((l+1:Nat):Rat)=(l:Rat)+1 := by norm_cast
  grind

/-- Scaling the final angle witness returns the unfolded displacement cap. -/
theorem horizonWitness (M d eps : Rat) (h : 4*(M*d)≤eps) :
    M*d≤eps/4 := by grind

#print axioms pairBarycentre
#print axioms spanSquare
#print axioms badGroupBound
#print axioms countDifference
#print axioms groupDivisibility
#print axioms twiceSquare
#print axioms hybridStep
#print axioms horizonWitness
end Bgs.NativeSubheisenbergQueryObstructionFinite
