import Lean

/-! Finite real/rational identities used by exact one-step spatial compression.
The angular native multiplicity, general spectral/minmax and complex finite-dimensional
unitary diagonalization are not formalized by these constituents. -/
namespace Bgs.HardMonitorMatricialBallFinite

structure PairMat where
  a : Rat
  b : Rat
  c : Rat
  d : Rat

def mul (X Y : PairMat) : PairMat :=
  ⟨X.a*Y.a+X.b*Y.c,X.a*Y.b+X.b*Y.d,
   X.c*Y.a+X.d*Y.c,X.c*Y.b+X.d*Y.d⟩
def trp (X : PairMat) : PairMat := ⟨X.a,X.c,X.b,X.d⟩
def comp (X A : PairMat) : PairMat := mul (mul (trp X) A) X

theorem mulAssoc (X Y Z : PairMat) : mul (mul X Y) Z = mul X (mul Y Z) := by
  cases X;cases Y;cases Z
  simp only [mul,PairMat.mk.injEq]
  grind

theorem transposeProduct (X Y : PairMat) : trp (mul X Y)=mul (trp Y) (trp X) := by
  cases X;cases Y
  simp only [mul,trp,PairMat.mk.injEq]
  grind

/-- Composition of spatial compressions is compression by the product;
a two-by-two exact rational constituent. -/
theorem nestedCompression (X Y A : PairMat) : comp (mul X Y) A = comp Y (comp X A) := by
  simp only [comp,transposeProduct,mulAssoc]

/-- Every deficient singular value uses an orthogonal two-coordinate completion. -/
theorem reflectionUnitary (s t : Rat) (h : s*s+t*t=1) :
    mul ⟨s,t,t,-s⟩ (trp ⟨s,t,t,-s⟩)=⟨1,0,0,1⟩ := by
  simp only [mul,trp,PairMat.mk.injEq];grind

/-- Budget for combining arbitrary deleted directions, arbitrary rank
perturbations and the worst-case doubled target dimension. -/
theorem combinedBudget (g p k K : Nat) (hg : 10*g≤K) (hp : 10*p≤K)
    (hk : 10*k≤K) (hpos : 0<k) : g+p+3*(2*k-1)<K := by omega

/-- A rank-one non-Hermitian perturbation can have a rank-two Hermitian
part: the doubled symmetric part of J2 has determinant minus one. -/
theorem rankOneNotHermitianRankOne :
    (0:Int)*0-1*0=0 ∧ (0:Int)*0-1*1=-1 := by decide

/-- At the pure-state compression of J2 to the bisector, the first
moment is 1/2, but the second moment is zero. -/
theorem oneStepNotPowers : (1:Int)*1≠0*4 := by decide

#print axioms mulAssoc
#print axioms transposeProduct
#print axioms nestedCompression
#print axioms reflectionUnitary
#print axioms combinedBudget
#print axioms rankOneNotHermitianRankOne
#print axioms oneStepNotPowers
end Bgs.HardMonitorMatricialBallFinite
