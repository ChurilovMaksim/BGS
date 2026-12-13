# Optional stronger form: every fixed affine rational correspondence

This extends (P1)–(P5) of the [translated-packet proof](physical_native_translated_packet_independence.md); use its definitions and notation.
All constants below are for the literal fixed map.

## A1. Two arbitrary finite torus covers

Let B,C be fixed full-rank integer 2-by-2 matrices. In (P1) one can
replace the two arguments \(x+\eta,x\) by
\(Bx+\eta,Cx+\zeta\), uniformly for all shifts if \(B\ne C\),
and for \(\eta-\zeta\) on compact sets avoiding 0 if \(B=C\).
The right side remains the product of means times the integral of
the test. The uniformity over all clocks and fixed-size Lipschitz
functions is unchanged.

By the argument in §3 of the translated proof, the defects of the first
centered field after pullback are supported on the annihilators of
\[
                 B^{-1}E_\sigma(Bx+\eta),\qquad \sigma\in\{+,-\},
\]
where \(E_+\) is the stable line of \(\Psi\), and \(E_-\) that of
\(\Psi^{-1}\). To see the pullback assertion even for a cover, let
\(V_{B,\eta} f(x)=f(Bx+\eta)\), an isometry. On a base multiplier
\(V_{B,\eta}^*M_aV_{B,\eta}\) is multiplication by the average of a
over the finite inverse fibre. On Fourier modes, a multiplier in output
frequency k pulls back through \(V_{B,\eta}\) to the same multiplier
evaluated at \(B^t k\) in input frequency. Thus the lifted measure
averages over the inverse fibre and sends directions by \(B^t\).
These two identities suffice on the dense algebra of base times
direction functions. They persist for shifts converging to a limit,
by uniform continuity of the averaged base functions. Weak nullity
also persists, by strong continuity of the adjoint family on fixed
test functions. The base marginal remains absolutely continuous.

Suppose two of the displayed tangent fields, one from each cover,
agree on a set of positive area. The Lipschitz flow-box and analytic
contact argument of §2 works in a common local graph chart at an
accumulation point. Indeed at a tangency both directions admit such
a chart, and one may use countably many charts covering the coincidence
set. The agreement extends along a whole lifted leaf: parametrize its
global analytic graph in its own adapted coordinates, and evaluate
the defining graph equation of the other global lifted leaf on that
parametrization. The resulting real analytic function vanishes on an
arc, hence everywhere. The projected pullback leaf is dense: on lifts
the conjugacy \(B^{-1}J(Bx+\eta)\) differs from the identity by a
bounded displacement and is lattice-equivariant. It sends this leaf to a
full line of irrational slope, since B is rational and invertible and
the original stable line is irrational. Thus the two fields agree
globally.

Let \(\ell_\pm=(1,\pm\sqrt2)/\sqrt3\) and
\(\phi_\pm(x)=\ell_\pm x+v_\pm(x)\) be the two discounted coordinates.
Each is constant on its lifted stable leaves. The common lifted leaf
above stays within bounded distance of the kernel directions of both
\(\ell_\sigma B\) and \(\ell_\rho C\) in the sense that those linear
forms are bounded along the leaf. The leaf is unbounded, so the two
forms are proportional. Consequently for some nonzero real c
\[
   \ell_\sigma B=c\ell_\rho C,\qquad
   v_\sigma(Bx+\eta)=c v_\rho(Cx+\zeta)+\text{constant}.           \tag{A1}
\]
Indeed the difference is periodic and constant on a dense projected leaf.
The nonzero Fourier support of each \(v_\pm\) generates the entire
integer lattice by §2. Pullback by each cover is injective on the
frequency lattice, so (A1) forces \(B^t\mathbb Z^2=C^t\mathbb Z^2\).
Thus \(D=BC^{-1}\) is integral unimodular. Put
\(h=\eta-D\zeta\), and change to the surjective variable \(y=Cx+\zeta\).
It remains to show that
\[
  \ell_\sigma D=c\ell_\rho,\qquad
  v_\sigma(Dy+h)=c v_\rho(y)+\text{constant}                         \tag{A2}
\]
forces \(D=I,h=0\).

## A2. Guarding the two orientations and the literal kick phase

Use the notation of §2 and set \(w_+=v_+,\ w_-=\lambda v_-\).
With error in sup norm ≤\(10^9\tau^2\), their linearizations are
\[
  w_+=\tau\sum_{j\ge0}\lambda^{-j}\ell_+X(S^j x),\qquad
  w_-=-\tau\sum_{j\ge0}\lambda^{-j}\ell_- X(S^{-j-1}x).
\]
Both centered norms lie strictly between \(3\tau\) and \(6\tau\).
Indeed the two coefficients of a at \(\pm7 e_1\) equal \(9/20\),
and the total absolute sum of the others is ≤0.28 by §2 of the
[physical convention](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md).
The squared norm of the principal pair in \(\ell_\pm X\) is
\(2\cdot49(2/3)(9/20)^2=13.23\). No later term reaches those output
frequencies (transformed for the reverse case by \(S^{-t}\)), by the
input strip \(|k_2|\le1\). The squared norm of the other input
coefficients is ≤\((9\cdot0.28)^2\), hence the full norm is below
\(\sqrt{20}\). The geometric upper bound is
\((5/4)\sqrt{20}\,\tau+10^9\tau^2<6\tau\).
The linearizations have zero mean, so subtracting the mean does not
increase the indicated error in \(L^2\).

