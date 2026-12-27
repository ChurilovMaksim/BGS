import Std.Tactic

/-! Exact finite summation-by-parts kernel and alias/tail arithmetic for
the weighted scalar parity criterion. The continuous Fourier and logdet
phase identities are mathematical arguments, not claimed formalized. -/
namespace Bgs.WeightedScalarParityFinite

def sumTo (f : Nat → Int) : Nat → Int
 | 0 => 0
 | n+1 => sumTo f n + f n

theorem finiteStieltjes (C F : Nat → Int) (n : Nat) :
    sumTo (fun i => (C (i+1)-C i)*F i) n =
      C n*F n-C 0*F 0 -
        sumTo (fun i => C (i+1)*(F (i+1)-F i)) n := by
   induction n with
   | zero => simp [sumTo]
   | succ n ih =>
     simp only [sumTo]
     rw [ih]
     grind

/-- An alias beyond the centered Nyquist cell has doubled absolute
representative separation at least (2k-1)N for k≥1. -/
theorem aliasDistance (N k x : Int) (_hk: 1≤k) (_hN: 0≤N)
   (hx: -N≤2*x) (hx':2*x≤N) :
   (2*k-1)*N≤2*(x+k*N) ∧ (2*k-1)*N≤2*(k*N-x) := by
  constructor
  · have e : 2*(x+k*N)=(2*k-1)*N+(2*x+N) := by grind
    omega
  · have e : 2*(k*N-x)=(2*k-1)*N+(N-2*x) := by grind
    omega

/-- Clearing denominators of the crude far-gap tail: R²≫N is enough,
without a positive microscopic counting bound. -/
theorem farTailScale (N R A : Nat) (h : A*N≤R^2) :
    2*A*N≤2*R^2 := by
  simpa only [Nat.mul_assoc] using (Nat.mul_le_mul_left 2 h)

#print axioms finiteStieltjes
#print axioms aliasDistance
#print axioms farTailScale
end Bgs.WeightedScalarParityFinite
