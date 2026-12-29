import Lean

/-! Finite sign, certificate, tensor-product and spectral-transfer algebra for
one-step static Heisenberg reconstruction; no semiclassical theorem in Lean. -/
namespace Bgs.NativeTwoSymbolStaticIntertwinerFinite

theorem moyalCubicCoefficient (x:Rat) : (-64*x*x*x)/192 = -(x*x*x/3) := by grind

theorem scalarNormDrop (x y:Rat) : (x-y)*(x-y)=x*x+y*y-2*x*y := by grind

theorem normDefect (r:Rat) : 1-r*r=(1-r)*(1+r) := by grind

theorem nonnegativeRootPhaseLoss (r:Rat) : (1-r)*(1-r)+1-r*r=2*(1-r) := by grind

theorem cubicKernelGain (n h e:Rat) (hh:n*h=1) : n*(h*h*h*h*e)=h*h*h*e := by
 calc n*(h*h*h*h*e)=(n*h)*(h*h*h*e) := by grind
      _ = h*h*h*e := by simp[hh]

def swapMiddle (x:(Nat×Nat)×(Nat×Nat)) : (Nat×Nat)×(Nat×Nat) :=
  ((x.1.1,x.2.1),(x.1.2,x.2.2))

theorem twoDimensionalReindex (x:(Nat×Nat)×(Nat×Nat)) : swapMiddle (swapMiddle x)=x := by
  rcases x with ⟨⟨i,j⟩,⟨k,l⟩⟩
  rfl

theorem collapsedTensorTrace (a b c d:Rat): (a+c)*(b+d)=a*b+a*d+c*b+c*d := by grind

theorem canonicalTelescopingScale (n e:Rat): n*(n*e)=n*n*e := by grind

#print axioms moyalCubicCoefficient
#print axioms scalarNormDrop
#print axioms normDefect
#print axioms nonnegativeRootPhaseLoss
#print axioms cubicKernelGain
#print axioms twoDimensionalReindex
#print axioms collapsedTensorTrace
#print axioms canonicalTelescopingScale
end Bgs.NativeTwoSymbolStaticIntertwinerFinite
