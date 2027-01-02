import Std
namespace Bgs.CompleteAffineIntensityFinite

-- Elementary additive-table identities. The actual field automorphism and
-- full-rank hyperplane argument are the written proof.
theorem additive_from_mixed_differences {α β : Type} (C : α → β → Int)
    (x₀ : α) (j₀ : β)
    (h : ∀ x j, C x j - C x j₀ - C x₀ j + C x₀ j₀ = 0) :
    ∃ (u : α → Int) (v : β → Int), ∀ x j, C x j=u x+v j := by
  refine ⟨fun x => C x j₀, fun j => C x₀ j-C x₀ j₀, ?_⟩
  intro x j
  change C x j = C x j₀ + (C x₀ j - C x₀ j₀)
  have := h x j
  omega

theorem additive_mixed_differences {α β : Type} (u : α → Int) (v : β → Int)
    (x y : α) (i j : β) :
    (u x+v i)-(u x+v j)-(u y+v i)+(u y+v j)=0 := by omega

theorem additive_zero_omitted_row_col {α β : Type} (u : α → Int) (v : β → Int)
    (x₀ : α) (j₀ : β) (hr : ∀ j, u x₀+v j=0)
    (hc : ∀ x, u x+v j₀=0) (x : α) (j : β) : u x+v j=0 := by
  have h1 := hr j
  have h2 := hc x
  have h3 := hr j₀
  omega

theorem bilinear_contrast (f₁ f₂ a₁ a₂ : Int) :
    f₁*a₁-f₁*a₂-f₂*a₁+f₂*a₂=(f₁-f₂)*(a₁-a₂) := by grind

end Bgs.CompleteAffineIntensityFinite
