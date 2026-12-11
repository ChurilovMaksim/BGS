import Std
namespace BGS.NativeFourSheetLaw
theorem deckCharacters (a b c d : Int) (h0 : a+b+c+d=0)
   (h4r : a-c=0) (h4i : b-d=0) (h2 : a-b+c-d=0) :
   a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by omega
theorem paritySurvivor (a b c d : Int) (h0 : a+b+c+d=0)
   (h4r : a-c=0) (h4i : b-d=0) :
   c=a ∧ b= -a ∧ d= -a ∧ a-b+c-d=4*a := by omega
theorem secondJetIsolation (p q : Int) (hp : p≤8) (hq : q≤8)
   (h : p+q=16) : p=8 ∧ q=8 := by omega
theorem intensityDefect : (3:Nat)*800+9*9=2481 := by decide
theorem fullEighth : (4+12*16+6*36+12*144+576:Nat)=4*679 := by decide
theorem middleEighth : (4+12*16+6*36+12*144+576-2*36:Nat)=4*661 := by decide
#print axioms deckCharacters
#print axioms paritySurvivor
#print axioms secondJetIsolation
#print axioms intensityDefect
#print axioms fullEighth
#print axioms middleEighth
end BGS.NativeFourSheetLaw
