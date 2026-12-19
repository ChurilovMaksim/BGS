# Exact positivity ceiling for long-blank projectors at the four upper arithmetic clocks

Registered scope: **BGS-TRACE-946**.

Concrete obstruction for the literal fixed-\(\tau\) BGS operator: even a positive-definite selector supported on the ALL-ORIGIN saturated long-blank region along one fixed bare displacement orbit, or an arbitrary positive semidefinite pair projector with that support, has too little constant-mode weight to extract a subquadratic trace bound at the upper recurrence clocks by existing positive comparisons. No fictitious integer-pulse quantum contraction, no assumption of a bare spectral law. It does NOT rule out other masks, signed cancellations on the complementary torsion labels, or a method exploiting smaller tested mass than O(1) after normalization.

## 1. Actual compatible root labels and the N-torsion subgroup

Use actual conjugacy labels \(G_m=\mathrm{Fix}(L^m)\) with actual fixed map \(F_\tau\), \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), \(\lambda=3+2\sqrt2\); true action/parity and \(\tau=10^{-80}\) are not changed. For \(N=41^n\), \(L^5=I+41B\) exactly with \(B=\begin{pmatrix}82&-116\\-58&82\end{pmatrix}\), as follows from \((3+2\sqrt2)^5=3363+2378\sqrt2\). Iterating the elementary 41-adic binomial congruence gives
\[
 L^{5\cdot41^{n-1}}\equiv I\pmod{41^n}.
\]
Thus at each of the four clocks \(m=j\cdot5\cdot41^{n-1}\), \(j=11,12,13,14\), the actual finite winding group contains \(H_N=(N^{-1}\mathbb Z^2)/\mathbb Z^2\), of order \(N^2\). These clocks lie strictly inside the canonical interval \([5N/4,7N/4]\), with positive fixed weights. Exact order of L modulo N is not needed. Their possible O(N²) individual contributions cannot be discarded in \(N^{-2}\sum_m w(m/N)\) using cardinality four alone.

For a bare v, let its centered lifts along the entire cyclic orbit be \(x_t\in[-1/2,1/2)^2\); a blank of \(\ell\) edges means \(x_{t+1}=Lx_t\) exactly on those consecutive edges. Set
\[
 T_N=2\lceil\log_\lambda(4N)\rceil.
\]
If there are at least \(T_N\) consecutive blank edges, use both bounded endpoints to control stable/unstable components of the middle lift. With basis \(e_u=(-\sqrt2,1),e_s=(\sqrt2,1)\), each endpoint component has absolute value at most \((1+1/\sqrt2)/4<1/2\), hence the middle sup norm is \(\le2\lambda^{-\lceil\log_\lambda(4N)\rceil}<1/N\). Some centered lifts may meet half-grid ties, but the center bound is strict and does not rely on any sign convention at the endpoints. Every \(L^j h\) for \(0\ne h\in H_N\) is a nonzero N-grid point, whose centered norm is at least \(1/N\), by unimodularity. Thus if \(E_N\) is the union of 0 with all labels having a blank of length \(T_N\) ANYWHERE (or any more restrictive verified long-blank mask), then
\[
 E_N\cap H_N=\{0\}.
\]
Saturation over origins of ONE bare displacement orbit (\(v\mapsto L^jv\)) and signs does not change this. Independent rerooting of only the y shore would replace v by \(L^j(x+v)-x\); this is a different mask, not claimed here. This exclusion is exact for native displacement labels, not a bare-quantum dynamical comparison.

## 2. Positive-definite filter ceiling, even for an all-origin union

