# Positive correlation dimension at the genuine opposite seam: inverse-power two-half trace extinction

**Statement.** For the literal FM001 propagator, fixed physical coupling
\(10^{-80}\), \(N=41^n\), \(H=L^{-T}\), let
\(\Gamma_h=\ker(H^h+I:\mathbb T^2\to\mathbb T^2)\) and \(F_{2h,p}\)
be the genuine unitary two-half return, including its endpoint deck, at
\(p\in\Gamma_h\). Put \(\operatorname{tr}=\operatorname{Tr}/N\).
There is a constant \(\delta>0\) so that, uniformly on each compact
positive band \(aN\le h\le bN\),
\[
             |\Gamma_h|^{-1}\sum_{p\in\Gamma_h}
                    |\operatorname{tr}F_{2h,p}|^2\le C N^{-\delta}.       \tag{1}
\]
Constants need not be numerically useful at the specified coupling.
Consequently any (possibly dimension-dependent) subset of
\(o(N^\delta)\) such clocks has vanishing total absolute contribution
to \(N^{-2}\sum_h w(2h/N)(\mathbb E_p |\operatorname{Tr}F_{2h,p}|^2-1)\)
for bounded weights (decrease \(\delta\) below one). It may contain
the strongest bare revivals. Previously TRACE2774 gives only \(o(1)\)
per clock by a dimension-first atomless joining, and deletes bounded
sets. Neither (1) nor this consequence identifies the full scalar
\(J_2\), the original unaveraged trace \(\operatorname{Tr}U_N^{2h}\),
the full signed Half, or weak Sine₂. The uniform anti-root average
is an exact component of the physical decomposition, not an average
over a replacement random propagator.

## 1. Typical translations separate every joining, quantitatively

Use the physical structural law \(\nu=s_*\mathrm{area}\), with
\(sF=Ls\), the true Hölder conjugacy (exponent \(b_0>1/2\)),
\(e(t)=\exp(2\pi i t)\), and one fixed integer character \(v=e_2\) in
the structural chart of TRACE2774. We need the actual non-Haar witness
\(0<|z|<1\), \(z=\int e(v\cdot x)d\nu\), established there (TRACE1878
for nonvanishing, full support for the strict upper bound). In contrast
to a uniform estimate for *all* translations, translation by zero always
preserves the measure. Write \(v_j=(L^T)^jv\); the inverse-time
orientation is equally valid. Invariance gives \(z_{v_j}=z\).
Let \(\xi=\nu*\check\nu\), \(\lambda=3+2\sqrt2\), and set
\[
 D_T(t)=T^{-1}\sum_{j<T}|1-e(v_j\cdot t)|^2,
 \qquad d_0=2(1-|z|^2)>0 .
\]
Here every date runs from zero. Under \(\xi\) this statistic has mean
\(d_0\) and
\[
          \xi\{D_T<3d_0/4\}\le C e^{-cT}.                              \tag{2}
\]
Indeed under \(t=x-y\) use the product of two independent copies
of the native mixing Gibbs code and its bounded character product;
one-coordinate invariance gives the exact stated mean. Concretely use
the relative disjoint cylinder estimate and spaced-class exponential
Markov proof from the maintained proof
`mathematics/fixed-map/native_balanced_holonomy_polynomial_rank_small_set_expansion.md`
§1. For the product code the positive separated-block inequality still
has factor \((1+C e^{-cg})^2\) at each block gap \(g\): sum the two
product cylinder indicators with their nonnegative weights. Cylinder
approximations of the two characters approximate their product uniformly.
The same proof therefore supplies (2) at the fixed threshold \(d_0/4\).
It also bounds deviations of real one-coordinate character sums by
\(Ce^{-cT}\) at any fixed positive threshold with *arbitrary deterministic
bounded coefficients*, uniformly in those coefficients. Precisely, first
replace each letter by a fixed radius cylinder to error smaller than
one eighth the threshold; center separately at every date. Each
bounded centered letter has exponential moment at most
\(\exp(Cu^2)\) for small \(|u|\). Choose \(u>0\) small compared to the
threshold and a fixed gap so the relative factor is smaller than
\(\exp(c_1 u)\), with \(c_1\) smaller than one eighth that threshold;
partition dates into finitely many separated classes and use Hölder
for their product. Exponential Markov then gives the two tails.
All constants may depend severely on the literal \(z\).

