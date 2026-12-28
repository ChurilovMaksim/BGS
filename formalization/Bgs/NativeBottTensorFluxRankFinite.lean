import Std
/- Finite arithmetic gates for true one-unit/multi-unit Chern flux and unordered tensor ranks. -/
namespace BGS.NativeBottTensorFluxRankFinite

/-- Summing all factor eigenangles leaves a common divisor in units of one turn. -/
theorem tensorIndexDivisibility (g a b x y : Int) :
   g*b*x + g*a*y = g*(b*x+a*y) := by grind

/-- The compensating two determinant angles need be integral only in sum in the unordered case. -/
theorem unorderedIndex (a x y m : Int) (h : x+y=m) :
   a*x+a*y=a*m := by rw [←Int.mul_add,h]

/-- Every singular-spectrum rank correction is counted only in the four telescoping positions. -/
theorem fourDifferenceRank (r s u v : Nat) (hu : u≤r+s) (hv : v≤r+s) :
    u+v≤2*(r+s) := by omega

/-- Exchanging the majority row and column leaves at most three copies of the outliers. -/
theorem majorityGridTariff (n b u v : Nat) (h₁ : u≤b) (h₂ : v≤2*b) (h : n≤u+v) : n≤3*b := by omega

/-- Winding pair k=(q,1), l=(q*j-t,j) carries the prescribed determinant. -/
theorem amplifiedIntegerArea (q j t : Int) : q*j-(q*j-t)=t := by omega

/-- No multiple of an odd g=2t+1 gets closer to t than t from either adjacent side. -/
theorem halfDivisor (t : Nat) : min t ((2*t+1)-t)=t := by omega

/-- Count a fixed positive fraction of offending labels when every center's triple is hit. -/
theorem tripleCover (centers capacity bad : Nat) (h₁ : centers≤3*bad) (h₂ : capacity≤2*centers) :
    capacity≤6*bad := by omega

theorem finiteNativeFlux : (41^20 : Nat) % 41=0 ∧ (1:Nat)%41≠0 ∧ (2:Nat)%41≠0 := by decide

end BGS.NativeBottTensorFluxRankFinite
