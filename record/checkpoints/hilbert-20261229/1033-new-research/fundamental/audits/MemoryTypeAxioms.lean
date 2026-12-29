import Lean
/-! Finite gap excess algebra and its interval-spectral endpoint. -/
namespace Bgs.MemorySpectralTypeFinite

def size : List Rat → Rat | [] => 0 | _::s => 1+size s
def tot : List Rat → Rat | [] => 0 | x::s => x+tot s
def excess (c : Rat) : List Rat → Rat
 | [] => 0
 | x::s => (if c<x then x-c else 0)+excess c s

theorem allLarge (c : Rat) (s : List Rat) (h : ∀ x∈s,c<x) :
 excess c s=tot s-c*size s := by
 induction s with
 | nil => simp [excess,tot,size] <;> grind
 | cons x s ih =>
   have hx : c<x := h x (by simp)
   have hs := ih (fun y hy => h y (by simp [hy]))
   simp only [excess,tot,size,if_pos hx,hs]; grind

theorem allSmall (c : Rat) (s : List Rat) (h : ∀ x∈s,x≤c) :
 excess c s=0 := by
 induction s with
 | nil => rfl
 | cons x s ih =>
   have hx : ¬c<x := by have := h x (by simp);grind
   have hs := ih (fun y hy => h y (by simp [hy]))
   simp [excess,hx,hs] <;> grind

theorem upperGap (c : Rat) (s : List Rat) (h : ∀ x∈s, c<x) (hn : tot s=1) :
 excess c s=1-c*size s := by rw [allLarge c s h,hn]

end Bgs.MemorySpectralTypeFinite
#print axioms Bgs.MemorySpectralTypeFinite.allLarge
#print axioms Bgs.MemorySpectralTypeFinite.allSmall
#print axioms Bgs.MemorySpectralTypeFinite.upperGap
