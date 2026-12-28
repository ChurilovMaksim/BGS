import Std
/-! Narrow group-polynomial and pedestal arithmetic kernels. -/
namespace Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite

theorem threeBlockSum (x y z u v w a b c d : Int)
    (hx : u=d*x+a)(hy : v=d*y+b)(hz : w=d*z+c) :
    u+v+w=d*(x+y+z)+(a+b+c) := by
  rw [hx,hy,hz,Int.mul_add,Int.mul_add]; omega

theorem cyclicSeamSum (x y z u v w : Int)
    (h1 : u=y)(h2 : v=z)(h3 : w=x) :
    u+v+w=x+y+z := by omega

theorem sameOrbitFiberBudget (selected fibers g G : Nat)
    (h : selected≤fibers*g) (hg : g≤G) :
    selected≤fibers*G := Nat.le_trans h (Nat.mul_le_mul_left fibers hg)

/-- Fixed balanced collective subtraction removes k including zero and
the k−1 full-block geometric reroots. -/
theorem geometricPedestal (k : Nat) (h : k≥1) :
    1+(k-1)=k := by omega

/-- Extra factor two in the even k half-period polynomial. -/
theorem twicePolynomial (p q : Int) (h : q=p) : p+q=2*p := by omega

/-- For odd k=5 example, doubling permutes all powers modulo k. -/
theorem oddDoubleExample :
    ((2*0)%5=0 ∧ (2*1)%5=2 ∧ (2*2)%5=4 ∧
        (2*3)%5=1 ∧ (2*4)%5=3) := by decide

/-- A fixed k>1 cannot equal k². -/
theorem squareSeparation (k : Nat) (h : 2≤k) : k<k*k := by
    have hh := Nat.mul_le_mul_right k h
    omega

end Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite
#print axioms Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite.threeBlockSum
#print axioms Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite.cyclicSeamSum
#print axioms Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite.sameOrbitFiberBudget
#print axioms Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite.geometricPedestal
#print axioms Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite.twicePolynomial
#print axioms Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite.oddDoubleExample
#print axioms Bgs.NativeGeneralCyclotomicDisplacementTotalSeamFinite.squareSeparation
