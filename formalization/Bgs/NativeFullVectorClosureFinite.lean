import Lean

/-! Finite additive anchor normalization kernels only. No analytic approximation or
native spectral law is formalized here. -/
namespace Bgs.NativeFullVectorClosureFinite

theorem finalMarkWitness (n : Nat) (u v : Int) (h : 0 < (n : Int)) :
  ((u+(v-u)) % (n:Int)) = v % (n:Int) := by
  have p : u+(v-u)=v := by omega
  rw [p]

theorem vectorFinal (x y a b : Int) :
    (x+(a-x),y+(b-y))=(a,b) := by
  congr <;> omega

theorem lastDualZero (x y : Int) (h : (x,y)=(0,0)) : x=0 ∧ y=0 := by
  simpa using h

end Bgs.NativeFullVectorClosureFinite
