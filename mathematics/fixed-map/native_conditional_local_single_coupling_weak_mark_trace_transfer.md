# Actual local angular and radial transfer for a weakly marked spectrum under two precise hypotheses

**Registry:** BGS-TRACE-1339.

## Conditional microscopic angular--radial transfer

The global angular transport can be localized by controlling restricted Schur columns rather than the normalized norm on the full $N^2-1$-dimensional space. This yields a conditional transfer of the complete canonical trace at Heisenberg attenuation.

::: theorem
[]{#thm:native-conditional-local-weak-mark-transfer label="thm:native-conditional-local-weak-mark-transfer"} In the preceding fixed-map notation suppose $Ns_N\to\gamma\in(0,\infty)$ and assume $$\#\{j:\operatorname{dist}(\vartheta_j,0)\le1/N\}=O(N),
 \qquad
 \mathcal E_N=o(\sqrt N),$$ where $e^{i\vartheta_j}$ are the true traceless $Q_N$-eigenvalues and $\mathcal E_N$ is defined using an admissible irrational-sided positive soft box. These assumptions are not established here. There is a single doubly stochastic coupling $w_{ji}$ of all true angles $\lambda_j=e^{i\vartheta_j}$ and algebraic marked angles $\zeta_i=e^{it_i}$ such that uniformly over arcs $I$ of any fixed microscopic radius $L_0/N$, $$\sum_{i:t_i\in I}\sum_j w_{ji}
                          |\lambda_j-\zeta_i|^2=o(s_N^2 N).
 \label{eq:native-local-coupling-1}$$ Consequently both directions of local count transport hold with arbitrary fixed angular slack $\delta/N$ and additive $o(N)$. For compactly supported continuous $g$ and continuous $h$ on $[0,1]$, with principal signed angular lifts at any center $\omega$, $$\frac1N\sum_i g(N(t_i-\omega))h(\nu_i)
 -h(p_\Omega)\frac1N\sum_j g(N(\vartheta_j-\omega))
                                      \longrightarrow0$$ uniformly in $\omega$. For the canonical weight $w_0$ in particular, $$N^{-2}\sum_{m\ge1}w_0(m/N)e^{\gamma p_\Omega m/N}
                  \operatorname{Tr}T_N^m
   -N^{-2}\sum_{m\ge1}w_0(m/N)|\operatorname{Tr}U_N^m|^2
                       \longrightarrow0.               \label{eq:native-local-coupling-2}$$ This is a conditional complete weak-mark transfer, not a calculation of either side of the form factor.
:::

::: proof
*Proof.* *Uniform true local mass and arbitrary Schur columns.* The zero-arc assumption bounds the true pair count uniformly over all fixed microscopic arcs. Indeed partition the Floquet angles into equal bins of width comparable to $1/N$, at most $1/N$, with occupancies $n_b$. Then $\sum_b n_b^2=O(N)$ because all within-bin pairs are among the indicated zero-arc pairs (restore the one removed scalar for this argument). Any shifted arc of radius $1/N$ selects at most a fixed number of bin offsets $k$, each with $\sum_b n_b n_{b+k}\le\sum_b n_b^2$. Cover larger fixed-radius arcs by finitely many such intervals.

Use one full orthonormal Schur form $R=Z_{\rm rad}+\mathcal N=(I-sP')Q'$ as in Theorem [\[thm:native-weak-mark-angular-rms\]](#thm:native-weak-mark-angular-rms){reference-type="ref" reference="thm:native-weak-mark-angular-rms"}, and put $K=Q'-Z$, $L=(KZ^*-ZK^*)/2$. The strict lower part of $D=R^{-1}-R^*$, with $\|D\|\le Cs$, is $-\mathcal N^*$. For *any* diagonal Schur-column selection $E$ of rank $M$, its lower entries restricted to rows or columns of $E$ give $\|\mathcal N E\|_{\rm HS},
 \|\mathcal N^*E\|_{\rm HS}\le Cs\sqrt M$. These statements need no invariance of the selected Schur subspace. Consequently $$\|KE\|_{\rm HS},\ \|K^*E\|_{\rm HS},
      \ \|LE\|_{\rm HS}\le Cs\sqrt M ,
 \qquad \|K\|,\|L\|=O(s\log N).
 \label{eq:native-local-coupling-3}$$ For the adjoint bound use $KK^*=ZK^*KZ^*$ and $EZ=ZE$. The identity $Q'=Z+LZ-\tfrac12KK^*Z$ is exact.

Let $E_I$ be the Schur-column selection of a marked arc of fixed radius $L_0/N$, of rank $M$. Let $I_R$ be the true arc enlarged by buffer $R/N$. The true spectral theorem and [\[eq:native-local-coupling-3\]](#eq:native-local-coupling-3){reference-type="eqref" reference="eq:native-local-coupling-3"} give $\|(I-\Pi_{I_R})E_I\|_{\rm HS}\le
 CNs\sqrt M/R$, with true projections in the same Schur chart. Choose one fixed sufficiently large $R_0$ so the squared leakage at that radius is at most $M/2$. The uniform true mass bound then gives $M\le2\operatorname{rank}\Pi_{I_{R_0}}=O(N)$ uniformly, independently of the later choice of $R$.

*Cross-aperture concentration with a local source.* The exact product entrywise row-cap proof of Theorem [\[thm:native-coherent-gap-compression\]](#thm:native-coherent-gap-compression){reference-type="ref" reference="thm:native-coherent-gap-compression"} also controls rectangular compressions between the source $I_R$ and a containing target arc $J'$ of diameter $O((\log N)^4/N)$. Indeed for each fixed nonzero ordinary Weyl, condition the squared matrix entries on a source pair and use the column caps of that Weyl, i.e. the row caps of its adjoint, for the target arc. The proof of the fixed-threshold cap using $\mathcal E_N$ employs only fixed clock counts and finite ordinary Fourier duality, so all such shrinking target arcs are admissible for large $N$. Only pairs with both source labels exceptional can cost more than the chosen threshold. Therefore for every fixed smooth $C$ of mean $c_0$, the same fixed Fourier truncation gives $$\|\Pi_{J'}(C-c_0I)\Pi_{I_R}\|_{\rm HS}^2
          \le\kappa\operatorname{rank}\Pi_{I_R}
                                    +C_\kappa\mathcal E_N^2.$$ The rank on the right is the *source* rank. To extend to the hard aperture, choose fixed smooth $C_\pm$ sandwiching it and with means within fixed $\eta>0$ of $p_\Omega$. For $A_0=P-C_-$, positivity yields $$\|\Pi_{J'}A_0\Pi_{I_R}\|_{\rm HS}^2
       \le\operatorname{Tr}(\Pi_{I_R}A_0)
       \le\operatorname{Tr}(\Pi_{I_R}(C_+-C_-)).$$ The smooth compression estimate for the source projector alone bounds the right side by $(c_+-c_-)\operatorname{rank}\Pi_{I_R}$ plus its HS deviation times the square root of the source rank. With the assumptions, all errors divided by $N$ tend to at most $C_R(\eta+\sqrt\kappa)$. The smooth $C_-$ cross bound similarly controls the remaining cross term. Let $\eta,\kappa$ tend to zero after the limit. Consequently $$\|\Pi_{J'}(P-p_\Omega I)\Pi_{I_R}\|_{\rm HS}
                                                =o(\sqrt N)
 \label{eq:native-local-coupling-4}$$ uniformly in center for fixed $R$.

*One global conjugation with local column estimates.* Take the angular buffer $a=N^{-1}(\log N)^4$, with no identification between $a$ and the mark. Use the global far cutoff $\chi_a$ of the previous angular transport and sharpen its inverse multiplier estimate to $$\left\|\widehat{\chi_a(\theta)/(e^{i\theta}-1)}\right\|_{\ell^1}
                                                \le C/a.$$ To verify it, decompose into smooth dyadic patches of length $O(r)$ at distance comparable to $r\ge a$, plus a fixed outer patch. Each has amplitude $O(r^{-1})$ and derivatives of orders one and two $O(r^{-1-k})$. Its Fourier coefficients are bounded by $\min(C,C/(r^2k^2))$ using its $L^1$ norm and second derivative $L^1$ norm. Summation on each patch costs $O(r^{-1})$ and the dyadic sum costs $O(a^{-1})$. The ordinary far cutoff itself has bounded Fourier $\ell^1$ norm by the same one-scale argument on $1-\chi_a$, with amplitude one.

Define the single global skew-adjoint matrix $A_{ij}=-\chi_a(\arg(\zeta_i/\zeta_j))L_{ij}/
 (e^{i\arg(\zeta_i/\zeta_j)}-1)$, zero diagonal. Its commutator is $[Z,A]=-L_{\rm far}Z$. The Fourier multiplier estimate and [\[eq:native-local-coupling-3\]](#eq:native-local-coupling-3){reference-type="eqref" reference="eq:native-local-coupling-3"} give $$\begin{aligned}
 \|A\|&\le Cs\log N/a=o(1),\qquad
 \|AE\|_{\rm HS}\le Cs\sqrt M/a,\\
 \|[Z,A]\|&=O(s\log N),\qquad
 \|[Z,A]E\|_{\rm HS}\le Cs\sqrt M .
\end{aligned}
 \label{eq:native-local-coupling-5}$$

For the marked local interval $I$, let $E_J$ select phases within $2a$ of $I$ and enlarge this arc by buffer $a$ to the true target $J'$. Its operator-norm leakage satisfies $$\|(I-\Pi_{J'})E_J\|
                               \le C\|K\|/a=o(1).$$ Indeed take a smooth angular cutoff equal to one on $J$ and zero outside $J'$, supported in an interval of size $O(a)$ with derivative bounds $C_k a^{-k}$. Its Fourier first weighted $\ell^1$ norm is $O(a^{-1})$, by coefficient bounds $\min(Ca,Ca^{-2}/|k|^3)$. The exact two-unitary power telescope bounds the operator-norm difference of this cutoff applied to $Q'$ and $Z$ by $C\|K\|/a$. Combining the target operator leakage with the source HS leakage into $I_R$ and [\[eq:native-local-coupling-4\]](#eq:native-local-coupling-4){reference-type="eqref" reference="eq:native-local-coupling-4"} gives $$\limsup_{N\to\infty}
 N^{-1/2}\|E_J(P'-p_\Omega I)E_I\|_{\rm HS}
                                \le C_{L_0}/R .$$ Here $M_I/N$ is bounded from the fixed $R_0$ above. Let $R\to\infty$; this cross norm is $o(\sqrt N)$ uniformly.

For strict lower entries, $(KZ^*)_{ji}=sP'_{ji}+s(P'KZ^*)_{ji}$ by upper triangularity of $R$. For upper entries use the skew transpose relation in $L=KZ^*+KK^*/2$; the diagonal has only the imaginary part of $s(P'KZ^*)_{ii}$. On source columns or their transposed rows all remainders have HS norm $O(s^2\log N\sqrt M)$ by [\[eq:native-local-coupling-3\]](#eq:native-local-coupling-3){reference-type="eqref" reference="eq:native-local-coupling-3"} and the operator bound on K. The preceding hard cross estimate consequently gives $\|L_{\rm near}E_I\|_{\rm HS}=o(s\sqrt N)$ for every fixed local source arc, uniformly.

Finally Duhamel for the global unitary $e^{-A}Q'e^A$ gives the restricted estimate $$\|(e^{-A}Q'e^A-Z)E_I\|_{\rm HS}
 \le\|L_{\rm near}E_I\|_{\rm HS}
    +Cs^2(\log N)a^{-1}\sqrt M
    +Cs^2\log N\sqrt M=o(s\sqrt N).$$ To see the remainder directly, separate $[Q',A]=[Z,A]+[K,A]$ in its first conjugation integral. The $[K,A]E_I$ term is bounded by $\|K\|\|AE_I\|_{\rm HS}+\|A\|\|KE_I\|_{\rm HS}$. The conjugation deviation of the integrand is bounded by $\|e^{-tA}-I\|\|[Q',A]E_I\|_{\rm HS}$ plus $\|[Q',A]\|\|(e^{tA}-I)E_I\|_{\rm HS}$. Use [\[eq:native-local-coupling-3\]](#eq:native-local-coupling-3){reference-type="eqref" reference="eq:native-local-coupling-3"},[\[eq:native-local-coupling-5\]](#eq:native-local-coupling-5){reference-type="eqref" reference="eq:native-local-coupling-5"} and $\|(e^{tA}-I)E_I\|_{\rm HS}\le C\|AE_I\|_{\rm HS}$; the exact unitarity error $KK^*ZE_I/2$ has the final displayed bound. The two unitary eigenbasis overlap probabilities for $e^{-A}Q'e^A$ and $Z$ now give [\[eq:native-local-coupling-1\]](#eq:native-local-coupling-1){reference-type="eqref" reference="eq:native-local-coupling-1"}. This coupling is global and independent of the local interval used to estimate its columns.

*Two-sided transport and the canonical kernel.* From [\[eq:native-local-coupling-1\]](#eq:native-local-coupling-1){reference-type="eqref" reference="eq:native-local-coupling-1"} the mass transported from a fixed marked arc outside its true enlargement by $\delta/N$ is $o(N)$. For the reverse direction partition the exterior marked angles into successive rings of width $\delta/N$ at distance at least $k\delta/N$ from the true arc. Each ring consists of at most two such arcs. Their incoming mass is bounded by $o(N)\sum_{k\ge1}k^{-2}=o(N)$, using the same single coupling with uniform local costs. This proves both slack inequalities and hence the compact continuous local test convergence. The local radial anomaly estimate is $o(N)$ under the two assumed inputs: use the fixed-radius enlargement and selected subfamily proof of Theorem [\[thm:native-full-weak-mark-radial-law\]](#thm:native-full-weak-mark-radial-law){reference-type="ref" reference="thm:native-full-weak-mark-radial-law"}, replacing its absolute compression bound by [\[eq:native-coherent-gap-2\]](#eq:native-coherent-gap-2){reference-type="eqref" reference="eq:native-coherent-gap-2"} of Theorem [\[thm:native-coherent-gap-compression\]](#thm:native-coherent-gap-compression){reference-type="ref" reference="thm:native-coherent-gap-compression"}. For each fixed tolerance this gives $\kappa O(N)+C_\kappa\mathcal E_N^2
=\kappa O(N)+o(N)$; then let $\kappa$ decrease. Uniform continuity in both local angle and radial coordinate proves the joint local comparison.

For the complete marked trace use the normalized kernel $$G_N(x,\nu)=\frac1N\sum_m w(m/N)
       (1-(1-(1-s)^2)\nu)^{m/2}e^{imx/N}.$$ On compact $x$ and all $\nu\in[0,1]$ this converges uniformly to $\int w(t)e^{-\gamma\nu t}e^{itx}\,dt$. For the canonical weight, also after multiplying by $e^{+\gamma p_\Omega t}$, its continuous piecewise smooth derivative has bounded variation. The scaled exponential factor has uniformly bounded derivatives on the fixed clock support. The total absolute second finite difference of the coefficient sequence in the kernel is $O(N^{-1})$. Thus twice summation by parts gives $|G_N(x,\nu)|\le C/(1+|x|^2)$ for principal $|x|\le\pi N$, using the direct sum bound near zero. The uniform local $O(N)$ counts make the tails of this kernel summably small after normalization by $N$. The joint local comparison therefore transfers the complete weighted marked trace to the true trace with weight $w(t)e^{-\gamma p_\Omega t}$, with error $o(1)$. Apply this to $w(t)=w_0(t)e^{+\gamma p_\Omega t}$. The removed scalar contributes $O(N^{-1})$. This proves [\[eq:native-local-coupling-2\]](#eq:native-local-coupling-2){reference-type="eqref" reference="eq:native-local-coupling-2"}. ◻
:::

The assumptions in this local theorem are precisely the presently uncontrolled stationary excess and boundedness of the true microscopic pair mass. The transfer does not establish either assumption and does not evaluate the full weak-marked canonical trace independently.

#### Unconditional relative local transport.

Let $M_*=\max_\omega\#\{j:
 \operatorname{dist}(\vartheta_j,\omega)\le1/N\}$ be the actual maximum true microscopic directed gap count, on the traceless space. Without either hypothesis of Theorem [\[thm:native-conditional-local-weak-mark-transfer\]](#thm:native-conditional-local-weak-mark-transfer){reference-type="ref" reference="thm:native-conditional-local-weak-mark-transfer"}, the same global coupling gives both slack-count inequalities $$\begin{split}
 M_{\rm marked}(I)&\le M_{\rm true}(I^\delta)+\mathcal R_N,\\
 M_{\rm true}(I)&\le M_{\rm marked}(I^\delta)+\mathcal R_N,
 \end{split}$$ where for every fixed $\varepsilon,\delta,L_0>0$, uniformly over arcs $I$ of radius $L_0/N$, with buffer enlargement $I^\delta$ of $\delta/N$, $$\mathcal R_N\le
     \varepsilon M_*+C_\varepsilon N^{2-c_\varepsilon},
 \qquad\text{and separately}\qquad
 \mathcal R_N\le\varepsilon M_*+C_\varepsilon\mathcal E_N^2 .$$ The second version retains the admissible irrational soft box; the first does not require a soft excess. The local count of marked radial anomalies at any fixed tolerance obeys the same bounds.

Indeed each true fixed enlarged microscopic arc has rank $O_L(M_*)$ by covering, and the first fixed enlargement in the arbitrary Schur-column residual estimate gives $M_I=O_{L_0}(M_*)$ for marked arcs, without a bounded-mass assumption. The rectangular compression in the proof above holds with either polynomial bad-row remainder $N^{2-c}$ or $\mathcal E_N^2$, by the same exact minimum of the two source endpoint row caps; only pairs with both bad endpoints cost more than the threshold. The hard cross sandwich consequently gives $$\|\Pi_{J'}(P-p_\Omega I)\Pi_{I_R}\|_{\rm HS}^2
       \le\eta\,\operatorname{rank}\Pi_{I_R}
                                      +C_\eta\mathcal B_N ,$$ for every fixed $\eta>0$, where $\mathcal B_N$ denotes either indicated remainder. The mixed trace error $\sqrt{\operatorname{rank}\Pi_{I_R}}\sqrt{\mathcal B_N}$ is absorbed into an arbitrarily small fixed multiple of the source rank and a corresponding constant times $\mathcal B_N$. Choose the fixed smooth aperture sandwich thickness and relative compression tolerance in terms of $\eta$.

In the localized global conjugation proof, all remainder bounds now use the same first-enlargement $O(M_*)$ marked ranks. The squared source leakage into the later enlarged true arc costs $O(M_*/R^2)$; its constant is independent of the later enlargement radius $R$. The target operator leakage costs $o(M_*)$. For a prescribed local cost tolerance, first choose $R$ sufficiently large and then $\eta$ sufficiently small relative to the fixed source rank constant. The same single coupling therefore gives restricted squared chord cost at most $s_N^2(\varepsilon' M_*+C_{\varepsilon'}\mathcal B_N)$ for every fixed local marked arc, uniformly for large $N$. The coupling itself does not change with these estimate parameters. Divide by the microscopic buffer squared and use the reverse summable ring argument as before, absorbing its fixed constants in $\varepsilon$. This gives both local inequalities. For the radial count use the selected anomaly subspace argument and the corresponding relative coherent compression on its fixed enlarged true arc.

In particular on any subsequence with $M_*=N^{2-o(1)}$, the polynomial remainder implies relative $o(M_*)$ slack transport and radial anomaly counts. The soft-excess variant gives the same relative conclusion whenever $\mathcal E_N^2=o(M_*)$. The actual bound $\mathcal E_N=O(N/\log N)$ suffices for possible clusters with $M_*\gg N^2/(\log N)^2$. These conclusions neither exclude such clusters nor establish a microscopic $O(N)$ count.
