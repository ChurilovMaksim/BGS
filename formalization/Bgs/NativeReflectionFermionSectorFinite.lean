import Lean

/-! Finite algebraic kernels for the double-hole reflection sector.
No analytic Haar character theory, PDE, asymptotic Laplace estimate or native
stationarity is formalized here. -/
namespace Bgs.NativeReflectionFermionSectorFinite

/-- Either assignment of two holes has the same total momentum. -/
theorem balancedAssignments (a b m : Int) :
    (a+m)+(b-m)=a+b ∧ (b+m)+(a-m)=a+b := by omega

/-- The alternative clock for the same final positive exterior momentum. -/
theorem alternativeClock (a b u v : Int) (h : u+v=a+b) :
    u-a=b-v ∧ u-b=a-v := by omega

/-- Positive shift beyond Heisenberg necessarily exits the old sea. -/
theorem exteriorShift (n h a m : Int) (hn : n=2*h+1)
    (ha : -h≤a) (hm : n<m) : h<a+m := by omega

/-- Negative shift exits through the opposite shore. -/
theorem exteriorNegShift (n h b m : Int) (hn : n=2*h+1)
    (hb : b≤h) (hm : n<m) : b-m < -h := by omega

/-- Two alternative determinant assignments have opposite signs. -/
theorem signedAssignment (w w' ε : Rat) :
    ε*w+(-ε)*w'= ε*(w-w') := by grind

/-- Numerator and denominator term bounds multiply without a dimension cost. -/
theorem gapProduct (x y a b X Y : Rat)
    (hx : 0≤x) (hy : 0≤y) (ha : x≤a) (hb : y≤a)
    (hX : b≤X) (hY : b≤Y) (hB : 0≤b) :
    x*y≤a*a ∧ b*b≤X*Y := by
  have hA : 0≤a := Rat.le_trans hx ha
  have h1 := Rat.mul_le_mul_of_nonneg_right ha hy
  have h2 := Rat.mul_le_mul_of_nonneg_left hb hA
  have h3 := Rat.mul_le_mul_of_nonneg_right hX hB
  have h4 := Rat.mul_le_mul_of_nonneg_left hY (Rat.le_trans hB hX)
  grind

/-- Sharp corner Laplace integral constant after separating X,Y,S. -/
theorem edgeConstant : (256:Nat)^2*(4*3*2*1)=1572864 := by decide

/-- Reverse triangle lower control for arbitrary residual complex traces,
encoded here as a scalar bound on their possible absolute contribution. -/
theorem rankBudget (N k a b : Nat) (ha : a=N-k) (hk : k≤N)
    (hb : b≤k) : N-2*k≤a-b := by omega

#print axioms balancedAssignments
#print axioms alternativeClock
#print axioms exteriorShift
#print axioms exteriorNegShift
#print axioms signedAssignment
#print axioms gapProduct
#print axioms edgeConstant
#print axioms rankBudget
end Bgs.NativeReflectionFermionSectorFinite
