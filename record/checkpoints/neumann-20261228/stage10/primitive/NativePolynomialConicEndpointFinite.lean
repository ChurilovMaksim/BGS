/- Finite arithmetic used by the physical polynomial conic Hilbert-space proof.
These lemmas do not claim a formalization of semiclassical high-mode statements. -/
import Std
namespace Bgs.PolynomialConeEndpoint

theorem blockSchurPrice : 180*3^24*100 < (19:Nat)*4^24 := by decide
theorem twoWayShellSpan : 660*10^50 < (7:Nat)*11^50 := by decide
theorem geometricBadTail : (10^8*40^24)*(10^20+1) < (10:Nat)^80 := by decide
theorem doubleAmplificationPrice :
    (100+235)*(10+93)<(40:Nat)*100*10 := by decide

/-- Stable outgoing size is controlled by |s'|, an incoming unstable size by |u|.
Units are hundredths; these two inequalities follow by λ>5.82 and 1/λ<.18. -/
theorem unstableToStable (a d l : Nat) (h : 1164*a ≤ 9*a+2700*l)
    (hd : 100*d ≤ 9*a+900*l) : 100*a≤235*l ∧ 10*d≤93*l := by omega

theorem badRadiusPair (a d l : Nat) (ha : a≤90*l) (hd : d≤6*a+9*l) :
    d≤550*l := by omega

/-- Top and tail fourth-mass arithmetic for integer-scaled nonnegative arrays. -/
def sqSum : List Nat → Nat
 | [] => 0
 | x::xs => x*x+sqSum xs

theorem boundedSqSum (xs : List Nat) (bound : Nat) (h : ∀x∈xs,x≤bound) :
    sqSum xs ≤ bound*xs.sum := by
  induction xs with
  | nil => simp [sqSum]
  | cons x xs ih =>
    have hx := h x (List.mem_cons_self ..)
    have hxs := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    simpa [sqSum,Nat.mul_add] using Nat.add_le_add (Nat.mul_le_mul_right x hx) hxs

theorem topTail (xs ys : List Nat) (topBound tailBound : Nat)
    (hx : ∀x∈xs,x≤topBound) (hy : ∀y∈ys,y≤tailBound) :
    sqSum xs+sqSum ys ≤ topBound*xs.sum+tailBound*ys.sum :=
  Nat.add_le_add (boundedSqSum xs topBound hx) (boundedSqSum ys tailBound hy)

end Bgs.PolynomialConeEndpoint
