# Fixed-rank coherent Haar quantum return laws recover the complete multiplicity-intensity profile of any weak microscopic spectral limit

**Theorem.** Fix an integer r>=1. Let U_N be arbitrary deterministic N-dimensional unitaries with multiplicities (N>=r); use a single independent common uniform origin, and one independent Haar isometry V_N:C^r -> C^N, held fixed throughout all chronological detections. Along any weak rooted spectral subsequence X_N -> X and any further jointly convergent unmarked canonical secular lift, write Lambda for the invariant component label density of X and D for its invariant real escaped Stieltjes constant. Put d_r=E sum_{x distinct in X∩[0,1)} min(m_x,r), where m_x is its finite multiplicity. There is a uniquely identified limiting positive r-port return probability law mu_r on [0,infinity) for that joint lift. Its two endpoints are

    mu_r({0}) = E [((Lambda-1)^2+(D/pi)^2)/((Lambda+1)^2+(D/pi)^2)],
    ∫ u d mu_r(u) = d_r/r.                                      (A)

In particular the zero atom is absent iff Lambda=1 a.s. (the exact secular characteristic identity then forces D=0 a.s.); its criterion is independent of r. The finite first-return law is formed by actual coherent repeated misses of that same subspace, starting in the maximally mixed state on it, not by fresh independent apertures at each time. The true dimension-first full-space Hilbert--Schmidt survival plateau is 1-d_r, with uniformity over all further possible joint lift limits for a fixed point law X. Consequently the collection of fixed-rank monitored plateaus recovers the *entire multiplicity-intensity profile*: if d_0=0, then d_r-d_{r-1} is the intensity of distinct atoms of multiplicity at least r, and 2d_r-d_{r-1}-d_{r+1} is the intensity of atoms of multiplicity exactly r. Also lim_{r->infinity}d_r=E Lambda by monotone convergence. This is a fixed-r result, not uniform growing-rank control; the r limit in the last assertion is taken after all spectral and monitoring limits. No square-count UI, no simple spectrum or simple limiting process, no sine-mixture assumption, no actual native rank-r preparation assumed. It sharpens the scalar Kac endpoint theorem to genuinely noncommuting matrix-valued reflection/detection and recovers more than distinct intensity.

**Dependencies.** Exact scalar precedent `general_rank_one_quantum_Kac_return_law_density_and_distinct_intensity_endpoints.md` SHA256 `d2d0a23289435377b6ee14e33a60991d714816609b1e03014aca3761c9ef2879` (r=1). Maintained unmarked common-origin secular lift `common_origin_secular_lift_and_cauchy_escape.md` SHA256 `13a6e935f36312cc2c8cde34c130cb4d38ddd977993eb04394ea7ba629daa4ab`; automatic stationary canonical PV `general_stationary_canonical_stieltjes_principal_value_from_ergodic_Hilbert_transform.md` SHA256 `42362744071a723304f9cafc99fe146ca2e6641bbded067492c3813d17297118`. Finite Haar aperture marked field mechanism also appears in independently reviewed rank-r unmarked determinant transport, but below we prove the needed matrix-tail normalization directly. Classical finite quantum Kac, inner functions and winding are credited in the scalar precedent; new content is the general microscopic matrix endpoint/multiplicity identity. No external asymptotic theorem imported.

## 1. Exact finite matrix first-return law, zero-frequency normalization and finite Kac

Write V=V_N, P=V V*, Q=I-P, W=Q U_N*. For |z|<1 let

    G(z)=V*(I-zU_N*)^{-1}V, H(z)=2G(z)-I_r,
    B(z)=I_r-G(z)^{-1}=(H(z)-I_r)(H(z)+I_r)^{-1}.

The Hermitian part Re H=(H+H*)/2 is positive definite in the disk (compression of the diagonal Poisson kernel). In particular H+I_r is invertible and B is contractive, because

    I_r-B*B=4(H+I_r)^{-*}(Re H)(H+I_r)^{-1} >= 0.