On \(G_m\) normalize finite Fourier coefficients by \(\widehat f(\chi)=|G_m|^{-1}\sum_v f(v)\overline{\chi(v)}\). Let \(f\) be any positive-definite displacement weight, so \(\widehat f(\chi)\) are real nonnegative, with \(f(0)=1\) and support in \(E_N\). Positive-definiteness applies to the actual rooted winding autocorrelation by the exact compatible Bloch identity
\[
 \sum_v f(v)C_m(v)=\sum_{\chi\in\widehat G_m}\widehat f(\chi)
      |\widehat \beta_{\rm unnorm}(\chi)|^2
 \ \ge\ \widehat f(1)|\mathrm{Tr}\,U_N^m|^2
\]
(up to harmless conjugate Fourier convention; both are nonnegative). This is the native exact trace of the literal U. Subgroup orthogonality instead gives
\[
 1=\sum_{h\in H_N} f(h)=N^2\sum_{\chi:\chi|_{H_N}=1}\widehat f(\chi)
 \quad\Longrightarrow\quad
 \widehat f(1)\le N^{-2}.
\]
Thus even a bounded O(1) tested mass for a perfectly controlled positive long-blank selector cannot by this coefficient extraction certify \(o(N^2)\); its coefficient of the true zero fibre is at most that scale. This specifically rules out the tempting plan of taking a large union over origins along each fixed displacement orbit to improve its trivial coefficient while retaining positive-definiteness and no nonzero N-torsion labels. A sum of positive tests remains within the same ceiling after its diagonal normalization, and a Boolean union need not be positive definite.

Quantitative soft version: for any positive-definite f with \(f(0)=1\),
\[
 N^2\widehat f(1) \le 1+\sum_{0\ne h\in H_N}f(h)
 \le1+\sum_{0\ne h\in H_N}|f(h)|.
\]
To reach \(\widehat f(1)\gtrsim N^{-2+\epsilon}\) demands \(\gtrsim N^\epsilon\) mass on the nonzero N-torsion subgroup, not a small tail of the long-blank selector. These labels are outside its trusted projected blank family even at the literal kick. Short phase-space tents may have such mass, so this does not refute them—rather, their torsion contribution must be controlled by a different signed mechanism. Signed traces might also be controlled despite a small positive coefficient by genuinely stronger estimates on the tested mass; no impossibility claim is made for that.

## 3. No translation symmetry needed for the PSD-pair variant

Let \(P\) be any PSD matrix indexed by rooted physical labels \(x,y\in G_m\) with \(P_{xy}=0\) whenever \(y-x\in H_N\setminus\{0\}\). In particular this holds if its offdiagonal support lies in the same pairwise saturated long-blank mask on the fixed difference \(y-x\), without any requirement that P itself be translation invariant. Partition the labels into \(|G_m|/N^2\) cosets of \(H_N\) and let \(1_C\) denote a coset indicator. Inside a coset \(\langle1_C,P1_C\rangle=\sum_{x\in C}P_{xx}\), because only diagonal remains. Thus
\[
 \Big\langle \frac{1}{\sqrt{|G_m|}},\,P\,\frac{1}{\sqrt{|G_m|}}\Big\rangle
  =|G_m|^{-1}\Big\|\sum_C P^{1/2}1_C\Big\|^2
 \le N^{-2}\,\mathrm{Tr}P .
\]
Equivalently if \(P\succeq c\,11^*\), the uniform zero-fibre extraction coefficient \(c\) is at most \(\mathrm{Tr}P/(|G_m|N^2)\). With the natural unit average diagonal normalization this is again at most \(N^{-2}\). This holds for an orthogonal projector, a positive smooth mask kernel, and any combination of such projectors respecting the stated offdiagonal zeros. It is not a bound for unrestricted projectors or an estimate of the actual signed complement.

Thus the exact compatible-fibre/per-origin projector idea must either keep significant nonzero torsion mass, lose positivity, or find a new signed pressure estimate beyond the known long-blank support. The geometric statement rests only on exact displacement lattice and the signed extraction only on actual W6/Bloch identity; neither is an inference from the \(\tau=0\) model.

## 4. Signed version with only the trivial all-character cap, and soft labels

