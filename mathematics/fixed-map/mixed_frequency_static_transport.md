# Mixed trace frequencies: reduce joinings to static transport

**BGS-TRACE-397 (scoped).**

Use the hypotheses and convention of the [joint-origin realization theorem](coherent_joint_origin_realization.md): \(P\) is any stationary intensity-one process law with no second-moment requirement; \(k_{j,N}\ne0,\ k_{j,N}/N\to\kappa_j\) on a stabilized exact-relation subsequence; \(H\subset\mathbb T^J\) is its origin torus. Put \(K=\overline{\{e(t\boldsymbol\kappa):t\in\mathbb R\}}\subset H\). Let \(A(\eta)=(A_{\kappa_1}(\eta),\ldots,A_{\kappa_J}(\eta))\) be the vector of first-order Fourier–Bohr amplitudes (invariant density at zero) and \(\nu=A_*P\). The unmarked origin convention is \(\tau_t\) moving points by \(-t\), hence \(A(\tau_t\eta)=\overline{e(t\boldsymbol\kappa)}\odot A(\eta)\) in \(L^1\) for every \(t\), where \(\odot\) is coordinate multiplication.

**Static classification.** The attainable complex normalized trace vectors at all these possibly different frequencies are exactly
\[
  \boxed{\quad \mathcal C=
   \left\{\left(\int a_jz_j\,d\gamma(a,z)\right)_{j=1}^J:
           \gamma\in\Pi(\nu,m_H)\right\}. \quad}                         \tag{1}
\]
Here \(\Pi\) is the class of **all** couplings with the indicated marginals, not merely dynamically invariant ones. Thus every real support direction \(w\) requires only the ordinary transport maximum of \(\operatorname{Re}\sum_j w_ja_jz_j\); (1) does not assume these objectives separate coordinatewise.

*Proof.* Every attainable joining projects to a coupling by the preceding theorem. Conversely, given \(\gamma\), average it over \(s\in K\) under \((a,z)\mapsto(\bar s\odot a,s\odot z)\). The marginals do not change: Haar \(H\) is \(K\)-invariant, and \(\nu\) is \(K\)-invariant by stationarity of \(P\), amplitude equivariance and density of the one-parameter subgroup (rotations act continuously on the *finite amplitude space*). Every product \(a_jz_j\) is unchanged pointwise. Write the averaged coupling as \(\nu(da)L_a(dz)\) by standard Borel disintegration, and lift it to \(Q(d\eta,dz)=P(d\eta)L_{A(\eta)}(dz)\). For each fixed \(s=e(t\boldsymbol\kappa)\), uniqueness of disintegration gives \(L_{\bar s\odot a}=s_*L_a\) for \(\nu\)-almost every \(a\). Together with \(A(\tau_t\eta)=\bar s\odot A(\eta)\) this says that \(Q\) is invariant under \((\eta,z)\mapsto(\tau_t\eta,s\odot z)\). This is a law identity for each \(t\); no common pointwise choice of conditional kernels at uncountably many \(t\), nor an action of all \(K\) on the original point space, is needed. The joint realization theorem now gives (1). The coupling space is weakly compact with its fixed marginals; its coordinate functionals are continuous by clipping in \(a\) and the uniform integrable tail \(\int_{\|a\|>R}\|a\|\,d\nu\to0\). Thus every support maximum is attained and the body is compact convex.

**Ergodic formula.** If \(P\) is ergodic, the \(K\)-orbit class of \(A\) is invariant, so \(\nu\) is Haar on one orbit \(a^0\odot\bar K\) in \(\mathbb C^J\). This remains meaningful with some zero coordinates. Then
\[
 \mathcal C=
 \left\{\left(a_j^0\int_H r_j\,d\sigma(r)\right)_j:\ 
      \sigma\in\mathcal P(H),\quad \pi_*\sigma=m_{H/K}\right\},
       \qquad \pi:H\to H/K.                                              \tag{2}
\]
To see necessity, represent \(a=a^0\odot\bar s\) by lifting along its Haar orbital parametrization \(s\in K\) (use conditional Haar fibers if the stabilizer is nontrivial). Then \(r=\bar s\odot z\) has Haar projection to \(H/K\), and gives the same products. Conversely draw \(r\sim\sigma\), \(s\sim m_K\) independently, \(a=a^0\odot\bar s\), \(z=s\odot r\). This gives both required marginals. In direction \(w\) the sharp support is therefore
\[
   \int_{H/K}\max_{s\in K}\operatorname{Re}\sum_j w_j a^0_j r_js_j
                    \,dm_{H/K}([r]).
\]
The integrand is independent of the coset representative; near-maximizers can be chosen measurably using a Borel section and a countable dense subset of \(K\). If the \(\kappa_j\)'s are rationally independent, \(K=H=\mathbb T^J\); the body for an ergodic target is the **full polydisk** \(|c_j|\le |a_j^0|\). Independent optimization can fail for harmonically related frequencies.

