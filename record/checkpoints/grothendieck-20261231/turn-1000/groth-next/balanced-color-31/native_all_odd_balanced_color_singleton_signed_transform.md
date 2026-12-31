# All-odd balanced coherent color transport and singleton-sensitive signed occupancy

**Scope.** Keep the exact original fixed unitary U_N and its normalized periodized Gaussian Weyl frame with N² actual grid labels x, vectors g_x, and E_x=|g_x><g_x|/N, sum E_x=I. The theorem actually holds for any unitary in this frame, in all sufficiently large odd dimensions. Unlike fine-label excess thinning, the exact new signed transform can distinguish a giant with no repeated labels at all. It compares all balanced microscopic colorings, including arbitrary blockwise permutations, with one geometry-independent scalar attenuation. It is not a claim of absolute variation control, identification with individual primitive W6 histories, or closure of Sine2 or J2.

## 1. Uniform near-tight subframes for arbitrary balanced microscopic colorings

Choose d=floor(sqrt(N)/log N), q=d², L=N/q→∞, k=floor(N/d). Eventually k≥d. Partition each integer cyclic coordinate into k consecutive intervals of lengths d or d+1, distributing the remainder (less than d) among intervals. Every rectangular block has at least q and at most q+2d+1 labels. In EACH block select any q labels and assign them bijectively to q colors, with completely arbitrary permutation and arbitrary selection per block. Unselected labels are residual. Let B_c=sum_{x:color(x)=c}E_x and B_*=sum_{x:residual}E_x. Set eta_N=sqrt(log(2L)/L)+1/d. Uniformly over all such selections and permutations,
\[
 \|B_*\|\le C/d,\qquad \max_c\|B_c-I/q\|\le (C/q)\eta_N .             \tag{1}
\]

Here are the Gaussian details. Use centered shortest integer coordinate distances and write D(x,y) for their Euclidean combination. Gaussian normalization and Poisson summation (same zero-time input as the physical coherent frame) give |<g_x,g_y>|≤C exp(-c D(x,y)²/N). We also need inf_{|v|=1}||g_x-v g_y||≤C D(x,y)/sqrt(N). Strip the ordinary Weyl cocycle (a unit scalar) and translate to x=0. The normalized real periodized Gaussian has centered position second moment at most CN, by comparison of the periodized Gaussian square with summable Gaussian tails; its one-step translate differs in norm by at most C/sqrt(N) by the mean value theorem applied to the periodized Gaussian derivative, whose squared sampled mass is O(N^-1) times the squared sampled Gaussian mass. Telescoping position shifts gives C|a|/sqrt(N); modulation by b costs at most 2π |b| sqrt(CN)/N by the pointwise exponential difference on the centered representative. Combining the two unitary moves proves the bound, including across cyclic boundaries.

In a grid ball of radius R the number of blocks that can meet the ball is ≤C(1+R/d)², since interval lengths are at least d and blocks have bounded aspect ratio. Thus the number of points of any one color inside such a ball is at most that number; for residual points multiply by 2d+1. Shell summation of Gaussian overlaps gives maximum row sum CL in the Gram of a color and CdL in the residual Gram. The operator norm of B_* is at most that last row sum divided by N, namely C/d; the norm of every B_c is at most CL/N=C/q.

Compare two colors (even from different admissible colorings) by pairing their single representatives in each corresponding block. Rephase one vector in each block so the differences Delta_b have norm ≤C/sqrt(L). Their Gram entries are bounded both by C/L (Cauchy--Schwarz) and by the sum of four Gaussian overlaps; for block centers at distance R this sum is ≤C' exp(-c'R²/N) after adjusting constants because within-block displacement is O(d). Split the Gram row sum at R=sqrt(C_0 N log(2L)): inside, at most CL log(2L) points times C/L; outside, Gaussian shells give a bounded remainder if C_0 is large. Therefore the difference of the two synthesis maps N^-1/2(g_{x_b})_b has squared norm ≤C log(2L)/N. The difference of their Gram operators on the physical Hilbert space has norm ≤C sqrt(L log(2L))/N=(C/q)sqrt(log(2L)/L), by the product difference identity and the synthesis norm already proved. Average this comparison against all q colors in a single fixed coloring. Their sum is I-B_*; the residual bound proves (1), including for a color in another coloring. No divisor assumptions or Fourier inverse bound are required.

