/- Kernel-only components of the complete two-hole identity. This is not a
formalization of the physical transfer theorem or of its toric asymptotics. -/
import Std
namespace Bgs.NativeCanonicalTwoHoleSecantsFinite

/-- Coefficient at d of the sum of forward minus shifted clock atoms. -/
def secantMass (a : Int → Int) (h d : Int) : List Int → Int
  | [] => 0
  | m::l => (if m=d then a m else 0) - (if m-h=d then a m else 0) + secantMass a h d l

def clockMass (a : Int → Int) (d : Int) : List Int → Int
  | [] => 0
  | m::l => (if m=d then a m else 0) + clockMass a d l

/-- No further clock supplies the same fixed two-hole signature: general
finite atomic integration by parts, with arbitrary repeated times and weights. -/
theorem exactClockMass (a : Int → Int) (h d : Int) (l : List Int) :
    secantMass a h d l = clockMass a d l - clockMass a (d+h) l := by
  induction l with
  | nil => simp [secantMass,clockMass]
  | cons m l ih =>
    simp only [secantMass,clockMass,ih]
    have he : m-h=d ↔ m=d+h := by omega
    by_cases hz : m = d+h
    · have h₁ := he.mpr hz
      simp only [if_pos h₁,if_pos hz]; omega
    · have h₁ : ¬m-h=d := fun h₂ => hz (he.mp h₂)
      simp only [if_neg h₁,if_neg hz]; omega

/-- Sorting two replaced Vandermonde rows at i<j costs opposite signs in
the two orientations. The internal lists are unchanged. -/
theorem oppositeSortingParity (n i j : Nat) (hi : 1≤i) (hj : i<j) (hn : j≤n) :
    ((j-1)+(n-i-1)) % 2 = 1 - ((i-1)+(n-j)) % 2 := by omega

theorem twoExtremes (n i j m : Int) (hm : n<m) :
    let p:=i-1; let q:=n-j; let h:=j-i
    (n-i+m)-(n-1)=m-p ∧ (n-j)-m=q-m ∧
    (n-j+m)-(n-1)=(m-h)-p ∧ (n-i)-m=q-(m-h) ∧ m-h≥p+q+2 := by
  dsimp; omega

/-- Strictly sub-half-width price for the earliest merged increments:
this is the actual degree-separation step after analytically identifying
the native toric costs. No finite sentinel or numerical rounding. -/
theorem lessThanHalfTotal (cost : List Int) (D : Int) (hh : ∀ a ∈ cost, 2*a < D) :
    2*cost.sum ≤ (cost.length:Int)*D := by
  induction cost with
  | nil => simp
  | cons a t ih =>
    have h₁ := hh a (List.mem_cons_self ..)
    have h₂ := ih (fun b hb => hh b (List.mem_cons_of_mem _ hb))
    change 2*(a+t.sum) ≤ ((t.length:Int)+1)*D
    rw [Int.add_mul,Int.one_mul]
    omega

/-- Exact general identification of the unique highest final-clock term
once strict arm and degree dominance are given. -/
theorem lastClockStrict (D M d B A : Int) (hD : 0<D) (hd : d<M) (hBA : B≤A) :
    d*D-A < M*D-B := by
  have t := Int.mul_lt_mul_of_pos_right hd hD
  omega

end Bgs.NativeCanonicalTwoHoleSecantsFinite