Resolve I-zU_N*=(I-zW)-z V V* U_N*. Since V*W=0, V*(I-zW)^{-1}=V*. The resolvent renewal identity gives G=I_r+z[C(z)]G (or directly Woodbury), with C(z)=V* U_N*(I-zW)^{-1} V: indeed the resolvent identity R=R_W+z R_W V V*U_N*R yields G=I_r+z V*U_N*R V; alternatively R V=R_W V + z R_W V[V*U_N*R V], so multiply by V*U_N* and solve, yielding G=(I_r-zC)^{-1}. Thus

    B(z)=zC(z)=sum_{m>=1} b_m z^m,
    b_m=V* U_N* W^{m-1} V.                                      (1)

This is the actual matrix of first detection at date m after misses of the same P. The normalized probability of that first detection for initial mixed state P/r is p_m=||b_m||_HS^2/r. Telescoping the norm loss I-W*W=U_N P U_N* gives

    ||W^M V||_HS^2/r=1-sum_{m<=M}p_m.                         (2)

Let K=span{(U_N*)^k Ran V:k>=0}, the finite reducing cyclic subspace, with dimension d(V). Its orthogonal dark complement is U_N-invariant and W unitary there. On K the contraction W has spectral radius strictly less than one: if Ww=lambda w with |lambda|=1, equality of norms implies P U_N* w=0 and U_N*w=lambda w; then w is an eigenvector orthogonal to Ran V and its cyclic subspace, impossible. Thus W^M V ->0 and sum p_m=1. Separately telescope I-WW*=P to obtain the exact full-space trace loss

    N-||W^M||_HS^2=sum_{k=0}^{M-1}||W^k V||_HS^2
                  =r sum_m min(m,M)p_m.                       (3)

Let M->infinity. The bright restriction vanishes and the dark restriction retains N-d(V) dimensions, so sum m p_m=d(V)/r. For Haar V, d(V)=sum_{a distinct eigenvalue} min(multiplicity(a),r) a.s.: compress V to each orthogonal eigenspace; a Haar frame may be realized from an N×r iid standard complex Gaussian matrix F by V=F(F*F)^(-1/2), whose individual block row ranks are maximal a.s. Define

    mu_{N,r,V}=sum_{m>=1} p_m delta_{m/N},  mu_{N,r}=E_V mu_{N,r,V}.

These are probability laws with mean d(V)/(rN)<=1/r before averaging, hence uniformly tight. Equations (2),(3) read

    E_V||W^M V||_HS^2/r=mu_{N,r}((M/N,infinity)),
    N^{-1}E_V||W^M||_HS^2=1-r∫min(u,M/N)d mu_{N,r}(u).         (4)

All finite identities are exact, no rearrangement of raw unmonitored return amplitudes as probabilities. Matrix Parseval with one uniform origin gives for every s>0

    ∫exp(-2su)d mu_{N,r}(u)
       =E_{V,theta} tr_r[B(e^{-s/N+i theta})* B(e^{-s/N+i theta})], (5)

where tr_r is trace divided by r.

## 2. Joint local matrix marked field and bounded Cayley limit

Use shortest unfolded representatives x_j around the same uniform root, and the same orientation as the pinned scalar secular lift. For a_j the original eigenvalues and w=e^{2pi i(s_0+z)/N}, define k_j=(a_j+w)/(a_j-w). In the input eigenbasis g_{N,j}=sqrt(N) V*e_j is a vector in C^r. Then the local finite field equals

    H_N(z)=N^{-1}sum_j k_j(z) g_{N,j}g_{N,j}*
          = H_N^flat(z) I_r + N^{-1}sum_j k_j(z)(g_{N,j}g_{N,j}*-I_r).

For fixed unit vector x in C^r, Vx is a Haar unit vector in C^N. The exact centered Dirichlet covariance gives for arbitrary complex coefficients c_j

    E |x* sum_j c_j(g_{N,j}g_{N,j}*-I_r)x|^2 <= sum_j |c_j|^2.

Use complex polarization on each entry, with x equal to the finitely many unit vectors e_a and (e_a±e_b)/sqrt(2),(e_a±i e_b)/sqrt(2); this holds even if the c_j are complex (the form is sesquilinear, not assumed Hermitian). Cauchy--Schwarz yields

    E ||sum_j c_j(g_{N,j}g_{N,j}*-I_r)||_HS^2 <= C_r sum_j |c_j|^2. (6)

