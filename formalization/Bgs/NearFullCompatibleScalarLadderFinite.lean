import Lean

/-! Scoped finite 2×2 determinant and conditional scalar calibration.
The geometric Gibbs theorem, exact physical operator trace and its asymptotic
moment/entropy assertions are separate analytic inputs. -/
namespace Bgs.NearFullCompatibleScalarLadderFinite

theorem detProduct (a b c d e f g h : Rat) :
    (a*e+b*g)*(c*f+d*h)-(a*f+b*h)*(c*e+d*g) =
      (a*d-b*c)*(e*h-f*g) := by grind

theorem conditionalCalibration (x y d a b : Rat)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a+b=1)
    (hx : 1-d≤x ∧ x≤1+d) (hy : 1-d≤y ∧ y≤1+d) :
    1-d≤a*x+b*y ∧ a*x+b*y≤1+d := by
  have h1 := Rat.mul_le_mul_of_nonneg_left hx.1 ha
  have h2 := Rat.mul_le_mul_of_nonneg_left hy.1 hb
  have h3 := Rat.mul_le_mul_of_nonneg_left hx.2 ha
  have h4 := Rat.mul_le_mul_of_nonneg_left hy.2 hb
  have hlo : a*(1-d)+b*(1-d) ≤ a*x+b*y := by grind
  have hhi : a*x+b*y ≤ a*(1+d)+b*(1+d) := by grind
  rw [← Rat.add_mul,hs,Rat.one_mul] at hlo
  rw [← Rat.add_mul,hs,Rat.one_mul] at hhi
  exact ⟨hlo,hhi⟩

theorem conditionalMoment (a b x y c wa wb : Rat)
    (ha : a ≤ c*x) (hb : b ≤ c*y)
    (h0 : 0 ≤ wa) (h1 : 0 ≤ wb) :
    wa*a+wb*b ≤ c*(wa*x+wb*y) := by
  have h2 := Rat.mul_le_mul_of_nonneg_left ha h0
  have h3 := Rat.mul_le_mul_of_nonneg_left hb h1
  grind

theorem tupleCylinderCount (d k s : Nat) :
    d^(k+s)=d^k*d^s := Nat.pow_add _ _ _

end Bgs.NearFullCompatibleScalarLadderFinite
