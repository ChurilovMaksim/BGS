import Lean

/-! Exact finite ingredients of the level-32 real-Gaussian sign tubes. Only
rational/natural inequalities; no claim to formal Gaussian, Sturm or native BGS. -/
namespace Bgs.NativeInverseSturmEightEscapeFinite

theorem dimension :
  (41:Nat)^32=4065214023175683899921868126254722311886802750234881 ∧
  (41:Nat)^96*100000000 < 672*10^160 := by decide +kernel

theorem tubeGap : (2:Rat)*(320/100+36/100)<41/5 ∧ (41:Rat)/15>27/10 := by decide +kernel

theorem trueSignedCut :
  (8:Rat)/(4/10-4/100)+(9/10)*26/(1-(9/10)/(27/10))<59 ∧
  (2:Rat)*(41/5)/261<63/1000 := by decide +kernel

theorem positiveTerminal :
  ((14:Rat)/100)^8/240-(32:Rat)/100*(8/100)^8>1/10^40 := by decide +kernel

theorem positiveBoundary :
  ((32:Rat)/100)^8/(5*55)-(8:Rat)^8/100^8>1/10^40 := by decide +kernel

theorem farTailQuadratic (w : Rat) (h : 27/10 ≤ w) :
   -50*(w-36/100)^2+13*w^2 ≤ -23*w^2 := by
   have h1 : 0 ≤ w := by grind
   have h2 : 0 ≤ 14*w-36 := by grind
   have hm := Lean.Grind.OrderedRing.mul_nonneg h1 h2
   grind

theorem terminalProbBudget :
   (9:Rat)/10/((251/100)*42)>1/120 ∧
   (8:Rat)/100/((1/10)*(250/100))=32/100 := by decide +kernel

theorem physicalMass (m g : Rat)
 (hg : 40/41-123/1000-82/1000-(663/100)/25-2*(41/5)/261 < g)
 (hm : 20/41*g ≤ m) : 215/1000 < m := by grind

theorem physicalFlux :
 (2*(314159:Rat)/100000*(215/1000))^2*(99/100)>(134/100)^2 := by decide +kernel

theorem lossFromDisjoint (before after insideBefore insideAfter : Nat)
 (hm : insideBefore=8*before) (hz : insideAfter=0)
 (h : insideBefore-insideAfter≤2*after) : 4*before≤after := by omega

end Bgs.NativeInverseSturmEightEscapeFinite
