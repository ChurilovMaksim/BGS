import Lean

/-! Exact finite partial-summation certificate for the pressure tangent in the
shrinking-edge theorem. No asymptotic trace estimate or analytic action formalized. -/
namespace Bgs.NativeBandPressureAbelFinite

abbrev Step := Rat × Rat

/-- Each row carries the nonnegative weight increment and a signed mass error. -/
def mass : List Step → Rat
  | [] => 0
  | (_,x)::xs => x + mass xs

def width : List Step → Rat
  | [] => 0
  | (a,_)::xs => a + width xs

def dot (base : Rat) : List Step → Rat
  | [] => 0
  | (a,x)::xs => (base+a)*x + dot (base+a) xs

def tailPay : List Step → Rat
  | [] => 0
  | (a,x)::xs => a*(x+mass xs) + tailPay xs

def SuffixCaps (b : Rat) : List Step → Prop
  | [] => True
  | (a,x)::xs => 0 ≤ a ∧ x+mass xs ≤ b ∧ SuffixCaps b xs

theorem abel_identity (base : Rat) (l : List Step) :
    dot base l = base*mass l + tailPay l := by
  induction l generalizing base with
  | nil => simp [dot,mass,tailPay] <;> grind
  | cons u us ih =>
    rcases u with ⟨a,x⟩
    simp only [dot,mass,tailPay]
    rw [ih]
    grind

theorem suffix_budget (b : Rat) (l : List Step) (h : SuffixCaps b l) :
    tailPay l ≤ b * width l := by
  induction l with
  | nil => simp [tailPay,width]
  | cons u us ih =>
    rcases u with ⟨a,x⟩
    rcases h with ⟨ha,hx,ht⟩
    have hh := Rat.mul_le_mul_of_nonneg_left hx ha
    have hrest := ih ht
    simp only [tailPay,width]
    grind

theorem localized_pressure_test (b : Rat) (l : List Step) (h : SuffixCaps b l) :
    dot 0 l ≤ b * width l := by
  rw [abel_identity]
  have hh := suffix_budget b l h
  grind

/-- Exact split of a real signed subtotal into positive and negative variation. -/
theorem signed_halves (v j pos neg : Rat) (hv : v=pos+neg) (hj : j=pos-neg) :
    2*pos=v+j ∧ 2*neg=v-j := by grind

#print axioms abel_identity
#print axioms localized_pressure_test
#print axioms signed_halves
end Bgs.NativeBandPressureAbelFinite