## 2. Complex relative trace-norm stability of radial ratios

Define F_V(z)=det(I-CzV)/det(I-AzV), 0<A<C<1. Let V_s=U T_s with U unitary, T_s=T_0+s(T_1-T_0), 0≤s≤1, each T_s invertible, C||T_s||<1. Suppose ratios are bounded by M on the closed unit disk, uniformly s; scalar root factoring gives M=(C/A)^(N/2). Put D=int_0^1 ||T_s^-1(T_1-T_0)||_{S_1} ds with unnormalized trace norm. For every fixed 0<nu<1,
\[
 \|F_{V_1}-F_{V_0}\|_{H^1}\le C_\nu M\min(1,D^\nu),\quad
 \|F_{V_1}-F_{V_0}\|_{H^2}^2\le2M\|F_{V_1}-F_{V_0}\|_{H^1}.          \tag{2}
\]
No commuting assumption or determinant lower bound depending on dimension.

Choose zero-at-zero analytic determinant logs. With G_{r,s}=(I-rzUT_s)^-1, their ratio log difference is the s-integral of Tr[(G_{A,s}-G_{C,s})W_s] with W_s=T_s^-1(T_1-T_0). This follows by Jacobi differentiation and G_{r,s} rzUT_s=G_{r,s}-I. Decompose W_s into its real and imaginary Hermitian parts and their positive and negative spectral parts; total trace mass of four positive parts ≤2||W_s||_{S_1}. For each part P_s≥0, the analytic function
\[
  H_r(z)=\int_0^1\operatorname{Tr}[(2G_{r,s}-I)P_s]\,ds
\]
has nonnegative real part: conjugating the Hermitian real part of 2(I-V)^-1-I by I-V^* on the left and I-V on the right gives I-V^*V≥0. Also H_r(0)=int Tr P_s ds. If positive, choose analytic nu-power on the right half-plane, with Re(H_r^nu)≥cos(πnu/2)|H_r|^nu, and use mean value on each radius. If the mass is zero the function is zero. Its H^nu quasinorm raised to nu is ≤cos(πnu/2)^-1 H_r(0)^nu. Integrate BEFORE taking this quasinorm: the log difference is a finite linear combination of eight such functions with coefficients of modulus 1/2. Subadditivity of positive nu-powers gives H^nu bound C_nu D^nu. Pointwise |F_1-F_0|≤eM|log F_1-log F_0| when that log difference has modulus ≤1 and ≤2M elsewhere. This proves (2), uniformly for complex T and increments. For the scalar ratio bound, for each root factor put r=C|lambda z|<1; its modulus is maximized at the negative real ray and bounded by (1+r)/(1+(A/C)r)≤sqrt(C/A).

## 3. Exact signed occupancy transform and all simple cycles

Fix b>a>0, A=e^{-(b+a)/N}, C=e^{-(b-a)/N}, 0<gamma<(b-a)/4. For any complex xi with |1-xi|≤1 set t=xi/L.

**Fixed number of colors.** Fix an integer K≥1 independent of N, choose a uniform K-subset S of colors, put B=sum_{c in S}B_c, v=1-xi K/N, and T=(I-tB)/v. The residual labels are unflagged. Since 0≤B≤I, and |1-xi|≤1 and L≥1, ||I-tB||≤1. On the entire straight interpolation of T and I, ||T_s||≤1/|v|, C||T_s||<1 for K sufficiently small relative to b-a and xi. To get arbitrary fixed K, use instead xi in the closed disk |1-xi|≤1 AND |xi|K<(b-a)/2; K=1 with xi chosen in a nonempty interval is enough. All T_s inverses are bounded by 2 for large N. From (1),
\[
 \|T-I\|\le C K\eta_N/N .
\]
By (2), uniformly over every such S, the ratio F_{UT} is H^1-close to F_U with error O_{a,b,K,nu}(eta_N^nu), with H²² similarly. In the complete signed graph expansion at physical degree m, every graph with outgoing label occupancies n_x gets the exact factor
\[
 \Psi_{\mathcal C,K}(\{n_x\})
 =\frac{1}{\binom qK(1-\xi K/N)^m}
   \sum_{|S|=K}(1-\xi/L)^{\sum_{c\in S} n_c},\quad
  n_c=\sum_{x:\mathrm{color}(x)=c}n_x.                              \tag{3}
\]
Indeed use the tight-frame determinant identity through J, Ju=N^-1/2(<g_x,u>)_x: each selected color multiplies its columns by 1-t, all columns by v^-1. Every graph occurrence receives its actual outgoing multiplier. The expectation of its finite-degree coefficient is exactly (3). The ratio expectation has the uniform analytic representative above, so the complete signed transform by (3) minus one tends to zero in Hardy norm uniformly over all admissible colorings. Fixed xi-derivatives on compact subdisks follow by analytic Cauchy integration, and finite positive ratio products at shifted origins by common-mask product comparison. For conjugate shores use real xi and the total visits and edges across shores.