Even a self-adjoint SIGNED weight f on the exact revival G_m that vanishes on \(H_N\setminus\{0\}\) and has \(f(0)=1\) obeys \(\sum_{\chi|H_N=1}\widehat f(\chi)=N^{-2}\). If \(c=\widehat f(1)>N^{-2}\), then its total negative Fourier mass \(B_-=\sum_{\widehat f<0}|\widehat f|\) is at least \(c-N^{-2}\) (apply the sum to this annihilator subgroup; positive other coefficients cannot help). In the extraction
\[
 c|\mathrm{Tr}U^m|^2
 \le \sum_v f(v)C_m(v)+\sum_{\widehat f(\chi)<0}
       |\widehat f(\chi)|\,|\widehat\beta_{\rm unnorm}(\chi)|^2,
\]
bounding the uncontrolled negative terms only by the exact ALL-character cap \(|\widehat\beta_{\rm unnorm}(\chi)|\le N\) pays budget \(N^2B_-/c\ge N^2-1/c\). For \(c\gg N^{-2}\), this permitted error budget alone stays order N². No lower bound is asserted on the ACTUAL negative sum, only failure of this extraction strategy with the crude cap. A signed cancellation of those nontrivial fibres could escape it.

## 5. All macroscopic clocks for regular ambient extensions

There is a useful version without the exact-revival hypothesis if the mask has a controlled torus extension. Suppose f is positive definite on \(G_m\), \(f(0)=1\), and is the restriction of a \(C^\alpha\) ambient torus function \(f_{\rm ext}\) whose support lies in the ANY-origin bare blank set (defined by the real L trajectory/centered lifts, not by an artificial wrap for nonperiodic points). The same middle-lift proof shows that \(f_{\rm ext}(h)=0\) for every \(0\ne h\in (N^{-1}\mathbb Z^2)/\mathbb Z^2\), regardless whether h is m-periodic, since every \(L^j h\) remains on the nonzero N-grid. Ambient support can also be replaced by just these sampled zeros.

For general m, the lattice \(A^{-1}\mathbb Z^2\), \(A=L^m-I\), has a basis \(A^{-1}L^{\lfloor m/2\rfloor}\) with diameter \(O(\lambda^{-m/2})\); integer unimodularity leaves the lattice unchanged and both adapted eigenvalues of this basis are \(O(\lambda^{-m/2})\). Thus choose an actual \(s_h\in G_m\) within \(C\lambda^{-m/2}\) of each N-grid h, distinct for large macroscopic m, and write \(S=\{s_h\}\) of size \(N^2\). For \(h\ne h'\), the corresponding f-value differs from \(f_{\rm ext}(h-h')=0\) by at most \(C[f_{\rm ext}]_\alpha\lambda^{-\alpha m/2}\). Exact positive-definite restriction now gives
\[
 N^4\widehat f(1)\le \sum_{\chi}\widehat f(\chi)
      \left|\sum_{s\in S}\chi(s)\right|^2
 =\sum_{s,t\in S} f(s-t)
 \le N^2+C N^4 [f_{\rm ext}]_\alpha\lambda^{-\alpha m/2}.
\]
Thus \(\widehat f(1)\le N^{-2}+C[f_{\rm ext}]_\alpha\lambda^{-\alpha m/2}\) at ALL macroscopic clocks. Any local smooth test admitting subexponential Hölder norm in m and vanishing on those ambient rational labels still has the same ceiling. A mask defined only on \(G_m\), or whose complexity reaches the true balanced period scale exponentially, need not have this extension or error bound. In particular do not infer regularity of an arbitrary all-origin Boolean mask near its seam. For an exact upper revival clock §2 requires NO extension or smoothness at all.
## 6. Optional independent pair-reroot version at a longer blank threshold

This is a distinct support mask from §§1–5, and allows all independent relative origins on the second shore. Work at the same four upper revival clocks with \(H_N\subset G_m\). Declare an ordered pair \((x,y)\) allowed if for some \(j\bmod m\) the displacement \(v_j=L^j y-x\) has a bare blank of length \(R\) somewhere along its own orbit. Take \(R>(4+\epsilon)\log_\lambda N\) for the bounded-diagonal result below, or \(R>(6+\epsilon)\log_\lambda N\) for trace normalization only, with \(R=O(\log N)\). Include diagonal pairs arbitrarily; independent rerooting can accept actual rotations, which need counting rather than the pointwise torsion exclusion.