For either sign write \(k_+=e_1,\ k_-=S^{-t}e_1\) and
\(c_0=\sqrt{2/3}\). At frequencies \(k_\sigma,2k_\sigma\) the two
coefficients of \(w_\sigma/\tau\) are, to error ≤\(10^9\tau\),
\[
              c_0(-1/200-i/20),\qquad -c_0/200.
\]
These are the j=0 terms, using \(\widehat a(2e_1)=-i/400\) from
the sine term. Define for these two modes
\(J_\sigma=\Re[\widehat w_\sigma(2k_\sigma)
                  \overline{\widehat w_\sigma(k_\sigma)}^{\,2}]/\tau^3\).
Then \(J_\sigma>0\): the leading value is
\(99c_0^3/8000000\), and the error is ≤\(3\cdot10^9\tau\)
by telescoping factors of modulus below one. This real quantity is
unchanged by shifts or reversing both frequencies and is negated by
changing the sign of the function.

If \(\sigma=\rho\), (A2) forces \(|c|=1\) by the centered norms.
Irrationality of the direction forces \(D=cI\). Negative c contradicts
\(J_\sigma>0\); positive c gives only \(h=0\) by Fourier spanning.

Otherwise invert (A2) if necessary to take
\(\sigma=-,\rho=+\). The matrix equation gives
\[
 D=\begin{pmatrix}a&-2b\\ b&-a\end{pmatrix},\qquad
 c=a-b\sqrt2,\quad a,b\in\mathbb Z,\quad a^2-2b^2=\pm1.
\]
The centered norms give \(1/2<|d|<2\) for \(d=\lambda c\).
Its conjugate has absolute value \(1/|d|\) and d is an integral
quadratic unit. As \(|d|+1/|d|<5/2<2\sqrt2\), the integer coefficient
of \(\sqrt2\) must vanish. Hence \(d=\pm1\), and with
\(C_0=\operatorname{diag}(1,-1)\) we have \(D=d C_0 S^{-1}\).
Now \(D^{-t}e_1=d S^{-t}e_1\); for \(d=-1\) the equation
\(w_-(Dy+h)=d w_+(y)+\text{constant}\) would give
\(J_-=-J_+\), again impossible.

Finally suppose \(d=1\), and put \(b'=S^{-1}h\).
Compare Fourier coefficients at \(k=e_1,e_2,S^t e_1\) of
\(w_-(Dy+h)=w_+(y)+\text{constant}\). Their frequencies before the
affine substitution on the left are
\(D^{-t}k=S^{-t}C_0 k\).
At the first label, both leading coefficients divided by τ are
\(c_0(-1/200-i/20)\). At the second, the left one before the shift
is \(i e^{i\alpha}/(200\sqrt3)\) and the right one is
\(i e^{-i\alpha}/(200\sqrt3)\). At the third, both coefficients are
the first one divided by λ: the unique term is j=1, with j=0 and
all j≥2 absent by the input strip. The shift factors are respectively
\(e(b'_1),e(-b'_2),e(3b'_1-4b'_2)\), where \(e(x)=e^{2\pi ix}\).
Each leading coefficient has modulus above \(1/1000\).
Thus these three factors must lie within \(2\cdot10^{12}\tau\)
of \(1,e^{-2i\alpha},1\), respectively. This forces
\(|e^{-8i\alpha}-1|\le16\cdot10^{12}\tau\), impossible since
[FM-001 §1](fixed_model_symmetry_theorem.md) gives
\(e^{i\alpha}=(-3+4i)/5\), for which the distance is above one.
This finishes the geometric exclusion in (A2), hence A1 by (P5).

## A3. Direct form on the signed rooted populations

With B,C as in A1 define \(\nu_\eta\) as the normalized Haar
measure on the coset \(\{(x,y):Bx-Cy=\eta\}\). Retain the hypotheses
of (P3). Uniformly in all \(\eta\) if \(B\ne C\), and uniformly on
compact sets off zero otherwise,
\[
 \frac1N\!\sum_{x,y}\beta_m(x)\overline{\beta_{m'}(y)}
 G(x,y)K_N(Bx-Cy-\eta)
 =\widehat K(0)z_m\overline{z_{m'}}\int G\,d\nu_\eta+o(1).
\]
Indeed the same convolution identity uses centers \(Bx-w-\eta\)
and \(Cy-w\). The exact periodization identity
\[
      K_N(Bx-u)=\sum_{z:Bz=u} (K\circ B)_N(x-z)
\]
follows by decomposing the integer lattice mod \(B\mathbb Z^2\).
The new window has integral \(\widehat K(0)/|\det B|\). Apply F1 (and its [Schwartz extension, §X7](physical_native_raw_displaced_saddle.md))
to the resulting fields on each inverse fibre and average over w.
The two inverses may be parametrized globally by setting
\(w=D_*t,\ D_*=|\det B\det C|\). Their arguments run through
\(D_* B^{-1}t+B^{-1}\eta+b\) and \(D_* C^{-1}t+c\),
where b,c run over the respective kernels, with a fixed lift of η.
These are affine integer covers. When \(B\ne C\) their matrices are
different; when \(B=C\) and η stays away from zero their differences
stay uniformly away from zero after accounting for the finite kernels.
A1 therefore gives the stated answer. The normalized branch average
is exactly the Haar coset integral, by invariance under the kernel of
the defining homomorphism. The passage to smooth marks and Schwartz
windows is the same as in §4 of the translated proof (fixed nonsingular
linear substitutions preserve Schwartz bounds).

For \(B=C,\eta=0\) the matching inverse branches instead give the
additional term
\[
 \frac{\widehat K(0)}{|\det B|}
 \left(\int A_m\overline{A_{m'}}-z_m\overline{z_{m'}}\right)
        \int G(x,x)\,dx
\]
by [the coincident two-clock local law F4](physical_native_raw_quantum_local_fields.md)
or directly by F3 on those branches. This case is separate from the
uniform off-zero statement.
