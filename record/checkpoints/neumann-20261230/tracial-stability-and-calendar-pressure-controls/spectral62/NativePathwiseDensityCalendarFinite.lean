import Lean

/-! Bounded probability and clock algebra only. The invariant sigma-field, infinite
circular Dyson flow, analytic Herglotz limit and sine law are not asserted in Lean. -/
namespace Bgs.PathwiseDensityCalendar

theorem same_readout_forces_density {Ω S A : Type} (mass : Ω → Nat)
    (terminal : Ω → S) (readout : S → A) (early late : Ω → A)
    (h0 : ∀ w, 0<mass w → readout (terminal w)=early w)
    (hs : ∀ w, 0<mass w → readout (terminal w)=late w) :
    ∀ w, 0<mass w → early w=late w := by
  intro w hw
  exact (h0 w hw).symm.trans (hs w hw)

theorem history_stable_law {Ω S A : Type} (weight historyMask : Ω → Nat)
    (final : Ω → S) (readout : S → A) (i j : Ω → A)
    (hi : ∀ w, 0<weight w → readout (final w)=i w)
    (hj : ∀ w, 0<weight w → readout (final w)=j w)
    (w : Ω) (h : 0<weight w*historyMask w) : i w=j w := by
  apply same_readout_forces_density weight final readout i j hi hj
  by_cases hw : weight w=0
  · simp [hw] at h
  · omega

def wt : List (Int × Int) → Int
 | [] => 0
 | (w,_)::xs => w+wt xs
def val : List (Int × Int) → Int
 | [] => 0
 | (w,v)::xs => w*v+val xs
def err (i : Int) : List (Int × Int) → Int
 | [] => 0
 | (w,v)::xs => w*(max (v-i) (i-v))+err i xs

/-- Jensen contraction of a finite nonnegative kernel about one and the same
latent mark; valid for every row length, no independence of the mark assumed. -/
theorem finite_mark_kernel (i : Int) (xs : List (Int × Int))
    (h : ∀ a ∈ xs, 0≤a.1) :
    val xs - i*wt xs ≤ err i xs ∧ i*wt xs-val xs≤err i xs := by
  induction xs with
  | nil => simp [wt,val,err]
  | cons a xs ih =>
    obtain ⟨w,v⟩ := a
    have hw : 0≤w := h (w,v) (by simp)
    have ht := ih (fun a ha => h a (List.mem_cons_of_mem _ ha))
    have h1 := Int.mul_le_mul_of_nonneg_left (show v-i≤max (v-i) (i-v) by omega) hw
    have h2 := Int.mul_le_mul_of_nonneg_left (show i-v≤max (v-i) (i-v) by omega) hw
    simp only [val,wt,err]; grind

theorem finite_kernel_mix (i : Int) (xs : List (Int × Int))
    (h : ∀ a ∈ xs, 0≤a.1) :
    max (val xs-i*wt xs) (i*wt xs-val xs)≤err i xs := by
  have hh:=finite_mark_kernel i xs h
  omega

theorem fixed_mass_tail_transfer (mean observed cap err : Nat)
    (hc : cap≤observed) (h : mean≤cap+err) : mean-observed≤err := by omega

theorem disjoint_density_budget (positive vacuum total : Nat)
    (hp : positive=total) (h : positive+vacuum≤total) : vacuum=0 := by omega

theorem short_early_pair_budget (bad near beginning L K : Nat)
    (h : bad≤near+beginning) (h1 : near≤2*K*L) (h2 : beginning≤2*K*L) :
    bad≤4*K*L := by grind

theorem pair_mean_square_budget (total bad good edge eps M : Nat)
    (h : total≤bad*M+good*eps) (hb : bad≤edge) :
    total≤edge*M+good*eps := by
  exact Nat.le_trans h (Nat.add_le_add_right (Nat.mul_le_mul_right M hb) _)

theorem time_translation_preserves_clock_separation (M a b : Int) :
    (M+b)-(M+a)=b-a := by omega

theorem random_shared_density_covariance (p q a b : Int) :
    (p+q)*(p*a^2+q*b^2)-(p*a+q*b)^2=p*q*(a-b)^2 := by grind

theorem conditional_product_centering (meanX meanY obsX obsY : Int) :
    (obsX-meanX)*(obsY-meanY)
     =obsX*obsY-meanX*obsY-meanY*obsX+meanX*meanY := by grind

#print axioms same_readout_forces_density
#print axioms history_stable_law
#print axioms finite_mark_kernel
#print axioms finite_kernel_mix
#print axioms fixed_mass_tail_transfer
#print axioms disjoint_density_budget
#print axioms short_early_pair_budget
#print axioms pair_mean_square_budget
#print axioms time_translation_preserves_clock_separation
#print axioms random_shared_density_covariance
#print axioms conditional_product_centering
end Bgs.PathwiseDensityCalendar
