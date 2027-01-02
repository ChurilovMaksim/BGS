import Lean

/-! Exact finite arithmetic of the genuine two-window adjoint. Analytic convergence
of the native field and the thermodynamic transfer are not formalized here. -/
namespace Bgs.CriticalSeamAdjointFinite

def exchangeK (m d k : Int) := m-k-d

theorem swapInvolution (m d k : Int) : exchangeK m d (exchangeK m d k)=k := by
  simp [exchangeK]; omega

theorem swappedLengths (m d k r s : Int) :
  exchangeK m d k+s=m-k+s-d ∧ m-exchangeK m d k+r-d=k+r := by
  simp [exchangeK]; omega

theorem reversedWindow (a b d : Int) :
  -(a+d)+d= -a ∧ (b-d)+d=b ∧ (b+d)-d=b := by omega

theorem reverseConnection (p q tp tz : Int) :
  (q+p-tp) + (tz-q+tp-p-tz)=0 := by omega

theorem mirroredArea (B : Int → Int → Int) (u s t : Int) :
  B u t-B u s + (B u s-B u t)=0 := by omega

theorem twoFeasibleIneqs (m h t r s d : Int) :
  (h≤h+t+r ∧ h≤m-(h+t)+s-d) ↔
  (-r≤t ∧ t≤s-d-(2*h-m)) := by omega

theorem reflectionInvolution (t d π : Int) : -d-π-(-d-π-t)=t := by omega

theorem oddThresholdWitness : ¬((0:Int)≤0 ∧ (0:Int)≤0-(2*5-9)) := by decide

theorem wedgeIndefinite : (0:Int)*3-1*1<0 := by decide

theorem pairRealGram (x y u v : Int) :
  (x*u+y*v)^2+(y*u-x*v)^2=(x*x+y*y)*(u*u+v*v) := by grind

theorem twoFilteredClocks (E O a b : Int) (h₁ : E=0) (h₂ : O=0) :
   a*E+b*O=0 := by simp [h₁,h₂]

end Bgs.CriticalSeamAdjointFinite
