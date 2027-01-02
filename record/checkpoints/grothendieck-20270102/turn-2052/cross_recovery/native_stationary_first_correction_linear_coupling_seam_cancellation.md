# The first physical stationary correction has exponentially small linear-coupling term on long matched paths

**Native perturbative phase/amplitude statement, not a change of the frozen coupling.** Use the actual finite Hamiltonian-kick family F_t=C_t L0 on a fixed sufficiently small complex parameter neighborhood of zero containing the literal tau=10^-80. Keep the actual corrected vertical feedback/rate amplitude construction of TRACE765, and the actual fixed-q stationary geometry and physical first-correction coefficient F of 129ec2a0/7fb92ce8/12713e7a. Reference roots at different t are their actual continued branches. For each fixed q and proportional source clocks m_i, the genuine first physical stationary correction on a matched closure-join branch satisfies

    F(0)=0,
    |(d/dt) F(t)|_(t=0) <= C_q M exp(-c min_i m_i),           (1)
    |F(tau)| <= C_q tau² + C_q |tau| M exp(-c min_i m_i).

The constants depend on the fixed map and q. The bound is compatible with a nonzero order-tau² value at fixed literal coupling; it is not an asymptotically vanishing native scalar estimate. It identifies a cancellation of the linear-coupling local correction at long seams. No assumption of the actual b feedback being a scalar or a coboundary on the lifted map is made.

## 1. Uniform small coupling analyticity of the relative physical correction

At fixed actual bare reference root and its matched translated segment closures, continue the full ordinary target branch with t by the cyclic small nonlinear Green contraction. For uniform complex |t|<=t0 sufficiently small fixed, the local map has analytic finite Fourier coefficients and uniformly small derivative perturbation, and the bare cyclic Green inverse is bounded in the sup-over-dates norm. Thus the continued base dates stay within O(|t|) of their bare dates, uniformly in the long clock; holomorphic dependence in t follows from uniform Picard iteration. The actual extra translation stationary anchor is the corresponding seam difference on this continued target branch.

The already proved relative action/amplitude construction compares the separate translated source segment closures with this true target graph. Their relative displacements are localized in date and bounded O(u), and the actual reset graph/rate differences are bounded and localized by the finitely many seams, with the same uniform small-complex-coupling constants. The genuine expanding multiplier ratio, Hessian inverse and determinant square root have uniform bounded relative analytic norms on a smaller fixed t box, by the exact cone/relative determinant argument (or just the sufficiently small perturbation of fixed q bare matrix). The actual first coefficient F(t)=B_diff(t)+L_1^0(t) is a finite polynomial Gaussian derivative functional of these relative action/amplitude data. Therefore it is holomorphic and uniformly bounded in t on a fixed complex neighborhood, independently of the long source clocks and actual continued branch. Cauchy in t yields a uniform second-order Taylor remainder O_q(t²) on a smaller fixed neighborhood containing the literal tau. This justifies using a derivative at zero as a perturbative identity without changing the map in the final bound.

All subsequent calculations are the derivative at zero. Fixed finite interior guiding translations, if desired, do not change the bare derivative matrix or the local linear response used below, and remain within the same branch convention.

## 2. Bare stationary covariance is exponentially small at any single source date

Use the fixed adapted symplectic eigenbasis of L0 so L0=diag(lambda,lambda^-1), and write a_i=lambda^(m_i), S_i=(L0^(m_i)-I)^-1=diag(s_i,t_i) with s_i=1/(a_i-1), t_i=-a_i/(a_i-1)=-1-s_i. Consider the independent constrained translation covector coordinates u_1,...,u_(q-1), with u_q=-Σ_(i<q)u_i. At bare, the displacement of date j of source segment i under its own covector variation is linear,

    R_(i,j) u_i,        R_(i,j)=L0^j S_i J
                                  = [[0,lambda^j s_i],
                                     [-lambda^-j t_i,0]].

A post-bare kick date uses j+1 instead of j; the product of those two off-diagonal entries is unchanged. The sign of a different consistent translation orientation also cancels from the covariance below. Fixed interior guiding translations only add an affine constant to the bare date location.

The bare full constrained Hessian H_q (or radian 2pi H_q) has only stable/unstable mixed blocks in the adapted coordinate ordering, as in 17fc293a. Its inverse also has only such mixed blocks and is uniformly bounded for fixed q and proportional long source clocks by the exact bare quotient. Let M_i be the 2×2 covariance-form restriction of that inverse to the linear covector u_i (including the dependent last covector, a fixed signed sum). Then M_i has zero same-axis diagonal entries and uniformly bounded off-diagonal entry. Therefore at every date,

    || R_(i,j) M_i R_(i,j)^T || <= C_q |s_i t_i|
                                     <= C_q lambda^(-m_i).   (2)