For fixed \(t\) put \(d_j=z(1-e(v_j\cdot t))\) and
\[
       f_{T,t}(x)=T^{-1}\sum_{j<T}
                         \Re(\overline{d_j}e(v_j\cdot x)).
\]
Its means under the two laws of \(x\sim\nu\) and \(y+t,\ y\sim\nu\),
differ by EXACTLY \(|z|^2 D_T(t)\) (first minus second).
For \(D_T(t)\ge d_0/2\) the two means have a fixed positive gap.
The uniform modulated tail estimate just proved applies to each of
these laws. Both \(\operatorname{Lip}_x f_{T,t}\) and
\(\operatorname{Lip}_t D_T\) are \(O(\lambda^T)\), uniformly in \(t\).
Consequently for any subprobability joining whose marginals are bounded
above by \(\nu\), its difference law \(\eta\) satisfies
\[
 \sup_{t:D_T(t)\ge d_0/2}\eta(B_\infty(t,r))\le C e^{-cT}
              \quad\text{if }\lambda^T r\le c_* .                       \tag{3}
\]
Indeed if \(x-y\) is within \(r\) of \(t\), the two observed values of
\(f_{T,t}\) differ by less than a quarter of the mean gap after taking
\(c_*\) small. At least one of the two coordinates then has a fixed
positive deviation. Only its marginal is used; no independence is
assumed in (3).

For physical meshes in ANY two actual fibres, let \(p_x=N^{-2}\)
denote the uniform weight of each physical grid point. Under \(s\)
these are discretizations of \(\nu\) with displacement \(O(N^{-b_0})\):
spread the mesh point uniformly in its equal-area physical cell before
applying \(s\). This can be done conditionally on the pair of meshes,
preserving marginal domination. Hence (3) holds for discrete marginals
dominated by the corresponding meshes when
\(\lambda^T(r+C N^{-b_0})\le c_*\). By independent cell spreading,
(2) also gives product-mesh mass \(Ce^{-cT}\) for \(D_T(x-y)<d_0/2\)
when \(\lambda^T N^{-b_0}\) is sufficiently small. From here on
coordinates \(x-y\) of mesh points mean their *structural* difference,
not their unsheared physical difference.

## 2. Positive finite joining and a one-arm barycentre

Use TRACE2773 (physical pulse comparison, uniform label arrays, endpoint
decks) and TRACE2774 §§1–2 (chronological cut and all-base broad
one-copy contraction), unchanged. Take one distinguished label
\(k\) uniform in \(Q_M=[-M,M]^2\cap\mathbb Z^2\), with
\(M=\lfloor N^{1/4}\rfloor\), and \(r_0=\lceil C_0\log(2N)\rceil\)
broad pulses with the true polynomial square one-copy gap \(\rho<1\).
Choose sufficiently wide \(K\log N\) buffers; the \(r_0+1\) selected
centres fit on the half-circle (all other labels may be zero). A
shift of an anti-root by each entire label array exactly permutes
\(\Gamma_h\). At each fixed base, after this genuine root reindexing,
the mean is compared, up to \(O(N^{-10})\), to squared normalized
traces
\[
                |\operatorname{tr}(A_k U_y C_{-k} V_y)|^2 ,            \tag{4}
\]
with \(A_k=W_k(\beta)\), \(C_{-k}=W_{-k}(-\beta)\), fixed backgrounds
absorbed, and \(y\) the independent *dates* of the broad labels. Both
occurrences of each label are retained. The other arm \(V_y\) can be
arbitrarily dependent on \(U_y\). The channel of \(U_y\) contracts
the traceless Hilbert–Schmidt space by \(\rho^{r_0}\), since each broad
label occurs exactly once on that arm; all fixed transports preserve
that space. Uniform square comparison at (4) follows from the actual
pre-swap error on the mixed matrix space (dimension \(<N^4\)) with
arbitrary prescribed inverse-power accuracy. No separate unproved
bound for the joint four-leg operator is invoked.

