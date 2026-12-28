# Stable recovery of the microscopic common-origin law below Heisenberg time by block inertia

**Registry:** BGS-TRACE-2026. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** On the exact native tower, a single frozen short closed pulse prepares a prescribed growing block of orthonormal states. Only its full **cross**-return matrices at subsequent positive unmarked clocks up to a sublinear cutoff are read. From these finitely many matrices one constructs one positive periodic measure whose *origin-only* local law tracks the original unweighted spectrum, with a polynomial coupling error uniform over every predetermined passive unitary, including all multiplicities. This does not evaluate that law. The probe rank and clock exponents obey a strict time--rank tradeoff. Single-state fixed-degree prefix probes in [TRACE-2018](native_fixed_threshold_spectral_thinning_and_inverse_obstructions.md) do not provide these cross data.

## 1. Statement

Let \(N=41^n\), \(0<\alpha,\beta<1\), \(g=\alpha+\beta-1>0\), \(r=\lfloor N^\alpha\rfloor\), \(M=\lfloor N^\beta\rfloor\), and \(\delta=g/8\). At each dimension fix an arbitrary deterministic unitary \(U_N\) with eigenvalues \(e^{2\pi i x_i/N}\) on the length-\(N\) circle, counted with multiplicity, and a deterministic input isometry \(E:\mathbb C^r\to\mathbb C^N\). In particular \(U_N\) may be the literal zero-characteristic, fixed-\(\tau=10^{-80}\) unmarked map; no eigenbasis property or trace estimate is required. Use one draw \(Y\) of the native exactly closed pulse of [TRACE-2011, §1](native_short_closed_pulse_full_weak_spectral_law.md): for fixed \(1/2<\gamma<1\), \(K=41^{\lceil(\log N)^\gamma/\log41\rceil}\), independent high marks conditioned on exact native closure, and length \(\lceil K^{10}(\log N)^2\rceil=N^{o(1)}\). Take \(V=YE\). Inputs to the readout are just
\[
              G_m=V^*U_N^mV,\qquad 0\le m\le M,\qquad G_{-m}=G_m^*.
\]
There are \(r^2\) channel pairs per clock, **not** a single scalar probe; no clock larger than \(M\) is supplied. Allow approximate data \(\widetilde G_m\) satisfying \(\max_m\|\widetilde G_m-G_m\|_{\rm op}\le r N^{-5}\), with the negative coefficients extended by adjoints and zeroth block Hermitized. This is a sufficient absolute precision, not an optimal noise threshold.

The explicit construction below gives one nonnegative periodic measure \(\widehat\mu_N\) from these data. Write \(\xi_N=\sum_{i,k}\delta_{x_i+kN}\), \(\mu^X(B)=\mu(X+B)\), and let \(X\) be the sole common uniform origin, after freezing the pulse. For a fixed bounded interval \(J\), use the local bounded-Lipschitz discrepancy
\[
 d_J(\mu,\nu)=\sup_{\operatorname{supp}f\subset J,\ \|f\|_\infty,\,\operatorname{Lip}(f)\le1}
                         |\langle\mu-\nu,f\rangle|.
\]
On one pulse event of probability \(1-O_A(N^{-A})\) for every fixed \(A\), for all permitted data errors,
\[
       E_X\min\{1,d_J(\widehat\mu_N^X,\xi_N^X)\}\le C_J N^{-\delta}.       \tag{1}
\]
The good event does not depend on \(J\); constants and starting dimension can depend on fixed exponents and \(J\), not on the deterministic passive spectrum or input isometry. Under any cross-dimension coupling, almost surely (1) holds eventually on the tower, for all fixed compact intervals. Thus **the original local laws converge weakly to a specified law (in particular Sine-two) if and only if the translated reconstructed measures do**, including on subsequences. The same data recover the *integer counts* of any fixed finite list of microscopic intervals exactly outside an origin fraction \(O(N^{-\delta})\), using their own filters below, not by rounding integrals of \(\widehat\mu_N\). The equivalence does not assert local TV convergence of continuous measures to atomic ones, a global atomwise matching, canonical unbounded pair-moment convergence, or any result at the critical equality \(\alpha+\beta=1\).

## 2. Simultaneous near-isometry of the pulse on all moderately occupied local clusters

