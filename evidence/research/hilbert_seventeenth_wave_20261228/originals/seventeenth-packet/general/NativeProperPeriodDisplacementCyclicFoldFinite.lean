import Std
/-! Narrow exact cyclic-fold arithmetic kernels; the true operator
cut estimate, Green bound and broad-monitor gap are not formalized. -/
namespace Bgs.NativeProperPeriodDisplacementCyclicFoldFinite

theorem differenceRecurrence (u1 u2 v1 v2 n1 n2 q a : Int)
    (hu : v1=a*u1+n1-q) (hv : v2=a*u2+n2-q) :
    v2-v1=a*(u2-u1)+(n2-n1) := by
  rw [hu,hv,Int.mul_sub]
  omega

theorem sameSeamOffset (start1 start2 finish1 finish2 : Int)
    (h : finish2-finish1=start2-start1) :
    finish2-start2=finish1-start1 := by omega

theorem seamAnti (first second end1 end2 : Int)
    (h1 : end1=second) (h2 : end2=first) :
    end2-end1= -(second-first) := by omega

theorem repeatedDefect (a b c : Int) :
    (b-a)+(c-b)+(a-c)=0 := by omega

theorem halfPolynomial (a w1 w2 : Int) :
    a*w1+w2-(w2-w1)=(a+1)*w1 := by
  rw [Int.add_mul]; omega

theorem modularUnique (n r q : Int) (hn : 0<n)
    (h : r=n*q) (hl : -n<r) (hu : r<n) :
    r=0 := by
  rcases Int.lt_trichotomy q 0 with hneg|heq|hpos
  · have hq' : q≤ -1 := by omega
    have hh := Int.mul_le_mul_of_nonneg_left hq' (Int.le_of_lt hn)
    have he : n * (-1) = -n := by simp
    omega
  · subst q
    simp_all
  · have hq' : 1≤q := by omega
    have hh := Int.mul_le_mul_of_nonneg_left hq' (Int.le_of_lt hn)
    have he : n*1=n := by simp
    omega

end Bgs.NativeProperPeriodDisplacementCyclicFoldFinite
#print axioms Bgs.NativeProperPeriodDisplacementCyclicFoldFinite.differenceRecurrence
#print axioms Bgs.NativeProperPeriodDisplacementCyclicFoldFinite.sameSeamOffset
#print axioms Bgs.NativeProperPeriodDisplacementCyclicFoldFinite.seamAnti
#print axioms Bgs.NativeProperPeriodDisplacementCyclicFoldFinite.repeatedDefect
#print axioms Bgs.NativeProperPeriodDisplacementCyclicFoldFinite.halfPolynomial
#print axioms Bgs.NativeProperPeriodDisplacementCyclicFoldFinite.modularUnique
