import Lean

/-! Scoped finite metric spectrum algebra. The operator singular-value and classical
polar decomposition, native FM021 gap and probability law are not asserted by Lean. -/
namespace Bgs.NativeGaugeMetricSpectrumFinite

structure M where
  a : Rat
  b : Rat
  c : Rat
  d : Rat

def one : M := ⟨1,0,0,1⟩
def tr (m : M) : M := ⟨m.a,m.c,m.b,m.d⟩
def add (x y : M) : M := ⟨x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d⟩
def sub (x y : M) : M := ⟨x.a-y.a,x.b-y.b,x.c-y.c,x.d-y.d⟩
def mul (x y : M) : M := ⟨x.a*y.a+x.b*y.c,x.a*y.b+x.b*y.d,x.c*y.a+x.d*y.c,x.c*y.b+x.d*y.d⟩

/-- Multiplying through both noncommuting resolvents gives exactly I−C* C. -/
theorem resolventNumerator (a b c d : Rat) :
  let C : M := ⟨a,b,c,d⟩
  sub (add (sub one (tr C)) (sub one C)) (mul (sub one (tr C)) (sub one C)) = sub one (mul (tr C) C) := by
  dsimp [one,tr,add,sub,mul]
  congr 1 <;> grind

/-- The three mathematically distinct metric spectral multiplicities fill the entire
trace-zero real Hermitian direction space. -/
theorem multiplicities (n : Nat) (h : 2≤n) :
    (n-1)+(n-1)*(n-1)+(n-1)=n*n-1 := by
  let k := n-1
  have hn : n=k+1 := by dsimp [k]; omega
  have hsub : n-1=k := rfl
  rw [hsub, hn]
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

/-- Scalar polynomial identity underlying the ratio bounds. -/
theorem ratioFactor (r : Rat) : 1-r*r=(1-r)*(1+r) := by grind

end Bgs.NativeGaugeMetricSpectrumFinite
