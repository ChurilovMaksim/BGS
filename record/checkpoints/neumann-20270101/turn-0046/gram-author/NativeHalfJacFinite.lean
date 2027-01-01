import Std
/-! bd53b09d finite identities. Hyperbolic foliation regularity, absolute-continuity and the W6 limit are not replaced by these kernels. -/
namespace BGS.NativeHalfJac
/-- Defect slide cancellation is exact before exponentiating; x,z,q are scalar evaluations. -/
theorem oneDateSlide (x z q : Int) :
 (z-x)-(z-q)-(q-x)=0 := by omega
/-- Opposite infinite tails leave two located scalar boundaries, not two absolute sums. -/
theorem swappedTail (x y p q : Int) : (x-y)+(p-q)+(y-p)+(q-x)=0 := by omega
/-- Conditional density, stable holonomy and short transfer have *the same* sign in the doubled log-Jacobian. -/
theorem doubleJac (past future short : Int) :
 2*(past+future-short)=2*past+2*future-2*short := by omega
theorem inverseHalfJac (g gi : Int) (h : gi= -g) : gi+2*g=g := by omega
/-- Original negative calendar after reversal/slide changes exactly one exponent. -/
theorem exchangedUExponent (d o : Int) : -d+(-o)= -(o+d) := by omega
theorem exchangedVerticalExponent (d : Int) : (-d)+d=0 := by omega
theorem diagonalIff (a b d : Int) : a=b+d ↔ 2*a=a+b+d := by omega
theorem physicalMassExponent (a b d t : Int) (h₁ : a=t) (h₂ : b= -t) (h₃ : d=2*t) (ht : t≥0) :
 a+b=0 ∧ max 0 (d+a)+max d b=5*t ∧ d+max 0 (-a)+max 0 (-b)=3*t := by omega
theorem canonicalSquaredError (places clocks scale err excess : Int)
 (h₁ : places=2) (h₂ : clocks=1) (h₃ : scale=2) (h₄ : err=2) (h₅ : excess≤0) :
 places+clocks-scale-err+excess≤ -1 := by omega
/-- A strictly interior witness is handled without subtracting point masses on a half-open edge. -/
theorem strictEnlargement (a b v t : Int) (x : a+t<v) (y : v<b-t) (h : t≥0) :
 a<v ∧ v<b := by omega
#print axioms oneDateSlide
#print axioms swappedTail
#print axioms doubleJac
#print axioms inverseHalfJac
#print axioms exchangedUExponent
#print axioms exchangedVerticalExponent
#print axioms diagonalIff
#print axioms physicalMassExponent
#print axioms canonicalSquaredError
#print axioms strictEnlargement
end BGS.NativeHalfJac
