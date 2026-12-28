# The dominant periodic onsite pattern preserves a true fair-color return at level 33

**Finite physical theorem.** For the original zero-character $U_N=e^{iN10^{-80}A_N}M_N$, at the literal $N=41^{33}$, the full two-position probability of the flat absolute-secular-slope bit satisfies
\[
 P\{A_N(X)=A_N(X+H)=1\}>.3184,\qquad H=41^5/5,\qquad X\sim\mathrm{Unif}[0,N).
\]
The same test of the unit Sine$_2$ field is $<.290$. In fact the bound holds simultaneously with $H$ replaced by every integer multiple of $H$; for any nonzero multiple the same reference upper bound applies. Nothing is averaged over native parameters or phase classes. This extends the fixed lag beyond level 32; it is **not** an infinite fixed-coupling obstruction. We do not obtain this result by inserting a total transport bound to the *bare* clock. Instead we keep most of the true nonzero onsite offsets and build a different periodic comparison spectrum from them.

## 1. Transport to a coarse-pattern multiset

Set $p=41$, $T=5p^{32}$, $D=p/5$, so $DT=N$. Use the actual common-seam matching in `native_n33_independent_geometric_sign.md` (TRACE-834 independent verification, Part I and Part II.1; the weaker companion TRACE-1600 §3 records its two-leg costs to the *bare* spectrum). Label the bare $j$th tooth by $Dj$ in a single choice of phase origin; its rank is
\[
 d_j=8\sum_{a=0}^{32}{\bf1}_{p^a\mid j}+{\bf1}_{j=0},\qquad j\bmod T.
\]
Let $z_i$ be the unwrapped shifts of the literal two-dominant-rail onsite matrix $B_{\rm d}$ within the individual bare blocks, in **unfolded** units. The same-seam physical comparison supplies $x_i=Dj(i)+\alpha_i+\beta_i\bmod N$, where
\[
 \|\beta\|_{1,N^{-1}}<.01614,\qquad
 \|\alpha-z\|_{2,N^{-1}}^2<.00366,\qquad \|\alpha\|_{2,N^{-1}}<.233 .                       \tag{1}
\]
This last comparison, within the full onsite block with ordered eigenvalues, is essential; $\alpha$ is the *regular onsite* shift, not the dominant one. Thus the mean cost from the true native phases to $Dj(i)+z_i$ is $<.01614+\sqrt{.00366}<.076638$. It also follows that $\|z\|_{2,N^{-1}}<.294$.

Define a full template $P$ of $N$ labels as follows. In each of the fifteen ordinary primitive residue classes and the one old residue class of $j\bmod41$, move four labels at each tooth by $+b,+b,-b,-b$, $b=(D/(2\pi))\,.45\sqrt{D\kappa}<.4$, where $\kappa=(N10^{-80})^2T<.056467$. Keep every other label at its original tooth, including *all* labels on the four Bessel, the singular and the 20 empty residue classes. The supplied coarse classification may use a unit rescaling of $j\bmod41$; this does not change periodicity and all matched labels retain the original common gauge. Every rank is at least eight, so the template is defined even on the deepest teeth.

We spell out the entire movement from the dominant spectrum to $P$. The independently registered rank and Fourier-block identities are in `physical_native_41_n33_common_diagonal_certificate.md` §C and `native_n33_independent_geometric_sign.md` Part II.1.

* In the 15 ordinary classes and in the old class off its five deepest teeth, the dominant spectrum is **already** the prescribed fixed pair of pairs. Each of the 20 empty classes costs zero. We charge no generic untreated nonzero $b$ here.
* The four Bessel classes have at most two nonzero labels per cell, of magnitude at most $.8|\cos\theta|$ unfolded. The actual conditional mean of $|\cos\theta|$ in each class is $<.707109$ by the nonzero high-strip grid variance $1/2$ and the exceptional zero-frequency fraction $\le p^{-13}$ in the cited proof. This does not assume sampled independent angles; it holds on the native source classes. Their **total**, normalized by $N=DT$, is bounded by $8(.8)(.707109)/(Dp)<.013461$.
* The dominant singular branch has at most two nonzero tags in one mod-$p^2$ residue class of teeth, so its label fraction is at most $2/(Dp^2)$. In the common diagonal §B, formula (B.4), each signed dominant rail has normalized squared coarse mass $\le\kappa/p$ before its coefficient $.45$. Thus, even allowing full interference, the unfolded normalized Hilbert--Schmidt norm of this part is at most $(D/(2\pi))(.9)\sqrt{\kappa/p}$. Cauchy with the actual rank yields **mean** movement $\le\sqrt{2/(Dp^2)}\,(D/(2\pi))(.9)\sqrt{\kappa/p}<.000526$. This bound is not a false pointwise cap on a singular Gaussian amplitude.
* In the five deepest old cells (multiplicity at most 265 each), the foregoing fixed-pair shape is not assumed. Replacing their actual dominant shifts by the template costs at most $.294\sqrt{1325/N}+.4(1325/N)<10^{-20}$ in normalized mean by (1). These cells are disjoint from the Bessel and singular classes. Angular wrapping can only reduce the transport cost throughout.

