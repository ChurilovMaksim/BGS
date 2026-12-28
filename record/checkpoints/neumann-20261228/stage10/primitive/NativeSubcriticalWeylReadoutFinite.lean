/- Kernel-only integer mechanisms supporting the random complete Weyl readout:
nonidentity fourth-mass step; actual growing-cutoff and conic bad-coefficient
tariffs; an explicit false common-clock variance assertion. No ergodicity or
asymptotic mixing theorem is assumed formalized by these controls. -/
import Std
namespace Bgs.SubcriticalWeylReadout

def squares : List Nat → Nat
  | [] => 0
  | a::r => a*a+squares r

/-- Apply to scaled nonnegative masses a_s=|u_s|² after excluding identity. -/
theorem fourthMass (a : List Nat) (B : Nat) (h : ∀ x∈a, x≤B) : squares a ≤ B*a.sum := by
  induction a with
  | nil => simp [squares]
  | cons x r ih =>
    have hx := h x (List.mem_cons_self ..)
    have hr := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    simpa [squares,Nat.mul_add] using Nat.add_le_add (Nat.mul_le_mul_right x hx) hr

/-- Variance is additive only when the two tag draws are independent. This
is the exact centered numerator on integer observations. -/
def sumProduct (x y : List Int) : Int := (x.map (fun v => (y.map (fun w => v*w)).sum)).sum

theorem scaleSum (x : Int) (y : List Int) : (y.map (fun w => x*w)).sum = x*y.sum := by
  induction y with
  | nil => simp
  | cons b y ih => simp [Int.mul_add,ih]

theorem independentCross (x y : List Int) : sumProduct x y = x.sum*y.sum := by
  induction x with
  | nil => simp [sumProduct]
  | cons b x ih =>
    simp only [sumProduct,List.map_cons,List.sum_cons] at *
    rw [scaleSum,ih,Int.add_mul]

theorem centeredIndependentCross (x y : List Int) (h : x.sum=0) : sumProduct x y=0 := by
  rw [independentCross,h,Int.zero_mul]

theorem commonTagIsDifferent : ((1:Int)*1+(-1)*(-1)) ≠ sumProduct [1,-1] [1,-1] := by decide

/-- Exact ordinary-centering outward cost if M(Ta)≤6B and each insertion
costs ≤9: a jump past 8B cannot use ≤2B/9 insertions. -/
theorem nestedEscapePrice (M B l : Nat) (h : M≤6*B+9*l) (hx : 8*B<M) : 2*B<9*l := by omega

end Bgs.SubcriticalWeylReadout
