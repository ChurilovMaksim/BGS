import Std
/-! Proof kernels for projective refinement, the single all-mode normalized trace and coupling.
This file does not formalize Haar integration, an effective transfer bound or the analytic laws. -/
namespace Bgs.AllHarmonicWholeSpectrumFinite

theorem weightedShiftDiagonal (a b c u v : Int) (h₁ : b=a+u) (h₂ : c=b+v) :
    (b-a)+(c-b)=u+v := by omega

theorem cyclicMinimumRotation (s m h : Int) (h₁ : -h≤m) (h₂ : s≤h) (h₃ : m≤s) :
    0≤s-m ∧ s-m≤2*h := by omega

theorem polarizationGroupCommutator (ab ba : Int) :
    (ab-ba)-(ba-ab)=2*(ab-ba) := by omega

theorem correctionWordLength (L : Nat) : L+2*(L+L)=5*L := by omega

theorem exponentRefinementInteger (j : Nat) :
    5^j≤(3^j)^4 := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [Nat.pow_succ 5 j, Nat.pow_succ 3 j]
    have w:=Nat.mul_le_mul_right 5 ih
    have d : (3^j*3)^4=(3^j)^4*81 := by grind
    omega

theorem fiveToFourthRatioCore : (5:Nat)*2^4≤3^4 := by decide

theorem weightedHorizonExponents (u : Nat) : u^8*u^2=u^10 := by grind

theorem positiveKernelCompleteness (a b x y : Int) :
    (a*x+b*y)-(a+b)*x=b*(y-x) := by grind

theorem normalizedCharacterRange (a b x y h : Nat) (hx : x≤h) (hy : y≤h) :
    a*x+b*y≤(a+b)*h := by
  have p:=Nat.mul_le_mul_left a hx
  have q:=Nat.mul_le_mul_left b hy
  have u : (a+b)*h=a*h+b*h := by grind
  omega

theorem finiteTwoPointMaximalOverlap (u v n : Nat) (u₁ : u≤n) (v₁ : v≤n) :
    min u v+min (n-u) (n-v)+ (max u v-min u v)=n := by omega

theorem onePermutationBelowConvexMean (a b u v q : Nat) (hu : 0<u) (hv : 0<v)
    (h : u*a+v*b≤(u+v)*q) : a≤q ∨ b≤q := by
  by_cases ha₀ : a≤q
  · exact Or.inl ha₀
  by_cases hb₀ : b≤q
  · exact Or.inr hb₀
  have ha : q+1≤a := by omega
  have hb : q+1≤b := by omega
  have h₁:=Nat.mul_le_mul_left u ha
  have h₂:=Nat.mul_le_mul_left v hb
  have e : u*(q+1)+v*(q+1)=(u+v)*q+(u+v) := by grind
  omega

theorem kernelPowers (z : Nat) : z^8=z^4*z^4 := by grind

theorem couplingThresholdAtEleven (m x : Nat) :
    m*x^10*x=m*x^11 := by grind

theorem simultaneousFailureUnion (p q bad cap : Nat) (hp : p≤cap) (hq : q≤cap)
    (hu : bad≤p+q) : bad≤2*cap := by omega

end Bgs.AllHarmonicWholeSpectrumFinite