Let \(a=1-\beta\), \(D=N^{a+\delta}\), \(Q=\lfloor N^{a+2\delta}\rfloor\); then \(D=o(N)\) and \(Q=o(r)\). Fix a deterministic eigenbasis of \(U_N\) and use these coordinates for rows of \(V\). Set \(W=(N/r)^{1/2}V\). For every circular center \(y\), let \(I_y=\{i:|x_i-y|_{N}\le D\}\), with \( |\cdot|_{N}\) the shortest unfolded circular distance. Except on a pulse event of probability \(O_A(N^{-A})\), simultaneously for **all** \(y\) with \(|I_y|\le Q\),
\[
      \|W_{I_y}W_{I_y}^*-I_{|I_y|}\|_{\rm op}\le 1/2.                    \tag{2}
\]
Only \(4N+1\) different sets need be considered: membership changes at the at most \(2N\) endpoints or on their complementary intervals, also with ties. The empty set is harmless.

Here is a proof uniform in each fixed deterministic set \(I\) of size \(1\le q\le Q\). For Haar \(Y\) and a fixed unit vector on those \(q\) coordinates, its quadratic form under \(W_IW_I^*\) has the distribution \((S_r/r)/(S_N/N)\), where \(S_j\) is the sum of the first \(j\) independent unit exponentials (normalize a complex Gaussian column). The dependence of the two sums is immaterial. The elementary Chernoff bound \(\Pr(|S_j/j-1|>u)\le 2e^{-c j u^2}\), \(0<u<1/2\), follows from \(Ee^{tS_j}=(1-t)^{-j}\) using \(t=\pm u/2\) and the quadratic bound for \(-\log(1-t)-t\). Thus the ratio differs from one by more than \(t\le 1/2\) with probability at most \(4e^{-c'rt^2}\) (control each sum at \(t/4\)). Cover the real \(2q\)-dimensional unit sphere by a \(1/4\)-net of at most \(9^{2q}\) points, by the disjoint radius-\(1/8\) ball volume bound on a maximal separated set. For Hermitian \(B=W_IW_I^*-I_q\), the quadratic-form error incurred by approximating a norm-maximizing unit vector is at most \(2(1/4)\|B\|\). Hence
\[
        \Pr_{\rm Haar}(\|B\|>2t)\le 4\cdot9^{2q}e^{-c'rt^2}.
\]
Take \(t=N^{-\delta}\). Since \(r t^2/Q\asymp N^{g-4\delta}\to\infty\), this probability is smaller than every inverse polynomial. Deterministically \(\|B\|\le 1+N/r\); for each fixed integer \(k\ge1\),
\[
     E_{\rm Haar}\operatorname{Tr} B^{2k}\le q(2t)^{2k}+O_{k,A}(N^{-A}).
\]
Replace Haar by the true closed pulse here, **not** in the net tail probability. From TRACE-2011 §1 the native degree-\(j\) balanced tensor differs in operator norm from the Haar one by \(O_{j,L}(N^{-L})\) at each fixed \(j,L\). Every entry of \(B\) is a sum of \(r\) products of one such matrix element and its conjugate, in deterministic row/input bases, with factor \(N/r\), minus a Kronecker delta. Expansion at degree \(2k\) has total absolute coefficient size at most \(q^{2k}(1+N)^{2k}\), a polynomial for fixed \(k\). Thus the trace-moment estimate transfers with arbitrarily small polynomial error. Since \(\operatorname{Tr}B^{2k}\ge\|B\|^{2k}\), fixed \(k\) sufficiently large depending on \(A,\delta\), followed by the finite union bound, proves (2). No exponentially large union is taken under the finite native pulse and no growing-degree tensor estimate is assumed.

## 3. A signed band-limited filter measures the interior inertia

Choose a fixed integer \(s\ge2\) so large that
\[
         1-\alpha+2a-(2s-2)\delta<-2.
\]
Let \(l=1+\lfloor (M-1)/s\rfloor\) and
\[
 K(z)=\left|l^{-1}\sum_{j=0}^{l-1}e^{2\pi i jz/N}\right|^{2s},\qquad
 F_d(z)=N^2\,[\cos(2\pi z/N)-\cos(2\pi d/N)]K(z).
\]
The Laurent polynomial \(F_d(z)=\sum_{|m|\le M} c_m e^{2\pi i mz/N}\) has degree at most \(s(l-1)+1\le M\), real, even values and \(\sum|c_m|\le2N^2\): the normalized squared geometric sum has nonnegative Fourier coefficients summing to one, as does its \(s\)-th power. Define the Hermitian matrix and count
\[
 H_{y,d}= (N/r)\sum_{|m|\le M} c_m e^{-2\pi i m y/N}\widetilde G_m,
 \qquad h_{y,d}=\#\{\lambda(H_{y,d})>N^{-1}\}.                        \tag{3}
\]
With exact input it is \(H^0=W^*\operatorname{diag}(F_d(x_i-y))W\); in general \(\|H-H^0\|\le 2N^{-2}\). Take for the reconstructed measure \(\ell=N^{-\delta},\ d=\ell/2,\ \eta=N^{-2\delta}\). The argument also allows any fixed positive \(d\) in place of \(\ell/2\), using the same \(\eta\). With \(n_y(t)=\#\{i: |x_i-y|_N<t\}\), for every large \(N\),
\[
   h_{y,d}\le n_y(d)\quad(\text{all }y),\qquad
   n_y(d-\eta)\le h_{y,d}\quad(\text{all }y\text{ satisfying (2) with } |I_y|\le Q). \tag{4}
\]
For the upper bound, \(F_d\le0\) outside the target arc and the exact compression is nonpositive on the kernel of its at most \(n_y(d)\) positive rows. The tiny input error cannot lift any additional eigenvalue above \(N^{-1}\).

For the lower bound write \(H^0=H_{\rm loc}+H_{\rm far}\) according to \(I_y\). Uniformly for \(|z|_N>D\), \(K(z)\le (C_s N^a/|z|_N)^{2s}\) by the geometric-sum formula, \(l\asymp N^\beta\), and \(\sin(\pi |z|_N/N)\ge2|z|_N/N\). Also \(N^2|\cos(2\pi z/N)-\cos(2\pi d/N)|\le C(|z|_N+d)^2\). Using \(\|W\|^2=N/r\) therefore gives
\[
      \|H_{\rm far}\|\le C_s N^{1-\alpha+2a-(2s-2)\delta}=O_s(N^{-2}).
\]
Inside \(|z|_N<d-\eta\), \(K(z)\ge1/2\) eventually: all \(l\) phases deviate by \(O(l d/N)=o(1)\) at the fixed power \(s\). The cosine difference is \(2\sin(\pi(d+|z|_N)/N)\sin(\pi(d-|z|_N)/N)\), so \(F_d(z)\ge c d\eta\). By (2), \(L=W_{I_y}^*(W_{I_y}W_{I_y}^*)^{-1}\) is a right inverse with norm at most \(\sqrt2\). Apply \(L\) to the coordinate subspace supported on those interior labels. For \(v=L u\) in its image,
\[
          v^*H_{\rm loc}v\ge c d\eta\,\|u\|^2\ge (c d\eta/2)\|v\|^2 .
\]
This subspace has dimension \(n_y(d-\eta)\). Since \(d\eta\gg N^{-1}\) (in the shrinking case \(3\delta<1\)), tail and measurement errors leave its quotient strictly above the threshold. The min--max principle proves the lower bound, including arbitrary degeneracies. Without the positive detection threshold spurious positives due to tiny errors on a nullspace are not excluded.

## 4. A single reconstructed period and a quantitative common-origin comparison

On the entire circle put \(d\widehat\mu_N(y)=h_{y,\ell/2}\,dy/\ell\), and extend periodically. Eigenvalues of a continuous Hermitian trigonometric polynomial are continuous, so this is a well-defined Borel density. No grid registration or further random draw is needed. By the upper bound in (4), it is dominated as a measure by the box-smoothed true spectrum \(d\bar\xi(y)=n_y(\ell/2)dy/\ell\). In particular its total mass in one period is at most \(N\), and its common-origin local laws are tight.

Choose \(R\) with \(J\subset[-R,R]\). The fraction of origins having more than \(Q\) original labels within distance \(D+R\) is at most \(2(D+R)/Q=O_R(N^{-\delta})\) by exact common-origin first intensity one. All \(y\in X+J\) at the remaining origins satisfy (4) on the good pulse event. There the local mass deficit \((\bar\xi-\widehat\mu_N)(X+J)\) is bounded by the integral of \([n_y(d)-n_y(d-\eta)]/\ell\) over that interval. Averaged over *all* origins this nonnegative majorant has mean \(2|J|\eta/\ell\), again by first intensity. The error of box smoothing on any Lipschitz tester in (1) is bounded by \(\ell\,\xi_N^X(J+[-1,1])\), whose origin mean is \(O_J(\ell)\). Truncation at one on exceptional origins proves (1), with cost \(O_J(N^{-\delta}+\eta/\ell+\ell)\). For each fixed-width interval with \(d>0\), the endpoint strips hit a label on at most an \(O(\eta)\) fraction of origins. Then (4) gives exact count outside the same \(O(N^{-\delta})\) exceptional fraction, and a finite union handles any fixed finite list. First Borel--Cantelli on \(N=41^n\), together with (1) on an exhaustion of compact intervals, gives the claimed almost-sure common-origin coupling in vague topology. Tightness uses only each measure's first intensity bound. This transfer need not close an *unbounded* signed pair statistic because the first-intensity truncation deliberately discards potentially dense rare origins.

### Subpower-clock consequence without a growing-order design assumption

There even exist dimension schedules, independent of the passive unitary and prescribed input frame, with \(M_N\to\infty\), \(M_N=N^{o(1)}\), \(r_N/N\to0\), and \(M_Nr_N=N^{1+o(1)}\), for which the same single-pulse, origin-only local-law recovery holds almost surely. For example, on stage \(j\ge2\) take \(\beta_j=1/j\), \(\alpha_j=1-1/(2j)\), so \(r_N\asymp N/\sqrt{M_N}\). Choose deterministic increasing stage start dimensions \(N_j\) on the tower so that for **every** subsequent dimension at these fixed exponents the failure bound from (2) is at most \(N^{-2}\), the deterministic error (1) on \([-j,j]\) is at most \(1/j\), and \(N^{1/j}\ge j^2\). Such uniform starts exist by the proved estimates, independently of spectra. Use stage \(j\) on \([N_j,N_{j+1})\), with its own fixed filter power. Then \(j(N)\to\infty\), the stated scalings hold and Borel--Cantelli applies. This is an existence/diagonal schedule, **not** a prescribed logarithmic cutoff or a uniform theorem for arbitrary varying exponents. The pulse itself continues to require only its established fixed-degree balances.

## 5. A deterministic time--channel obstruction and prior scope

Choose \(N=rL=41^n\) with both factors tending to infinity through powers of 41. On \(r\) blocks of size \(L\), cyclically shift each block with one wrap phase \(e^{2\pi i b_j/r}\), and observe the first coordinate in each block. The phases produce unfolded simple spectra \(r k+b_j\), \(0\le k<L,\ 0\le j<r\), if \(b_j\) are distinct modulo \(r\). Both choices \(b_j=j\) and \(b_j=j/2\) have the identical **entire** block record \(G_0=I_r\), \(G_m=0\) at \(0<|m|<L\), for the same isometry. But the first unit-interval common-origin void probability is zero; the second is \((r-1)/(2r)\), contributed by one gap of length \((r+1)/2\) per period \(r\). Unitary conjugation realizes this ambiguity for any *given* deterministic input isometry. Thus no unconditional all-unitary all-fixed-probe inversion exists even at \(M=N/r-1\). This adversary can depend on the probe: it is **not** an impossibility theorem at or below the critical product for a separately fixed passive unitary and independent random native pulse.

Multichannel harmonic inversion below Heisenberg time is not a new idea: compare Main, Weibert, Mandelshtam and Wunner, *Phys. Rev. E* **60** (1999), 1639--1642, [doi:10.1103/PhysRevE.60.1639](https://doi.org/10.1103/PhysRevE.60.1639); filtered stochastic interval counts also have established precedents, e.g. Di Napoli, Polizzi and Saad, *Numer. Linear Algebra Appl.* **23** (2016), 674--692, [doi:10.1002/nla.2048](https://doi.org/10.1002/nla.2048). These are context, not inputs to the proof. The result here supplies a uniform point-process coupling, including clustered spectra, an explicit robust signed-inertia filter and a finite-support native ensemble with just fixed-degree moment inputs. Neither historical priority of those general ideas nor a solution of deterministic BGS is claimed. In particular zeros in sub-Heisenberg *scalar power traces* cannot be substituted for comparison of the matrix-valued nonlinear inertia statistics.