The crucial product of a forward-growing and backward-decaying relative direction is independent of j. This covariance estimate does not assert ||R_(i,j)|| itself is exponentially small near either seam. It uses the actual mixed-signature constrained Gaussian covariance. All stationary Wick formulas below have the conventional extra factors of i and 2pi, irrelevant for the displayed absolute bounds.

## 3. Linear coupling derivative of the first physical coefficient

At t=0 the pure relative action is exactly quadratic, the positive stability relative amplitude is constant in u, and the corrected feedback b vanishes with the kick duration. Therefore F(0)=0. The genuine feedback rate at first order in the kick duration is b evaluated on the bare zero vertical graph (TRACE765 section I, b(x,0)=-i b1(x)). More generally only its common actual local zeroth-time value is needed here. At the stationary reference the separate bare segments and joined bare path have the identical chronological kick positions. Their order-t scalar feedback integrals sum the same one-step values. Changes of their vertical graphs and positions cost another order t since those graphs are zero at bare except their common bare normalized slope. Hence

    (d/dt) B_diff |_(t=0)=0.                                  (3)

For the pure prequantum action, the Hamiltonian parameter envelope at a closed marked path gives that its coupling derivative at zero is the sum of the actual kick Hamiltonian values at the bare post-linear-step dates, with the common fixed radians normalization. This follows directly by differentiating the connection action with fixed closing translation: internal endpoint contributions cancel pairwise by the Hamilton equation and the last endpoint contribution cancels with the exact marked closure transport; at zero kick duration the remaining time derivative is the kick scalar g of that bare date. The ordinary Weyl cocycle is independent of the Hamiltonian parameter. Centering at the t-dependent critical covector adds only lower-degree bare terms to this first derivative, because the bare action is quadratic. In particular the fourth u derivative relevant to the first stationary correction is a sum, over source kick dates, of fixed bounded D^4 g tensors contracted with four copies of the bare relative map R_(i,j) (plus the fixed covector restriction in the q-source variables). The sign or 2pi normalization is immaterial for the following size estimate.

At first order in t, the action-quartic contribution to the ordinary first stationary correction is a Gaussian Wick sum of that fourth derivative. Every pair contraction uses the same-date restricted covariance (2). Therefore its absolute size is bounded by

    C_q Σ_i m_i lambda^(-2 m_i).

For the positive stability amplitude, the first derivative of the logarithm of the source determinant at bare is the exact matrix determinant differential

    -(1/2) Tr[(A_i-I)^-1 (dA_i/dt)]_(t=0).

Here A_i at bare is L0^(m_i), and differentiating the actual product of derivative maps DF_t gives a sum of one-kick differential insertions DX_g at bare post-linear-step dates, transported by the surrounding powers of L0. Because S_i commutes with L0 at bare, cyclicity moves those powers together, giving at every term a factor S_i L0^(m_i), whose norm is uniformly bounded, paired with the local DX_g. Any derivative of the continued base position in DF_t at zero is multiplied by the spatial derivative of DF_0=L0, hence vanishes. The bare translated root positions are affine in their covector, so the second u derivative of this first determinant derivative is a sum of local second derivatives of DX_g, with two copies of R_(i,j) on their u inputs. Contracting against the actual bare Gaussian inverse Hessian again uses (2), and uniform fixed derivatives of g give bound

    C_q Σ_i m_i lambda^(-m_i).

The joined target normalization is independent of the relative parameter u, so its coupling derivative contributes no u-Hessian term here. The exact positive prefactor and normalization at bare have modulus and ratio uniformly bounded; their first coupling variations multiply the bare first stationary correction, which is zero. At t=0 all mixed amplitude-prime/phase-cubic terms and the phase-cubic-squared term likewise vanish to first order in t, because both the bare amplitude derivatives and the bare cubic phase derivative are zero. Thus the only first coupling contributions to L_1^0 are the amplitude-Hessian and action-quartic contributions bounded above. Together with (3), this proves (1).

The pairing argument holds in each actual continued bare segment even if it is translated at its terminal, since the translation derivative is identity. It makes no long-time nonlinear Egorov assertion: it differentiates the exact stationary coefficients at the bare coupling, where the full relative displacement response is explicitly linear, and then uses the uniform *relative* analytic continuation from section 1.

## 4. Scope

For the fixed literal tiny coupling the stated estimate leaves the order-tau² seam correction. It does not show that the full correction B_diff+L_1^0 is pointwise zero, or that its order-tau² part has an extra signed suppression beyond the already established bounded complete-sewing trace. It explains a first perturbative mechanism: the normalized stationary mixed-signature covariance connects a forward and a backward bare relative direction, and their product on each individual long source segment is exponentially small. The genuine vertical reset rate at linear coupling is additive along the common chronology and cancels. Higher nonlinear interactions can involve different seam neighborhoods and are not disposed of by this same-date bare argument.

No value of the native canonical J2 or weak common-origin Sine2 follows, and the comparison does not vary tau in the final physical problem.
