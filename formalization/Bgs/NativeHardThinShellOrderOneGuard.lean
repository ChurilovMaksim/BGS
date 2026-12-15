import Std

/-! Finite algebra/mask guards; no chart, Fourier integral, or orbit is formalized. -/

theorem smallerMovedLastDate (u next radius large following : Int)
    (hOld : radius < next ∧ u ≤ radius)
    (hLost : next ≤ large)
    (hFollowing : large < following) :
    radius < next ∧ next ≤ large ∧ large < following := by omega

theorem sameDateAndMovedDateDisjoint (u radius : Int) :
    ¬ (u ≤ radius ∧ radius < u) := by omega

theorem shellFlatDifference (bNew bIntersect bMoved bOld : Int)
    (h : bOld = bIntersect+bMoved) :
    bNew - bIntersect - bMoved = bNew - bOld := by omega

theorem radiusIncrementCleared (r e : Int) :
    (r+e)*(r+e)-r*r = 2*(r*e)+e*e := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_comm e r]
  omega

theorem thinShellCoefficientCleared :
    (3 : Int)*(-4)*2 = -6*4 := by decide
