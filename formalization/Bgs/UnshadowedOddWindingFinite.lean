import Std.Tactic

/-! Exact integer guards for the anchored winding relift and robust
odd-seam obstruction; the analytic cut and operator shadow estimates are
not claimed formalized. -/
namespace Bgs.UnshadowedOddWindingFinite

theorem wrapBothOne
    (N x y u v : Int) (hN: 0<N)
    (hx0: N≤4*x) (hx1: 10*x≤3*N)
    (hy0: 0≤y) (hy1: 20*y≤N)
    (hu0: -N≤100*u) (hu1: 100*u≤N)
    (hv0: -N≤100*v) (hv1: 100*v≤N) :
    -N < 2*(3*x+2*y+u-N) ∧ 2*(3*x+2*y+u-N) < N ∧
    -N < 2*(4*x+3*y+v-N) ∧ 2*(4*x+3*y+v-N) < N := by omega

theorem halfSignAfterClosing (x y u d N : Int)
    (h: d=3*x+2*y+u-N) :
    (x-d+u)%2=N%2 := by omega

theorem endpointMarkedDivisible (m1 m2 v d d' N b : Int)
   (h: d'=m1*d+m2+v-N*b) :
    v+(d-d')+(m1-1)*d+m2=N*b := by rw [h]; grind

theorem consecutiveFloor (x a b : Nat) (h: x≤a+b) :
    x≤2*max a b := by omega

theorem cutRadiusGuard : 585*100 < 10^80 := by decide

def addTag (p q : Int × Int) : Int × Int :=
  (3*p.1+2*p.2+q.1,4*p.1+3*p.2+q.2)
def accumulate (p : Int × Int) : List (Int × Int) → Int × Int
  | [] => p
  | q::qs => accumulate (addTag p q) qs
theorem parityMemoryFirst (p : Int × Int) (l : List (Int × Int)) :
    (accumulate p l).1%2=(p.1+(l.map Prod.fst).sum)%2 := by
  induction l generalizing p with
  | nil => simp [accumulate]
  | cons q qs ih =>
    simp only [accumulate, List.map_cons, List.sum_cons]
    rw [ih]
    simp only [addTag]
    omega
theorem parityMemorySecond (p : Int × Int) (l : List (Int × Int)) :
    (accumulate p l).2%2=(p.2+(l.map Prod.snd).sum)%2 := by
  induction l generalizing p with
  | nil => simp [accumulate]
  | cons q qs ih =>
    simp only [accumulate, List.map_cons, List.sum_cons]
    rw [ih]
    simp only [addTag]
    omega
#print axioms parityMemoryFirst
#print axioms parityMemorySecond
#print axioms wrapBothOne
#print axioms halfSignAfterClosing
#print axioms endpointMarkedDivisible
#print axioms consecutiveFloor
#print axioms cutRadiusGuard
end Bgs.UnshadowedOddWindingFinite
