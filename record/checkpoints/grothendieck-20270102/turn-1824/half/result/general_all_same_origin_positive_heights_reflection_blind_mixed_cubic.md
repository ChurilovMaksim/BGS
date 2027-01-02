# The entire same-origin positive Poisson height family is reflection-blind, but the real mixed cubic is not
Companion to cc9760c4 and 3d34a210. There are two stationary intensity-one periodic spectral processes (and deterministic realizing spectra on the odd tower N=41^n) with identical joint positive Poisson laws at **every** fixed finite list of heights under the same common origin, including all height derivatives and positive entropy values, yet opposite nonzero real first conjugate mixed p=2 residual at a sufficiently large fixed microscopic height. This is a general information obstruction, not a native BGS counterexample and not a claim that either process has Sine's entire positive field law.

## 1. Reflection changes only the real Herglotz part's sign
For any circle spectrum and its reflection θ_j↦−θ_j, compare common origins α and −α. With the maintained cot normalization,
    Z_ref(w;−α)=−Z_orig(−w;α).
At w=is/2, by real conjugation Z_orig(−w)=bar Z_orig(w), so X_ref=−X_orig and Y_ref=Y_orig. This holds simultaneously at every s>0 and for each height derivative of Y. Thus all scalar observables built solely from these same-origin positive fields, including entropy and dissipation, are identical in the two laws. It does not imply equality of joint positive fields at separately prescribed non-reflected angular shifts.

The pointwise p=2 integrand (1) of 71870cbd has real part X(|Z|²+1)−(2/s)∂_s X and imaginary part Y(|Z|²−1−2/s²)+(2/s)∂_sY. Hence reflection negates its real part and preserves its imaginary part, also on any paired cutoff event chosen only from positive fields and/or |X|.

## 2. Explicit stationary pattern with nonzero real mixed residual
Use period three in the intensity-one unfolded coordinate, with labels y=(0,1/2,3/2), repeated every 3. Its three base eigenangles are 0,π/3,π. Their power traces are
    p_1=e^{iπ/3}, p_2=(3+i√3)/2,
    p_-1² p_2=−i√3.
For a period repeated L times on the length-N circle, N=3L, the normalized trace at clock m is zero unless L divides m; at m=nL it equals c_n=p_n/3. In the exact conjugate mixed whole-origin formula of fixed_map_resolvent_frontier.md, its cubic part consequently is
    C(s)=Σ_(a,b≥1) c_-a c_-b c_(a+b) exp[−2s(a+b)/3].
Here the factor 2 in the exponent is exactly the q=e^-2s/N convention of that formula (the first mixed term uses one upper w=is/2, one lower −is/2; the balanced total of the two analytic positive powers yields q^(a+b)). Thus its leading term a=b=1 is −i√3/27 exp(−4s/3). The remaining a+b≥3 terms have absolute bound Σ_(n≥3)(n−1)e^(-2sn/3)=O(e^-2s) as s→∞, since |c_n|≤1. For sufficiently large fixed s the imaginary part of C is strictly negative. The real mixed residual is −8 Im C(s), strictly positive, by the maintained exact relation E_2=8i[L+C−1/(4s²)]. The reflected pattern has exactly the opposite value.

Equivalently this computation holds directly for the infinite stationary periodic point process of intensity one after common uniform center of a period; its height-s analytic Fourier series is the same normalized base trace series. All fields are bounded on fixed off-real compacts because the pattern is finite periodic with bounded count discrepancy.

## 3. Odd tower realization and cutoff
To realize on N=41^n, concatenate floor(N/3) full balanced periods and fill the remaining at most two unfolded units with unit-density labels. The resulting total label count is exactly N and cumulative discrepancy from area stays uniformly bounded; common-origin local convergence gives the stationary periodic pattern. On every fixed positive-height compact the complex cot fields converge in distribution as well: for far contributions subtract the uniform density, integrate by parts using the bounded cumulative discrepancy and the O(distance^-2) cot-kernel derivative tail. This tail is O(1/R) in a radius-R truncation, uniformly in N once N≫R. The uniform bounded fields and derivatives from cc9760c4 then give convergence of the cubic expectations and make every high-probability origin cutoff harmless. The reflected sequence is obtained by exact label reflection, preserving the positive-field law and changing the real mixed sign exactly at each N. Optional balanced small generic label perturbations can keep simple/projectively independent spectra and all limit conclusions.

Thus even the full scalar law of the same-origin family {Y_s:s>0}, and not just its finitely many entropy pins, does not identify the orientation-odd signed mixed information for arbitrary stationary intensity-one spectra. This is an explicit distinction between positivity/height evolution and the real Hilbert-phase component of the mixed loop; it is not an assertion that all positive Sine laws can be matched by these two patterns.
