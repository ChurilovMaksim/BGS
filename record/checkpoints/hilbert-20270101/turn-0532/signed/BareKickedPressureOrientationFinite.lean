import Lean

/-! Exact Pell and adjugate arithmetic behind the odd-modulus bare trace. Positive
coefficient monotonicity on arbitrary finite sums; no infinite Hardy or heat theorem
is claimed as formalized. -/
namespace Bgs.BareKickedPressureOrientationFinite

theorem pellPowerStep (a b : Int) :
 (a+2*b)^2-2*(a+b)^2=-(a^2-2*b^2) := by grind

theorem oddSquareFactor (h f : Int) (p : h^2-2*f^2= -1) :
 h^2+2*f^2-1=2*h^2 ∧ 4*h*f=2*h*(2*f) := by grind

theorem evenSquareFactor (c d : Int) (p : c^2-2*d^2=1) :
 c^2+2*d^2-1=4*d^2 ∧ 4*d^2-2*c^2= -2 := by grind

theorem inverseFirstRow (a b c d u v : Int) :
 (a*d-b*c)*u=d*(a*u+b*v)-b*(c*u+d*v) := by grind
theorem inverseSecondRow (a b c d u v : Int) :
 (a*d-b*c)*v= -c*(a*u+b*v)+a*(c*u+d*v) := by grind

theorem determinantUnitRowKernel (N a b c d u v : Int)
 (h : a*d-b*c= -1) (hx : N ∣ a*u+b*v) (hy : N ∣ c*u+d*v) :
 N∣u ∧ N∣v := by
 obtain ⟨p,hp⟩:=hx
 obtain ⟨q,hq⟩:=hy
 have r1:=inverseFirstRow a b c d u v
 have r2:=inverseSecondRow a b c d u v
 rw [h,hp,hq] at r1 r2
 constructor
 · refine ⟨b*q-d*p,?_⟩; grind
 · refine ⟨c*p-a*q,?_⟩; grind

theorem oddDivisorCancelsTwo (N s t u : Int) (hz : 2*s+N*t=1) (hh : N∣2*u) :
 N∣u := by
 obtain ⟨p,hp⟩:=hh
 refine ⟨s*p+t*u,?_⟩
 have hu : (2*s+N*t)*u=u := by rw [hz]; grind
 have h2 : (2*s+N*t)*u=s*(2*u)+N*t*u := by grind
 rw [hp] at h2
 grind

def sumN : Nat → (Nat → Nat) → Nat
 | 0, _ => 0
 | k+1, f => sumN k f+f k

theorem positiveConvolutionMajorant (n : Nat) (a b A B : Nat → Nat)
 (h1 : ∀ i, i<n→a i≤A i) (h2 : ∀ i, i<n→b i≤B i) :
 sumN n (fun i=>a i*b i) ≤sumN n (fun i=>A i*B i) := by
 induction n with
 | zero => simp [sumN]
 | succ n ih =>
   have ht:=ih (fun i hi=>h1 i (by omega)) (fun i hi=>h2 i (by omega))
   have hn:=Nat.mul_le_mul (h1 n (by omega)) (h2 n (by omega))
   simp only [sumN]
   omega

theorem overlapFromPointwiseFloor (g x c : Rat) (h1:0≤c) (h2:c≤1) (hx:c≤x)
 (hg:0≤g) : c*(min g 1) ≤ min g x := by
 by_cases h:g≤1
 · have mult:=Rat.mul_nonneg (show 0≤1-c by grind) hg
   have m1:=Rat.mul_nonneg h1 (show 0≤1-g by grind)
   by_cases h3:g≤x
   · simp only [Rat.min_def,if_pos h,if_pos h3]; grind
   · simp only [Rat.min_def,if_pos h,if_neg h3]; grind
 · by_cases h3:g≤x
   · simp only [Rat.min_def,if_neg h,if_pos h3]; grind
   · simp only [Rat.min_def,if_neg h,if_neg h3]; grind

#print axioms pellPowerStep
#print axioms oddSquareFactor
#print axioms evenSquareFactor
#print axioms inverseFirstRow
#print axioms inverseSecondRow
#print axioms determinantUnitRowKernel
#print axioms oddDivisorCancelsTwo
#print axioms positiveConvolutionMajorant
#print axioms overlapFromPointwiseFloor
end Bgs.BareKickedPressureOrientationFinite
