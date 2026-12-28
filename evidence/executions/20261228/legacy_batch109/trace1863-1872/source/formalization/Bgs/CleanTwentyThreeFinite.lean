import Std
/-! Finite exact coefficient/geometry/Schur budget guards. The actual Weyl
Dyson identities, Fourier projection, entropy and BGS are analytic assertions. -/
namespace Bgs.CleanTwentyThreeFinite
set_option maxRecDepth 10000
set_option maxHeartbeats 0

/-- The dyadic large reverse-type ratio uses 9·.23925² > 1/2. -/
theorem dyadic_reverse_factor : 18 * (23925 : Nat)^2 > 10^10 := by decide
/-- Exact stable/unstable residual bound: .172/5.656 < .031. -/
theorem residual_ratio : (172 : Nat)*1000 < 31*5656 := by decide

/-- Unreduced positive fraction pairs.  Comparison clears denominators;
subtraction here is used only for the positive rates checked below. -/
structure F where
 num : Nat
 den : Nat
private def q (n d : Nat) : F := ⟨n,d⟩
private def add (x y : F) : F := ⟨x.num*y.den+y.num*x.den,x.den*y.den⟩
private def sub (x y : F) : F := ⟨x.num*y.den-y.num*x.den,x.den*y.den⟩
private def mul (x y : F) : F := ⟨x.num*y.num,x.den*y.den⟩
private def div (x y : F) : F := ⟨x.num*y.den,x.den*y.num⟩
private def pow (x : F) (p : Nat) : F := ⟨x.num^p,x.den^p⟩
private def lt (x y : F) : Prop := x.num*y.den<y.num*x.den
private instance (x y : F) : Decidable (lt x y) := Nat.decLt _ _
local infixl:65 " +f " => add
local infixl:65 " -f " => sub
local infixl:70 " *f " => mul
local infixl:70 " /f " => div
local infixr:80 " ^f " => pow
local infix:50 " <f " => lt
private def Ehi := q 2719 1000
private def Elo := q 2718 1000
private def rawD := q 44 7 *f
  (q 10173 50000 *f Ehi^f5 +f q 283 20000 *f Ehi^f10 +f
   q 283 16000 *f Ehi^f25 +f q 26669 50000 *f Ehi^f30 +f
   q 906717 100000 *f Ehi^f35 +f q 17721 25000 *f Ehi^f40 +f
   q 2547 80000 *f Ehi^f45)
private def D := q (823*10^16) 1

theorem exact_symbol_budget : rawD <f D := by decide
private def t := D /f q (10^80) 1
private def b := q 1 10
private def a := q 49 10
private def MS := q 8 1 ^f 23 *f Ehi^f5 *f (q 23 1 /f (Elo*f a))^f23
private def MU := q 9 1 ^f 23 *f (q 46 1 /f (Elo*f a))^f46
private def C := q 24 1 *f t
private def R := q 4 1 *f t
private def rateSc := b /f q 20 1
private def rateSr := b /f q 121 1
private def rateUc := q 5656 1000 *f b
private def rateUr := b /f q 1031 1000
private def rateFc := q 5 20
private def rateFr := q 5 121
private def BSc := MS *f C /f (Elo*f (rateSc-f C))
private def BSr := MS *f R /f (Elo*f (rateSr-f R))
private def BUc := MU *f C /f (Elo*f (rateUc-f C))
private def BUr := MU *f R /f (Elo*f (rateUr-f R))
private def BFc := C /f (Elo*f (rateFc-f C))
private def BFr := R /f (Elo*f (rateFr-f R))
private def near := q 1 (2^46) +f q 1 (2^69) +f q 1 (2^92) +f q 1 (2^46) /f (q 1 1-f q 1 (2^23))

theorem positive_rates : C <f rateSc ∧ R <f rateSr ∧ C <f rateUc ∧ R <f rateUr ∧ C <f rateFc ∧ R <f rateFr := by decide

theorem same_type_budget : BSc <f q 3687 (10^33) ∧ BSr <f q 3687 (10^33) := by decide

theorem reverse_type_budget : BUc <f q 6589 (10^17) ∧ BUr <f q 6589 (10^17) := by decide

theorem forward_type_budget : BFc <f q 3 (10^60) ∧ BFr <f q 3 (10^60) := by decide

theorem admitted_budget : near <f q 2843 (10^17) := by decide

theorem final_total_budget : (q 101 100 *f q 2843 (10^17) +f q 3687 (10^33) +f q 6589 (10^17)) <f q 1 (10^13) := by decide

end Bgs.CleanTwentyThreeFinite
#print axioms Bgs.CleanTwentyThreeFinite.dyadic_reverse_factor
#print axioms Bgs.CleanTwentyThreeFinite.residual_ratio
#print axioms Bgs.CleanTwentyThreeFinite.exact_symbol_budget
#print axioms Bgs.CleanTwentyThreeFinite.positive_rates
#print axioms Bgs.CleanTwentyThreeFinite.same_type_budget
#print axioms Bgs.CleanTwentyThreeFinite.reverse_type_budget
#print axioms Bgs.CleanTwentyThreeFinite.forward_type_budget
#print axioms Bgs.CleanTwentyThreeFinite.admitted_budget
#print axioms Bgs.CleanTwentyThreeFinite.final_total_budget
