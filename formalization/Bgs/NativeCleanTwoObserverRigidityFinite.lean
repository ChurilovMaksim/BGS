import Lean

/-! Exact lattice and variance kernels of the continuous two-observer rigidity
and isolated clean quantum probe; no asymptotic or microlocal theorem is
claimed to be machine-formalized in this file. -/
namespace Bgs.CleanTwoObserver

/-- Two consecutive nearly-integral slopes force the vertical displacement
to lie near the corresponding integer, with no division by the grid modulus. -/
theorem consecutiveChord (x y k a b m w : Int)
    (h₁ : -w ≤ x+k*y-a*m ∧ x+k*y-a*m ≤ w)
    (h₂ : -w ≤ x+(k+1)*y-b*m ∧ x+(k+1)*y-b*m ≤ w) :
    -(2*w) ≤ y-(b-a)*m ∧ y-(b-a)*m ≤ 2*w := by
  have he : y-(b-a)*m=(x+(k+1)*y-b*m)-(x+k*y-a*m) := by grind
  omega

/-- Character covectors (1,k) and (1,l) give distinct shear directions. -/
theorem shearDet (k l : Int) (h : k≠l) : (-k)*1-(1*(-l))≠0 := by omega

/-- The naive three-shear list fails at the half-half chord: only k=0 survives. -/
theorem shortListCounter : (1+1*1 : Int)%2=0 ∧ (1+(-1)*1 : Int)%2=0 ∧ (1+0*1 : Int)%2≠0 := by decide

/-- The Weyl product half-shift contributes no fast scalar carrier, for either sign. -/
theorem symplecticOrthogonal (a b t : Int) : a*(-t*b)+b*(t*a)=0 := by grind

/-- The two generators occur with zero net exponent before tensorization. -/
theorem cleanCommutatorLedger (m : Int) :
    (-1: Int)+1=0 ∧ m+(-m)=0 := by omega

/-- Sum of integer class charges squared vanishes only when every class balances. -/
theorem zeroClassVariances (xs : List Int) :
    0 ≤ (xs.map (fun x => x*x)).sum ∧
    ((xs.map (fun x => x*x)).sum=0 → ∀ x ∈ xs, x=0) := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have sa : 0 ≤ a*a := by
      by_cases hp : 0 ≤ a
      · exact Int.mul_nonneg hp hp
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    simp only [List.map_cons,List.sum_cons,List.mem_cons] at *
    constructor
    · omega
    · intro h x hmem
      have ha : a*a=0 := by omega
      have hz : a=0 := (Int.mul_eq_zero.mp ha).elim id id
      have ht : (xs.map (fun x => x*x)).sum=0 := by omega
      rcases hmem with he | hm
      · omega
      · exact ih.2 ht x hm

end Bgs.CleanTwoObserver
#print axioms Bgs.CleanTwoObserver.consecutiveChord
#print axioms Bgs.CleanTwoObserver.shearDet
#print axioms Bgs.CleanTwoObserver.shortListCounter
#print axioms Bgs.CleanTwoObserver.symplecticOrthogonal
#print axioms Bgs.CleanTwoObserver.cleanCommutatorLedger
#print axioms Bgs.CleanTwoObserver.zeroClassVariances