For \(0\ne h\in H_N,\ y=x+h,\ j=0\) eligibility is impossible by §1. For fixed \(j\ne0\), \(v_j=(L^j-I)x+L^j h\) is uniform as x ranges \(G_m\) over a coset of the image of \(L^j-I\). Set \(g=\gcd(j,m)\le m/2\) and \(B=(L^m-I)(L^g-I)^{-1}=\sum_{\ell=0}^{m/g-1}L^{\ell g}\). The image is exactly \(\mathrm{Fix}(B)\): inclusion follows from factoring \(L^j-I\) through \(L^g-I\), and equality from kernel \(G_g\) (Bézout with invertible L) plus the determinant-cardinality identity. This lattice image has centered cell diameter \(O(\lambda^{-(m-g)/2})=O(\lambda^{-m/4})\): use basis \(B^{-1} L^{\lfloor(m-g)/2\rfloor}\), since B expands unstable by \(\asymp\lambda^{m-g}\) and stable by \(\asymp1\). Arbitrary coset offsets and a fixed prescribed origin of the blank do not affect its count (L preserves the image, and transforms the offset).

A prescribed R-edge blank puts its initial bare displacement in a fixed stable-width torus strip of unstable width \(O(\lambda^{-R})\), from propagating the bounded final centered lift. The exact coset count is at most \(C(\lambda^{-R}+\lambda^{-m/4})\) as fraction of x: cover the strip by lattice cells and enlarge its fixed-length boundary by their diameter. Thus union over m relative reroots and m blank origins gives fraction \(\le C m^2\lambda^{-R}\) for each fixed nonzero h, uniformly. In particular within all H-cosets the number of ordered allowed offdiagonal edges is at most \(C |G_m| N^2 m^2\lambda^{-R}\). This includes any exceptional rotations; no claim that every individual torsion pair is excluded.

For a PSD pair matrix P with this fixed support, write \(D=|G_m|\), e the unit constant vector. If \(\sup_x P_{xx}\le C_0\) (e.g. actual orthogonal projector), use the same coset Cauchy as §3 and \(|P_{xy}|\le C_0\) to obtain
\[
  \langle e,Pe\rangle \le N^{-2}\bigl(\mathrm{Tr}P+C C_0 D N^2 m^2\lambda^{-R}\bigr).
\]
Thus any \(P\succeq c\,11^*\) with bounded diagonals and unit average diagonal at most has \(c\le(1+o(1))N^{-2}\) when \(R>(4+\epsilon)\log_\lambda N\). If only \(\mathrm{Tr}P\) is normalized, remove the set of x incident to any such allowed H-edge: its fraction \(\eta\le C N^2 m^2\lambda^{-R}\), regardless P. On the good indices the same-coset Gram vectors are orthogonal; on the bad indices apply ordinary Cauchy. The triangle inequality for \(P^{1/2}\) then gives
\[
 \langle e,Pe\rangle^{1/2}
 \le N^{-1}\sqrt{\mathrm{Tr}P}+\sqrt{\eta\,\mathrm{Tr}P}.
\]
For \(R>(6+\epsilon)\log_\lambda N\) this gives \(c\le(1+o(1))N^{-2}\mathrm{Tr}P/D\). Thus the positivity extraction obstruction also survives sufficiently long *independent* reroot masks at the upper clocks, but by a separate counting argument and with these longer thresholds. It does NOT identify the actual natural phase-space or q-only mask with this bare support, nor a bound for an arbitrary signed/short-mask extraction.

## 7. Sharp coset sparsity and a simplex obstruction to H-annihilator-only negative correction

