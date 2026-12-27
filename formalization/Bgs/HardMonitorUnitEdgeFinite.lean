import Std

/-! Exact finite defect and mixed-boundary identities.  The trig asymptotic,
native centered packet estimates and singular min--max are in the manuscript. -/
namespace HardMonitorUnitEdgeFinite

def isum (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => isum f n + f n

theorem observationEnergy (e : Nat → Int) (n : Nat) :
    isum (fun j => e j-e (j+1)) n = e 0-e n := by
  induction n with
  | zero => simp [isum]
  | succ n ih => simp only [isum, ih]; omega

/-- Summation by parts with BOTH endpoints present. -/
theorem sumByParts (a b : Nat → Int) (n : Nat) :
    isum (fun j => (b (j+1)-b j)*a j) n =
    isum (fun j => b (j+1)*(a j-a (j+1))) n + b n*a n-b 0*a 0 := by
  induction n with
  | zero => simp [isum]
  | succ n ih =>
    simp only [isum]
    rw [ih]
    simp only [Int.sub_mul, Int.mul_sub]
    omega

/-- Discrete Dirichlet/Neumann energy. Taking a proof of the separate
spectral root formula is not a premise of this identity. -/
theorem mixedBoundary (u : Nat → Int) (T : Nat) (h0 : u 0=0)
    (hN : u (T+1)=u T) :
    isum (fun j => (u (j+1)-u j)*(u (j+1)-u j)) T =
    isum (fun j => u (j+1)*((u (j+1)-u j)-(u (j+2)-u (j+1)))) T := by
  have hh := sumByParts (fun j => u (j+1)-u j) u T
  simp only [hN,h0,Int.sub_self,Int.zero_mul,Int.mul_zero,Int.add_zero,Int.sub_zero] at hh
  exact hh

#print axioms observationEnergy
#print axioms sumByParts
#print axioms mixedBoundary
end HardMonitorUnitEdgeFinite
