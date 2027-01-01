import Lean

namespace Bgs.PublicationDeltasFinite

/-- Bounded, denominator-cleared arithmetic for rank-one effect with t=3/5.
    The entries a,b,c have denominator 25. -/
def a : Int := 9
def b : Int := 12
def c : Int := 16
theorem effect_projection_first_column : a*a+b*b=15*15 := by decide
theorem effect_projection_det : a*c-b*b=0 := by decide
theorem complementary_projection_det : (25-a)*(25-c)-b*b=0 := by decide

/-- Gram matrix of I−B P for the sharp example; entries denominator 25. -/
def g11 : Int := 16
def g12 : Int := -12
def g22 : Int := 25
theorem miss_gram_first_entry : 25*g11 = (25-a)*(25-a)+b*b := by decide
theorem miss_gram_trace : g11+g22=2*25-9 := by decide
theorem miss_gram_det : g11*g22-g12*g12=(25-9)*(25-9) := by decide
theorem miss_gram_discriminant :
    (g11+g22)*(g11+g22)-4*(g11*g22-g12*g12)=4*9*25-3*9*9 := by decide

/-- Denominator-cleared two-mode eigenbasis-overlap identity. -/
theorem arbitrary_basis_clock_two_mode :
    (2:Int)*(2*4)*(2*4) = 4*4*4+4*4*4 := by decide

def shift (h : List Nat) (x : Nat) := h.tail ++ [x]

theorem padded_suffix_first : (shift [0,1,1,0] 1).drop 1 = [1,0,1] := by decide
theorem padded_suffix_second : (shift [1,0,1,1] 0).drop 2 = [1,0] := by decide
theorem padded_oldest_independence :
    (shift [0,1,1,0] 1).drop 1 = (shift [1,0,1,0] 1).drop 1 := by decide

/-- Trace of S L for the two-by-two nilpotent adverse example. -/
theorem incompatible_boundary_adverse : (1:Int)*1+0*0=1 := by decide

#print axioms effect_projection_first_column
#print axioms effect_projection_det
#print axioms complementary_projection_det
#print axioms miss_gram_first_entry
#print axioms miss_gram_trace
#print axioms miss_gram_det
#print axioms miss_gram_discriminant
#print axioms arbitrary_basis_clock_two_mode
#print axioms padded_suffix_first
#print axioms padded_suffix_second
#print axioms padded_oldest_independence
#print axioms incompatible_boundary_adverse
end Bgs.PublicationDeltasFinite