For example each off-diagonal entry is one half of a signed sum of the four normalized quadratic forms, hence a bound with absolute constant per entry; r is fixed. Conditional on the fixed spectrum and origin, retain labels |x_j|<=R. On any compact complex region with Im z>=h0>0, the omitted centered field is bounded in root-averaged square by C_{r,z}/R from (6), the cot kernel estimate |k_j(z)|/N<=C_z/(1+|x_j|) outside the retained range, and exact finite intensity one. Uniformity on smaller complex compacts follows from the analytic submean inequality after integrating a slightly larger region. No count second moment used.

For every fixed finite number of distinct indices, the joint fixed rows g_{N,j} converge to iid standard complex Gaussian vectors g_j in C^r, uniformly in label selection. This follows by the above Gaussian frame construction, since F*F/N->I_r in probability for fixed r and all such finite sets of rows have the same distribution. Tight local counts by exact first intensity allow restriction to at most K retained labels with error <=C R/K, then K->infinity. Marked local convergence including coalescing labels preserves independent Gaussian vectors for each point LABEL; their residues add. The unweighted lift is independent of the frame. Combined with (6) and the canonical joint secular lift, this proves local analytic convergence to

    H(z)=-(i/pi){ (H_X^PV(z)+D) I_r
                   + sum_(labels x in X) [g_xg_x*-I_r]/(x-z) }. (7)

The centered series converges conditionally in L^2 entrywise at a fixed nonreal point, since sum |x-z|^-2<infinity a.s.; its locally analytic increments off the poles converge absolutely by the reciprocal-square bound and finite first absolute Gaussian-matrix moment. This also supplies real analytic continuation between poles. On the upper half-plane Re H>=0 as the limit of finite Caratheodory fields, so H+I_r remains invertible with inverse norm<=1, and B=(H-I_r)(H+I_r)^-1 is contractive. It is analytic, stationary under joint translations of the marked field, and unitary at almost every real regular point (H=iY with Y Hermitian there). No singular-inner factor assumption. Broad vertical behavior from canonical PV and the density ergodic theorem is H_X^PV(ih) -> i pi Lambda in probability; the centered Gaussian mark correction has unconditional square norm <=C_r/h by (6)'s limiting independent analogue and finite intensity. Consequently

    H(ih) -> (Lambda-iD/pi) I_r in probability as h->infinity.  (8)

The joint unmarked lift may not be unique for nonergodic X; every considered further lift is valid. Bounded continuous test in (5), at z=i s/(2pi), therefore gives

    L_r(s)=lim_N∫exp(-2su)d mu_{N,r}(u)
          =E tr_r[B(i s/(2pi))* B(i s/(2pi))].                 (9)

By tightness and Laplace uniqueness, mu_{N,r} converges to a unique probability law mu_r along this lift subsequence. In (9) send s->infinity, using (8) and boundedness, to prove the zero-atom formula of (A). The exact unmarked characteristic identity E exp(itD-pi Lambda |t|)=exp(-pi|t|) implies D=0 when Lambda=1 a.s.; conversely the nonnegative ratio vanishes iff both Lambda=1 and D=0. As in the scalar precedent, every limiting lift obeys this, so the no-zero-atom condition is independent of the ambiguity in the lift law. For a fixed spectral weak subsequence the small-fractional-Heisenberg positive initial-port survival criterion is exactly

    lim_(eta downarrow 0) liminf_N E||W^{floor(eta N)}V||_HS^2/r=1
       iff Lambda=1 a.s.                                       (10)

Subsequence compactness and Portmanteau on [0,eta] and relatively open [0,eta) prove both implications, identical to the rank-one argument. The mean endpoint below is more delicate because noncommuting matrix pole residues need not give a predetermined phase change across each individual gap.

## 3. Matrix boundary spectral shift and stationary nonnegative derivative

Fix a realization of (7). For real regular t write H(t)=iY(t), Y Hermitian. The exact derivative in the spatial PV convention is

    Y'(t)=-(1/pi) sum_(point labels x) g_x g_x*/(x-t)^2 <=0,    (11)

with locally absolute convergence between support points. At a distinct atom a with multiplicity m_a, write

    Y(t)=A_a/(t-a)+Y_0(t), A_a=(1/pi)sum_(labels at a)g_xg_x*>=0,
    rho_a=rank A_a=min(m_a,r) a.s.                             (12)