**Sharp two-harmonic example.** Suppose \(k_{2,N}=2k_{1,N}\), \(\kappa_1\ne0\), and \(a_1^0a_2^0\ne0\) in an ergodic target. Now \(K=H=\{(s,s^2):|s|=1\}\). For \(u=c_1/a_1^0,\ v=c_2/a_2^0\), (2) is exactly
\[
       |u|\le1,\qquad |v-u^2|\le1-|u|^2.                                 \tag{3}
\]
Necessity follows for moments \(u=\mathbb ES,\ v=\mathbb E S^2,\ |S|=1\) by \(|\mathbb E(S-u)^2|\le\mathbb E|S-u|^2\). When \(|u|<1\), take the two endpoints of any chord through \(u\) with probabilities giving mean \(u\). For chord direction \(e^{i\theta}\), its centered second moment is \(e^{2i\theta}(1-|u|^2)\); varying the chord and mixing measures with common mean fills the whole disk. If \(|u|=1\), \(S=u\) almost surely. For an explicit simple target, take a uniformly shifted period-seven motif whose seven phases in the period are turns \(0,1/18,7/18,13/18,2/18,8/18,14/18\). Its two equilateral triples vanish at both first harmonics, giving \(a_1^0=a_2^0=1/7\) at \(\kappa=1/7,2/7\). The candidate \((1/7,-1/7)\) satisfies the *raw* two-moment disk and the separate height ceilings but violates (3) after normalization by the target amplitudes. The conventional unscaled two-moment inequality is classical; its exact target-normalized profile here is the consequence.

**All integer harmonics and missing channels.** More generally let \(k_{j,N}=n_j\ell_N\) for distinct nonzero integers \(n_j\), \(\ell_N/N\to\kappa\ne0\), and set \(d=\max_j|n_j|\). This includes \(n_j=j,\ 1\le j\le d\). Here \(H=K=\{(s^{n_j})_j:|s|=1\}\), whether or not the integers have a common factor. For an ergodic target the exact feasibility test is a **finite Toeplitz positive-semidefinite completion**:
\[
 c_j=a_j^0m_{n_j},\qquad m_0=1,\quad m_{-l}=\overline{m_l},\qquad
                  T=(m_{s-r})_{r,s=0}^d\succeq0.                       \tag{4}
\]
Moments corresponding to gaps are free subject to this single completion. If \(a_j^0=0\), the observation requires \(c_j=0\) but imposes no value on \(m_{n_j}\); an opposite visible harmonic may still determine its conjugate. No quotient by zero is taken.

Indeed (2) says \(m_l=\int s^l\,d\omega(s)\) for one probability measure on the circle, giving the Gram matrix (4). Conversely, use any PSD completion and realize its entries by Gram vectors \(v_0,\ldots,v_d\) in a space of dimension \(\operatorname{rank}T\), with inner product antilinear in the first argument. Toeplitz equality \(\langle v_{r+1},v_{s+1}\rangle=\langle v_r,v_s\rangle\) shows that \(\sum_{r<d}\alpha_rv_r\mapsto\sum_{r<d}\alpha_rv_{r+1}\) is well defined and isometric between its two spans (a zero-norm combination is sent to another). It is onto the second span. Extend it to a unitary \(W\) by matching orthogonal complements of equal dimension. For \(0\le l\le d\), \(W^lv_0=v_l\); the spectral theorem therefore represents \(m_l=\langle v_0,W^lv_0\rangle\) by nonnegative weights \(\|P_\zeta v_0\|^2\) of total mass one on at most \(\operatorname{rank}T\le d+1\) circle points. This proves sufficiency without any infinite Toeplitz-matrix hypothesis. For the image parametrized by powers \(s^{n_j}\), probabilities on that image lift to the circle by a Borel section; the constructed \(\omega\) pushes forward directly.

For a concrete missing-channel control use the simple period-five motif at turns \(0,1/3,2/3,1/4,3/4\) in its period. Its first three Fourier–Bohr constants in that phase convention are \(a^0=(0,-2/5,3/5)\). Its own trace vector admits \(m_2=m_3=1\). These force \(s^2=s^3=1\) almost surely in any representing measure, hence \(m_1=1\), even though its *raw* first observed amplitude is zero. Filling the unseen normalized \(m_1\) arbitrarily with zero gives the principal minor on indices \(0,2,3\) equal to \(-1\), instead of the valid all-ones completion. The truncated trigonometric moment theorem underlying (4) is classical; its exact use here is the scaled target-specific simultaneous attainability statement.

**Scope for BGS.** These are sharp inverse and obstruction statements for the space of *all finite spectra that can be chosen* with a specified stationary weak limit. They do not prove a single new time-uniform estimate or a new trace revival for the actual fixed quantum propagator. In particular Sine₂ has atomless centered diffraction, hence \(A_\kappa=0\) for \(\kappa\ne0\), and by ergodicity \(D=1\) at zero. Consequently (1) gives **only the already-known vanishing of individual linear-time normalized traces** for that target. The substantive new information here concerns the mixed-frequency feasible bodies of targets with visible coherent order, and what can or cannot follow from local convergence alone. Applying it to a marked fixed-map observable would require an appropriate marked limit and independently verified data; arbitrary constructed spectra are not substitutes.