In the two fibres let \(E_x=N^{-1}|g_x\rangle\langle g_x|\) and
\(E'_w\) denote the translated, tight coherent POVMs, summing to
identity. For each \(y\) there is an honest positive joint table
\[
        \Lambda_y(x,w)=\operatorname{tr}(E_x U_y E'_w U_y^*).
\]
It has both uniform mesh marginals \(p_x,p_w\). Write \(\eta_y\) for
its structural difference pushforward. Its barycentre differs in
total absolute entry mass from the INDEPENDENT product table by at
most \(N\rho^{r_0}\): the per-entry error is at most
\(\|E_x\|_{2,N}\|E'_w\|_{2,N}\rho^{r_0}=N^{-3}\rho^{r_0}\),
and there are \(N^4\) pairs. For each individual \(y\), independence
is not asserted. Sections 1–2 imply, by integrating (3) on good
centres \(t\) and charging all other centres to the barycentre, that
\[
 \mathbb E_y\iint {\bf1}_{\{d_\infty(t,u)\le r\}}d\eta_y(t)d\eta_y(u)
             \le C e^{-cT}+N\rho^{r_0}.                               \tag{5}
\]
This is a finite averaged correlation-dimension estimate. A diffuse
barycentre by itself cannot give (5).

## 3. Resolve the physical seam

TRACE1308 (including its all-base squared coherent-test estimate)
gives uniformly for \(k\in Q_M\),
\(W_k(\beta)g_x=c_k e(k\cdot s(x))g_x+\epsilon_{k,x}\) where
\(|c_k|=1\) and \(N^{-2}\sum_x\|\epsilon_{k,x}\|^2=O(N^{-2\gamma})\)
for a fixed \(\gamma>0\); likewise at the other fibre, including signed
labels. The adjoints satisfy the conjugate scalar estimate by
unitarity. Applying the triangle inequality on each packet gives
the error \(O(N^{-\gamma})\) in normalized HS between
\(A_k^*A_l\) and the anti-Wick operator of the structural character
\(e((l-k)s(x))\) times its known scalar phase. Indeed composing the
column-error operator with the coherent-frame analysis isometry
bounds its HS norm by the squared-mean packet error. Likewise
\(C_{-l} C_{-k}^*\) uses \(-(l-k)\) in the other fibre. This comparison
uses a genuinely growing window, beyond fixed-label multiplication.

For each \(y\), \(X_k=A_k U_y C_{-k}\) has normalized HS norm one.
The frame Gram estimate from TRACE2774 §2, then scalar Cauchy, bounds
the square of the \((k,y)\)-mean of (4) by
\[
 \mathbb E_{y,k,l}|\langle X_k,X_l\rangle_{2,N}|^2
  \le O(N^{-\gamma})+
    \mathbb E_y\iint\left|\frac1{|Q_M|}\sum_{k\in Q_M}
                     e(k\cdot(t-u))\right|^2d\eta_y(t)d\eta_y(u).
\]
Here the finite Fourier transform is EXACTLY that of the positive
table between the two anti-Wick symbols. In particular it is a
*difference*, not a sum; the projective scalar phases disappear only
under the absolute square. Outside the radius-\(r\) ball the
squared normalized Dirichlet kernel is \(O((Mr)^{-2})\) by the
one-dimensional geometric series in a separating coordinate; it is
at most one everywhere. Take \(r=N^{-1/8}\),
\(T=\lfloor \log N/(32\log\lambda)\rfloor\), and choose \(C_0\)
so \(N\rho^{r_0}\le N^{-2}\). All cell-spreading and separation
margins in Section 1 hold eventually. Combining (5) with this kernel
bound and taking the square root proves (1), e.g. for any
\(0<\delta<\tfrac12\min(\gamma,1/4,c/(32\log\lambda))\) allowing
fixed constants. All estimates were uniform in the true baseline root,
and root averaging acts only by the exact permutation argument.

**Adverse comparisons and priority.** For a Haar structural marginal
one may take a random translated clock joining, perfectly diffused
in the barycentre but each difference law a point. The witness
\(z\ne0\) is necessary for this separation mechanism. Even with
the correct non-Haar marginal, the identity joining has an atom at
zero, so (3) cannot hold on its bad translations without the averaged
arm estimate in (5). The known native reflected-translate small-ball
estimate in the balanced-holonomy proof concerns the **sum**, not the
difference here. We use its deterministic-modulation Gibbs estimate,
the physical native supercritical coherent approximation TRACE1308,
and the reindexing and Gram cut of TRACE2773–2774; we do not claim a
first introduction of any of those ingredients. The new ingredient
is a polynomial typical-translation inequality simultaneously for all
conditional joinings coupled to a physical one-arm barycentre, leading
to a native inverse power on the reindexed opposite return.