The last equality uses full-rank independent Gaussian vectors at each cluster, and hence at all countably many support atoms almost surely. Y_0 is real analytic Hermitian near a, and its complex analytic extension is defined there. Let F(t)=Tr arctan(Y(t)), ordinary scalar arctan applied by Hermitian spectral calculus. Then |F(t)|<=r pi/2. For intervals off the poles,

    F'(t)=Tr[(I_r+Y(t)^2)^(-1)Y'(t)] <=0.                      (13)

This trace differentiation is valid without commuting Y,Y': use the holomorphic functional calculus for arctan on a small neighborhood of the bounded real spectrum at a regular t and cyclic trace to differentiate the resolvent; the resulting trace is Tr f'(Y)Y'. The inequality follows from the positive inverse and negative derivative.

At a pole a, F has the exact jump

    F(a+)-F(a-)=pi rho_a.                                     (14)

Proof: split C^r=ran A_a ⊕ ker A_a. For eps=t-a, the block on ran A_a is A_R/eps+O(1) with A_R positive definite. Weyl eigenvalue bounds show rho_a eigenvalues tend to +infinity for eps>0 and to -infinity for eps<0, and the remaining r-rho_a stay bounded. Those bounded eigenvalues converge as multisets to the eigenvalues of Y_0(a) compressed to ker A_a: for bounded spectral parameter lambda, the Schur complement characteristic determinant of the latter block tends uniformly on compact lambda sets to det(Y_0(a)|ker -lambda I), since the former inverse is O(eps). One may conclude the bounded-root convergence by small disjoint complex contours around these finitely many real eigenvalues (argument principle including multiplicity); Weyl already guarantees the correct total bounded-root count. Thus the finite arctan contributions have the same limit on both sides, while each diverging direction jumps by pi. This proves (14), regardless of noncommutation or rank deficiency. Empty component has F constant and no jumps.

The matrix B(t)=(iY(t)-I_r)(iY(t)+I_r)^-1 extends analytically through every pole. To see it, write B=I_r-2(H+I_r)^-1 and use the same decomposition: the inverse of the ran A block of H+I is analytic O(z-a); the kernel-block Schur complement approaches I+iY_0(a)|ker, invertible since Hermitian. Block inverse formula is analytic across a. Unitarity off poles then extends continuously at the pole. In particular the real matrix boundary path B_0(t) is locally smooth across the finitely many poles in any compact interval. Its nonnegative total phase derivative is

    j(t)=(1/i)Tr[B_0(t)* B_0'(t)] = -2 Tr[(I_r+Y(t)^2)^(-1)Y'(t)]
                                    = -2F'(t) >=0             (15)

at regular t. Here derivative of B=I-2(I+iY)^-1 gives 2(I+iY)^-1 iY'(I+iY)^-1, and B*=- (I-iY)^-1(I+iY); cyclic trace gives (15). Continuity extends j>=0 at each pole. For any deterministic endpoints a<b there is a.s. no support atom at the endpoints by stationarity and finite intensity. Integrating between poles, adding exact jumps (14),

    F(b)-F(a)=- (1/2)∫_a^b j(t)dt + pi sum_(x distinct in (a,b))rho_x. (16)

This gives integrability of the nonnegative integral even without derivative moment control: the jump sum <= total finite-intensity label count and |F|<=r pi/2. By stationarity of F and all marks, E F(b)=E F(a), and Tonelli applied to stationary j yields for b-a=1

    E j(0)=2pi E sum_(x distinct in [0,1)) min(m_x,r)=2pi d_r.  (17)

This bounded spectral-shift balance is the correct matrix replacement of the scalar one-winding-per-gap identity: individual matrix gap phase changes can differ, but the jump balance exactly records local residue ranks. No commuting matrix assumption, no eigenvalue transversal crossing assumption and no boundary derivative UI.

## 4. Positive Poisson boundary identity and exact first moment

Since each B entry is bounded analytic on the upper half-plane, its real and imaginary harmonic parts are Poisson integrals of their bounded boundary data (the standard bounded harmonic representation; no singular boundary mass). P_h(t)=h/[pi(t^2+h^2)]. Using stationarity of B_0 and the even convolution P_h*P_h=P_(2h), expand the matrix squared HS norm and take normalized trace:

    E tr_r[B(ih)* B(ih)] = Re E tr_r[B_0(0)* B(2ih)].          (18)

