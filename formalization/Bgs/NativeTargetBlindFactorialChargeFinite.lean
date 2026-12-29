import Lean

/-! Finite algebra of the charge/type permutation witness. This file includes
Cauchy--Schwarz for every real rational type-path list, not the native
asymptotic collision estimate or a construction of quantum testers. -/
namespace Bgs.NativeTargetBlindFactorialCharge

def count : List Rat → Rat
 | [] => 0
 | _ :: xs => 1+count xs

def mass : List Rat → Rat
 | [] => 0
 | x :: xs => x+mass xs

def energy : List Rat → Rat
 | [] => 0
 | x :: xs => x*x+energy xs

def dist (a : Rat) : List Rat → Rat
 | [] => 0
 | x :: xs => (a-x)*(a-x)+dist a xs

theorem sq_nonneg (x : Rat) : 0 ≤ x*x := by
 by_cases hx : 0 ≤ x
 · exact Rat.mul_nonneg hx hx
 · have hnx : 0 ≤ -x := by grind
   have h:=Rat.mul_nonneg hnx hnx
   grind

theorem energy_nonneg (xs : List Rat) : 0 ≤ energy xs := by
 induction xs with
 | nil => simp [energy]
 | cons x xs ih => have h:=sq_nonneg x; simp only [energy]; grind

theorem dist_nonneg (a : Rat) (xs : List Rat) : 0 ≤ dist a xs := by
 induction xs with
 | nil => simp [dist]
 | cons x xs ih => have h:=sq_nonneg (a-x); simp only [dist]; grind

theorem completed_type_square (a : Rat) (xs : List Rat) :
 dist a xs=count xs*a*a-2*a*mass xs+energy xs := by
 induction xs with
 | nil => simp [dist,count,mass,energy]; grind
 | cons x xs ih => simp only [dist,count,mass,energy,ih]; grind

theorem type_path_cauchy (xs : List Rat) : mass xs*mass xs ≤ count xs*energy xs := by
 induction xs with
 | nil => simp [mass,count,energy]
 | cons x xs ih =>
   have h:=dist_nonneg x xs
   rw [completed_type_square] at h
   simp only [mass,count,energy]
   grind

theorem larger_type_bound (xs : List Rat) (K : Rat) (hle : count xs ≤ K) :
 mass xs*mass xs ≤ K*energy xs := by
 have hc:=type_path_cauchy xs
 have he:=energy_nonneg xs
 have hd : 0 ≤ K-count xs := by grind
 have hp:=Rat.mul_nonneg hd he
 grind

-- A permutation preserving a word with all distinct labels fixes every slot.
theorem no_nonidentity_stabilizer {ι α : Type} (f : ι → α)
 (hf : ∀ i j, f i=f j → i=j) (p : ι → ι)
 (hp : ∀ i, f (p i)=f i) : p=id := by
 funext i; exact hf (p i) i (hp i)

-- Unknown phases depend only on how often each transition occurs.
theorem counts_add_commute (a b c d : Int) : (a+b)+(c+d)=(a+c)+(d+b) := by omega

theorem acceptance_factor (falseA trueA massA fac : Rat)
 (h0 : falseA*fac=massA) (h1 : trueA=massA) : trueA=falseA*fac := by grind

theorem acceptance_complement (rej falseA trueA : Rat)
 (h : rej+trueA=1) : rej+falseA=1-(trueA-falseA) := by grind
end Bgs.NativeTargetBlindFactorialCharge

#print axioms Bgs.NativeTargetBlindFactorialCharge.sq_nonneg
#print axioms Bgs.NativeTargetBlindFactorialCharge.energy_nonneg
#print axioms Bgs.NativeTargetBlindFactorialCharge.dist_nonneg
#print axioms Bgs.NativeTargetBlindFactorialCharge.completed_type_square
#print axioms Bgs.NativeTargetBlindFactorialCharge.type_path_cauchy
#print axioms Bgs.NativeTargetBlindFactorialCharge.larger_type_bound
#print axioms Bgs.NativeTargetBlindFactorialCharge.no_nonidentity_stabilizer
#print axioms Bgs.NativeTargetBlindFactorialCharge.counts_add_commute
#print axioms Bgs.NativeTargetBlindFactorialCharge.acceptance_factor
#print axioms Bgs.NativeTargetBlindFactorialCharge.acceptance_complement