**Bernoulli variant.** Give the q colors independent Bernoulli(p) flags epsilon_c with p=gamma/q. Put K=sum epsilon_c, B=sum epsilon_c B_c, v=1-pt=1-gamma xi/N, T=(I-tB)/v, T_K^sc=(1-xi K/N)I/v. As above the whole interpolation has norm ≤1/|v|, positive radial buffer C/|v|<1, inverse norm ≤2. From (1), ||T-T_K^sc||≤CK eta_N/N. Applying (2) conditionally then E K^nu≤gamma^nu,
\[
 \left\|E F_{U T}(z)-
          E_{K\sim\mathrm{Bin}(q,\gamma/q)}
          F_U\left(\frac{1-\xi K/N}{1-\gamma\xi/N}z\right)
 \right\|_{H^1}\le C_{a,b,\gamma,\nu}\eta_N^\nu .                    \tag{4}
\]
H² squared similarly. The exact graph multiplier and geometry-independent scalar comparator are
\[
 \Phi_{\mathcal C}(\{n_x\})
 =(1-\gamma\xi/N)^{-m}\prod_c[1-p+p(1-\xi/L)^{n_c}],
 \quad
 \Phi_{\rm sc}(m)=(1-\gamma\xi/N)^{-m}E(1-\xi K/N)^m.                \tag{5}
\]
The complete signed sum tested by their difference tends to zero in Hardy norm uniformly; the difference between ANY TWO admissible colorings does likewise. Fixed products with the same mask and shifts follow similarly, and the conjugate comparison for real xi uses all shores jointly. No substitution of numerical limiting weight into an unbounded total variation sum, no omission of residual visits, and no independence of spectral probes is asserted.

## 4. Genuine singleton sensitivity and exact limitation

For fixed u>0 and m/N→u, choose a simple support of m distinct selected labels meeting distinct coordinate blocks, with all labels assigned one color. This family is nonempty since k²~NL blocks are available and in each designated block any label can have the chosen color. Fix K=1 and real xi>0 small enough for its buffer. Formula (3) tends to e^{xi u}: the uniform random color misses the distinguished color with probability 1-1/q, and v^-m→e^{xi u}. For the EXACT SAME simple support, assign colors so occupancies differ by at most one (possible independently in its distinct blocks). Then n_c/L→u uniformly and (3) tends to 1. The Bernoulli (5) likewise has respective limits e^{gamma xi u} and exp[gamma(e^{-xi u}-1+xi u)], the latter being the scalar comparator limit by binomial-to-Poisson convergence and bounded factors. Thus unlike fine-label repetition-only excess deformation, this all-odd identity detects near-simple giant visits by spatial color organization, even when fine-label excess is zero.

This is a simultaneous family of signed constraints for arbitrary fixed colorings, not permission to choose one different coloring per summand. It gives no unconditional deletion of all giant simple graphs; such a deduction requires new separation or controlled inversion on the actual signed coefficient family. In particular no equality of primitive W6 and these frame graph sectors, no fixed-pin Sine2 law, and no canonical J2 evaluation is claimed. The result uses Gaussian frame geometry: obtaining native dynamical information requires choosing colorings exploiting actual long dynamics rather than merely frame redundancy.