All Fubini steps bounded by unitarity/contractivity. Hence

    (1-E tr_r[B(ih)* B(ih)])/(2h)
       = E ∫ [1-Re tr_r(B_0(0)*B_0(t))]/[pi(t^2+4h^2)]dt.     (19)

The numerator is nonnegative because B_0(0)^* B_0(t) is unitary. As h decreases to zero the integrand increases pointwise. At each realization regular at 0, the limit of the same Poisson integral with height k is

    ∫ [1-Re tr_r(B_0(0)*B_0(t))]/(pi t^2) dt
       = lim_(k downarrow 0) [1-Re tr_r(B_0(0)*B(ik))]/k
       = j(0)/r;                                              (20)

by analytic continuation, d/dk B(ik)|_{k=0}=i B'_0(0), and Tr B_0(0)*B'_0(0)=i j(0). Almost surely 0 is regular since finite intensity. At no point did we need to dominate a random derivative; all integrands nonnegative and Tonelli/monotone convergence apply before moment control. Use (17),(19),(20), and the elementary positive Laplace identity (1-exp(-2su))/(2s) increases to u as s decreases to zero. Substituting s=2pi h in (9),

    ∫ u d mu_r(u)
       =lim_(s downarrow 0)(1-L_r(s))/(2s)
       = E j(0)/(2pi r)=d_r/r.                                (21)

This proves the second endpoint of (A), even if finite Kac moments escape to arbitrarily large rescaled clocks, and proves no hidden random count or inverse-gap moment prerequisite.

## 5. True monitored plateaus, simultaneous tomography and scope

For each fixed T>0, (4) and bounded continuous truncation u -> min(u,T) give, along a joint lift subsequence,

    lim_N N^{-1} E||W^{floor(TN)}||_HS^2=1-r∫min(u,T)d mu_r.

Send T to infinity and apply (21). Uniformity over all joint-lift limits of a fixed weak point law X follows without selecting an arbitrary subsequence by hand: if a T_j->infinity, N_j->infinity diagonal witnesses excessive survival, extract a further joint lift and mu_r limit; for any fixed T, the survival at T_j is <= that at T by contraction (for sufficiently large j), whose limit is the displayed value. Then T->infinity gives upper bound 1-d_r. Every lower subsequence is bounded below by the same plateau after dimension-first weak truncation, since E of min <=d_r/r. Therefore exactly

    lim_(T->infinity) limsup_N N^{-1}E||W^{floor(TN)}||_HS^2
     =lim_(T->infinity) liminf_N N^{-1}E||W^{floor(TN)}||_HS^2=1-d_r. (22)

In particular the r=1 plateau vanishes iff X is simple and its total label intensity is one, as before. Fixed-r zero plateau for r>1 means total intensity1 and all multiplicities <=r, a.s. in the stationary law, since 0<=sum_x[m_x-min(m_x,r)] has zero expected density iff no such excess occurs on any translated interval. If finite rank-r cyclic fractions converge to f_r, first-moment UI of mu_{N,r} holds iff f_r=d_r (apply finite mean f_{N,r}/r and bounded truncation, uniformly over weak lift cluster laws). The true Q-space compression differs in full HS normalized trace by at most r/N for M>=1, by splitting input into Ran Q and Ran P.

After evaluating the endpoint at each fixed r, d_r-d_(r-1)=E number of distinct atoms of multiplicity >=r in [0,1). Its successive difference yields exact multiplicity-r intensity; d_r increases to E sum_x m_x=E Lambda. This completely determines the intensity profile of positive integer multiplicities, not the whole process law or its correlations. Together with the rank-independent short survival criterion (10), it distinguishes component-density escape and multiplicity/intensity escape. It does NOT by itself imply unit Sine2, as the unit clock satisfies both endpoints for every r. No prepared rank-r native aperture is assumed; a transfer of arbitrary fixed increasing rank or actual BGS return estimates would require additional independent control. This proof generalizes the scalar positive monitoring mechanism, not the native short trace prefix or J2 evaluation.