At the minimal stated blank length \(T_N=2\lceil\log_\lambda(4N)\rceil\), EACH fixed-origin blank condition admits at most ONE label in any H-coset: its middle centered lift is within \(1/(2N)\) in norm, so two accepted labels in one coset would differ there by a centered N-grid vector of norm \(<1/N\), forcing equality. Thus the fixed-displacement all-origin union E has support size \(s_D\le m\) in each coset \(D\ne H\) (a separate sign family can cost factor two). This is independent of the longer-window volume estimate and is only for \(v\mapsto L^jv\), not independent rerooting of one shore.

Let h=|H|=N². Suppose signed self-adjoint f is supported on E, \(f(0)=1\), and its negative Fourier coefficients are ALL confined to \(H^\perp\). This holds in particular if \(g=f+\kappa 1_H\) is PD for any \(\kappa\ge0\), including the proposed uniform-negative-budget repair. For \(\psi\in\widehat H\), form the partial transform along a coset:
\[
 f_\psi(x)=h^{-1}\sum_{u\in H} f(x+u)\bar\psi(u)
          =\sum_{\chi|_H=\psi}\widehat f(\chi)\chi(x).
\]
For \(\psi\ne1\) these coefficients are nonnegative by assumption and their sum is \(f_\psi(0)=1/h\), since \(f|_H=\delta_0\). Thus \(|f_\psi(x)|\le1/h\) with NO dependence on \(\kappa\). Denote \(A_D=f_1(x)\), the coset mean. Cauchy over the \(s_D\) supported h labels and finite Parseval give
\[
 |A_D|^2
 \le (s_D/h)\bigl(|A_D|^2+\sum_{\psi\ne1}|f_\psi(x)|^2\bigr)
 \le (s_D/h)(|A_D|^2+(h-1)/h^2).
\]
Hence \(|A_D|\le\sqrt{s_D(h-1)/(h^2(h-s_D))}\le C\sqrt m/N^2\), and
\[
 |\widehat f(1)|\le 1/|G_m|+C\sqrt m/N^2=O(N^{-3/2})
\]
on the upper clocks. This is stronger than a Gram estimate that uses \(\|v_x\|^2=1+\kappa\): in the PSD repair formulation the centered frame in a coset pairs only against \(v_x\) minus its own H-mean, whose norm squared is \(1-1/h\), independent of \(\kappa\). In particular merely spreading negative mass uniformly on \(H^\perp\) cannot even produce a CUE-scale extraction coefficient \(a/N\) under this minimal all-origin blank support. It may still allow a weaker subquadratic extraction if near N^{-3/2} is achievable and the actual tested mass is O(1).

For explicit spill to the nontrivial H blocks let \(B_\psi=\sum_{\chi|_H=\psi,\ \widehat f(\chi)<0}|\widehat f(\chi)|\). Then \(|f_\psi(x)|\le h^{-1}+2B_\psi\), and the same exact proof yields
\[
 |A_D|\le
 \sqrt{\frac{s_D}{h-s_D}}
   \left(\frac{\sqrt{h-1}}h+
         2\Big(\sum_{\psi\ne1}B_\psi^2\Big)^{1/2}\right).
\]
With \(s_D\le m=O(N)\), reaching \(c=\widehat f(1)\gtrsim1/N\) requires \(\ell^2\) negative spill over the nontrivial H blocks of order at least \(N^{-1/2}\). This is not a bound for the actual weighted negative energy. In fact exact Bloch orthogonality also gives the average of \(|\widehat\beta_{\rm unnorm}|^2\) on EACH character restriction coset \( \{\chi:\chi|_H=\psi\}\) as \(\sum_{h\in H}C_m(h)\overline{\psi(h)}=1+O(e^{-c_\tau m/\log N})\), uniformly \(\psi\): use actual diagonal mass and the proven positive absolute affinity of every nonzero torsion displacement (no long blank implies at least \(c m/\log N\) nonzero carries, polynomially many H labels). So a suitably controlled negative allocation across nontrivial blocks is a real separate possibility, not refuted by this support-only inequality.
