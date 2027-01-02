import Std
namespace BGS.CentralHingeWaveFinite

def h (k z : Int) : Int := max 0 (z-k+1)
theorem lower_diff (k z : Int) : h k z-h k (z-1)=if k≤z then 1 else 0 := by
 simp only [h];split <;> omega
theorem lower_second_diff (k z : Int) :
 h k z-2*h k (z-1)+h k (z-2)=if z=k then 1 else 0 := by
 simp only [h];split <;> omega

theorem reflected_center (t e r : Int) : r+(2*t+e-r)-(2*t+e-1)=1 := by omega
theorem literal_threshold_parities (m t : Nat) :
 ((m+2*t+(if m%2=0 then 1 else 0)-1)%2)=0 := by
 split <;> omega

def sigma (f : Nat→Int) : Nat→Int
 | 0 => 0
 | k+1 => sigma f k+f k

/-- Finite Abel identity, retaining both real endpoint terms before taking a limit. -/
theorem finite_sbp (a b : Nat→Int) (n : Nat) :
 sigma (fun i => a i*(b i-b (i+1))) (n+1)
 = a 0*b 0+sigma (fun i => (a (i+1)-a i)*b (i+1)) n - a n*b (n+1) := by
 induction n with
 | zero => simp [sigma];grind
 | succ n ih =>
   rw [sigma,ih]
   change _=a 0*b 0+(sigma (fun i => (a (i+1)-a i)*b (i+1)) n+(a (n+1)-a n)*b (n+1))-a (n+1)*b (n+2)
   grind

/-- A single pair of underlying calendar impulses contributes only on the indicated anti-diagonal
 after both forward differences on the data. -/
theorem two_signed_impulses (x y k a b : Int) :
 (h k (x+y)*a*b-h k (x+y-1)*a*b-h k (x+y-1)*a*b+h k (x+y-2)*a*b)
 =if x+y=k then a*b else 0 := by
 have hs := lower_second_diff k (x+y)
 split <;> rename_i hh
 · simp [hh] at hs;grind
 · simp [hh] at hs;grind

def herm (x y : Int×Int) := x.1*y.1+x.2*y.2
def imag (x y : Int×Int) := x.2*y.1-x.1*y.2
theorem reflection_pair_real (x y : Int×Int) :
 herm x y=herm y x ∧ imag x y+imag y x=0 := by simp only [herm,imag];grind
theorem negative_reflection_witness : herm (2,1) (-3,-2)+herm (-3,-2) (2,1)<0 := by decide
theorem not_a_norm : herm (2,1) (-3,-2)≠herm (2,1) (2,1) := by decide

/-- Given lower central, next and tail terms in units of A²/1000, both symbols retain slack. -/
theorem even_center_tail_certificate (center adjacent next tail total : Int)
 (hc : 920 ≤ center) (ha : -1 ≤ adjacent) (hn : -501 ≤ next) (ht : -150 ≤ tail)
 (hT : total=center+adjacent+next+tail) : 260<total := by omega
theorem odd_center_tail_certificate (center adjacent next tail total : Int)
 (hc : 1839 ≤ center) (ha : -1 ≤ adjacent) (hn : -501 ≤ next) (ht : -150 ≤ tail)
 (hT : total=center+adjacent+next+tail) : 1180<total := by omega

theorem geometric_tail_slack : 800*(100 : Nat)^3<15*165*(582^2-100^2) := by decide +kernel
theorem true_original_placement_e0 :
 25*26*(165:Nat)^2*100^5*10000>16*100^3*584^5 := by decide +kernel
theorem true_original_placement_e1 :
 25*118*(165:Nat)^2*100^6*10000>16*100^3*584^6 := by decide +kernel
theorem small_frequency_cosine_budget : (96:Nat)*6*100^2<100*(6*100^2-48^2) := by decide +kernel
theorem large_frequency_face_budget :
 8*(100:Nat)^4<4*520^2*73*11 := by decide +kernel

#print axioms lower_diff
#print axioms lower_second_diff
#print axioms reflected_center
#print axioms literal_threshold_parities
#print axioms finite_sbp
#print axioms two_signed_impulses
#print axioms reflection_pair_real
#print axioms negative_reflection_witness
#print axioms not_a_norm
#print axioms even_center_tail_certificate
#print axioms odd_center_tail_certificate
#print axioms geometric_tail_slack
#print axioms true_original_placement_e0
#print axioms true_original_placement_e1
#print axioms small_frequency_cosine_budget
#print axioms large_frequency_face_budget
end BGS.CentralHingeWaveFinite