Together (using the unrounded square root and other constants, or their displayed strict caps), this gives
\[
                 W_1(\mu_U,P)<.0906251                                                   \tag{2}
\]
in mean-spacing units, with $P$ considered as a probability of flat labeled masses. All inputs are operator comparisons or exact onsite ranks, not an asymptotic replacement of the physical map by its first return.

## 2. A period-$H$ part, and the complete readout

Put $d_j^{\rm fast}=8\sum_{a=0}^4{\bf1}_{p^a\mid j}$. Make a submultiset $P_f$ of $P$ with these multiplicities, assigning **all four shifted tags** to the fast group whenever its coarse class prescribes them. This is possible even at the shallowest class, since $d_j^{\rm fast}\ge8$. The submultiset is exactly invariant under $j\mapsto j+p^4$ and hence under $x\mapsto x+H$. The remaining $d_j-d_j^{\rm fast}$ tags are unshifted, of total normalized mass $e=p^{-5}$: $8(T/N)\sum_{a=0}^4p^{-a}=1-p^{-5}$. Normalize the fast and remaining parts separately. Their convex combination, with weights $1-e,e$, is exactly $P$; no eigenvectors or probability mass are silently reweighted in (2).

Let $A_\mu={\bf1}_{|C_\mu|<1}$, $C_\mu$ the circle cotangent field of the specified probability, and $d$ the normalized symmetric difference of its level sets. Use the two deterministic comparison inequalities in the preceding literal binary-return theorem: $d(A_\mu,A_\nu)\le2W_1(\mu,\nu)$ for unweighted $N$-label measures on the length-$N$ circle, and $d(A_{(1-e)\nu+e\eta},A_\nu)\le(8\sqrt2/\pi)\sqrt{e}$ for arbitrary probability inputs. Applying them in this order gives a specific fair, period-$H$ mask $B=A_{P_f}$ for which
\[
 d(A_{\mu_U},B)<2(.0906251)+.00034<.181591 .                                              \tag{3}
\]
The inputs may have repeated teeth; the mask convergence / coincident-dark-label argument in that theorem is needed. The probability of a disagreement between $A_N(X)$ and $A_N(X+kH)$ is at most $2d$ for any integer $k$; these bits are exactly fair, so their two-ones probability is at least $1/2-d>.3184$. The preceding two-window sine proof gave $p_*(H)<.290$ using $R=1024$; its cross-window bound decreases in absolute separation, so it remains valid at every nonzero $kH$. On the circle a very large offset may wrap, as the native statement intends; the sine comparison uses its actual line offset. In particular at the fixed literal $k=1$ there is no wrap, and the complete physical/reference gap exceeds $.0284$.

For orientation the periodic estimate also gives probability $>1-3(.181591)>.4552$ that the physical colors at $0,H,2H$ are all equal. The cut-and-couple bound for the sine vector in the multi-lag color result gives at these three positions $<1/4+6(.00553)+.0213\sqrt{5/2}<.317$; this optional comparison is not used to obtain (2) or the pair separation. Thus a three-spot total-variation discrepancy is $>.138$. The present construction is specific to the literal level-33 onsite structure and the stated common-seam estimates; the previously estimated operators do not provide (1), the same small Bessel motion, or small residual cost uniformly on an infinite fixed-$\tau$ tower.

**Dependencies and non-use.** Direct native input is TRACE-834's two named annexes above (same-seam matching, dominant block classification, singular rank and norm, Bessel average). The flat-label and contamination estimates and sine pair benchmark come from the preceding true binary-return theorem. The optional triple benchmark uses its multi-lag companion. TRACE-1600 and the through-32 signed-flow result are comparisons only, not proofs of this next-level bound. No new external named theorem is needed.
