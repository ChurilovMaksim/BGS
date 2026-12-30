## Additional finite-N backward count-moment corollary (audited after principal proof)

The principal cluster inequality (1) also transfers heated count moments down by a factor two, without Sine assumptions. Write X₀,X_s for unit-window counts before/after any fixed microscopic s≤s*. For r≤N and N sufficiently large depending s*, the enlarged final window M(r)=O_{s*}(√r) has length ≤N; partition it into J≤C_{s*}√r bins of length at most one. For each configuration with Y≥r/2, the sum of small-bin counts X_j<r/(4J) is at most r/4≤Y/2. Hence Y 1_{Y≥r/2}≤2Σ_j X_j 1_{X_j≥r/(4J)}. Extend each short bin to unit length and apply stationarity; (1) gives

 P(X₀≥r) ≤ C_{s*} r^-1/2 E[X_s 1_{X_s≥c_{s*}√r}].

For r>N the left vanishes. Rounding non-integer thresholds changes only constants. For p>1/2 and R≥2, layer cake yields

 E[X₀^p 1_{X₀≥R}] ≤ C_{p,s*} E[X_s^{2p} 1_{X_s≥c'_{s*}√R}].

Indeed the boundary term R^pP(X₀≥R) is bounded by the stated right side since R^{p−1/2} X_s≤C X_s^{2p} on X_s≥c√R. The integral is bounded by C E[X_s ∫_R^{(X_s/c)^2}t^{p−3/2}dt ·1_{X_s≥c√R}]≤C E[X_s^{2p}1_{X_s≥c√R}], using p>1/2. The constants can be enlarged on bounded R and bounded dimensions. Therefore uniformly bounded heated 2p local count moments imply uniformly bounded original p moments, and uniform integrability transfers correspondingly. This conclusion applies also random initial spectra by conditioning.

In particular, under hypothetical heated weak Sine₂ at fixed s* plus heated fourth-unit-count UI, the retrospective theorem gives original weak Sine₂ and the above p=2 comparison gives original second-unit-count UI. For a fixed decaying canonical pulse φ=O((1+|x|)^−2), split into unit bins with weights a_j summable. Uniform second-moment bound gives L² norm of tail sum O(Σ_{|j|>J}a_j) by Minkowski and stationarity; the finite-bin sum has squared UI by the second-count UI. Thus full squared pulse is UI, and original weak Sine₂ implies the original canonical V_N→8/3, hence J₂→−4/3 if the already established exact canonical relation is applied. No heated fourth-count UI (or heated Sine₂) is proved for the native family here. This companion corollary is separate from the principal source, not a new unconditional pair result.
