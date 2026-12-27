import Mathlib
namespace Bgs.ActivationLawGuard

def weights (p : Rat) : Nat → List Rat
  | 0 => [1]
  | h+1 => ((weights p h).map (fun x => p*x))
        ++ ((weights p h).map (fun x => (1-p)*x))

theorem sum_scale (p : Rat) (l : List Rat) :
    (l.map (fun x => p*x)).sum = p*l.sum := by
  induction l with
  | nil => simp
  | cons a t ih => simp [ih, Rat.mul_add]

theorem normalized (p : Rat) (h : Nat) : (weights p h).sum = 1 := by
  induction h with
  | zero => simp [weights]; grind
  | succ h ih =>
      rw [weights, List.sum_append, sum_scale, sum_scale, ih]
      grind

theorem literal_harmonic_margins :
    (42:Rat)/10 - ((4:Rat)/10*8 + (4:Rat)/100*9 + (4:Rat)/100*8) = (32:Rat)/100 ∧
    (392:Rat)/10 - ((4:Rat)/10*8^2 + (4:Rat)/100*9^2 + (4:Rat)/100*8^2) = (78:Rat)/10 := by
  constructor <;> norm_num

end Bgs.ActivationLawGuard

#print axioms Bgs.ActivationLawGuard.literal_harmonic_margins
