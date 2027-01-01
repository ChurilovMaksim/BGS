import Lean

/-! Exact finite detector layer: signed hook summands, accumulated perturbation budget,
a true probability event and an invariant discrete reparametrization. The analytic
circle planting, Casimir semigroup, radius and asymptotic statements are not formalized. -/
namespace Bgs.NativeLevelOneSecularHorizonFinite

def sumR : Nat → (Nat → Rat) → Rat
| 0, _ => 0
| n+1, f => sumR n f + f n

def budget : Nat → Rat → Rat
| 0, _ => 0
| n+1, d => budget n d + d

theorem hookSignedStep (l : Nat) : ((-1 : Rat)^l)*((-1 : Rat)^l) = 1 := by
  induction l with
  | zero => simp only [Rat.pow_zero]; grind
  | succ l ih => simp only [Rat.pow_succ]; grind

theorem sumCongr (n : Nat) (f g : Nat → Rat) (h : ∀ i, i<n → f i=g i) :
 sumR n f=sumR n g := by
 induction n with
 | zero => rfl
 | succ n ih =>
   have ht := ih (fun i hi => h i (by omega))
   have hn := h n (by omega)
   simp only [sumR,ht,hn]

theorem signedCycleOnly (k : Nat) (p : Rat) (w : Nat → Rat) :
 sumR k (fun i => ((-1 : Rat)^i)*(w i)*(((-1 : Rat)^i)*p)) =
 sumR k (fun i => w i*p) := by
 apply sumCongr
 intro i hi
 have h:=hookSignedStep i
 grind

theorem summedBiasEnvelope (k : Nat) (f g : Nat → Rat) (d : Rat)
 (h : ∀ i, i<k → -d≤f i-g i ∧ f i-g i≤d) :
 -budget k d≤sumR k f-sumR k g ∧ sumR k f-sumR k g≤budget k d := by
 induction k with
 | zero => simp only [sumR,budget]; grind
 | succ k ih =>
   have ht := ih (fun i hi => h i (by omega))
   have hk:=h k (by omega)
   simp only [sumR,budget]; grind

theorem positiveWeightedTest (m noise threshold : Rat) (hm : 3*threshold≤2*m)
 (hn : -threshold/2≤noise) : threshold≤m+noise := by grind

theorem invariantEventGap (native ref α β : Rat)
 (hp : 1-α≤native) (hq : ref≤β) : 1-α-β≤native-ref := by grind

theorem discreteHiddenAngle (n : Nat) (f : Nat → Rat) (original rotated : Nat → Nat)
 (same : ∀ i, i<n→f (original i)=f (rotated i)) :
 sumR n (fun i=> f (original i))=sumR n (fun i=> f (rotated i)) :=
 sumCongr n _ _ same

theorem recordDoubleCap (p N B : Nat) (hN : B≤N) (hp : B≤p) :
 B*B≤N*p := Nat.mul_le_mul hN hp

theorem evenEndpointCubic (s N k : Rat) (h : N*k=s) : N^2*k^2=s^2 := by grind

theorem finiteHookCasimir (k l : Int) :
 (k-l)*(k-l-1)-l*(l+1)=k*(k-1-2*l) := by grind

theorem ratPowAddition (i j : Nat) (a : Rat) : a^i*a^j=a^(i+j) := by
 induction j with
 | zero => simp only [Rat.pow_zero,Nat.add_zero]; grind
 | succ j ih =>
   change a^i*a^(j+1)=a^((i+j)+1)
   rw [Rat.pow_succ a j, Rat.pow_succ a (i+j)]
   grind

theorem rootMajorantProduct (k j : Nat) (a : Rat) (h:j≤k) :
 a^(k-j)*a^j=a^k := by
 rw [ratPowAddition]; congr 1; omega

#print axioms hookSignedStep
#print axioms sumCongr
#print axioms signedCycleOnly
#print axioms summedBiasEnvelope
#print axioms positiveWeightedTest
#print axioms invariantEventGap
#print axioms discreteHiddenAngle
#print axioms recordDoubleCap
#print axioms evenEndpointCubic
#print axioms finiteHookCasimir
#print axioms ratPowAddition
#print axioms rootMajorantProduct
end Bgs.NativeLevelOneSecularHorizonFinite
