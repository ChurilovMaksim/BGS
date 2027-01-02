# Signed exceptional scalar pairing under unitary intertwining and time averaging: a sharp spectral criterion and counterexample

**Pure abstract theorem, no native BGS assumption or conclusion.** Consider a complex Hilbert space H (inner product conjugate-linear first), a unitary time evolution Q, an exact unitary self-adjoint involution V, two vectors a,f, and the rank-one exceptional scalar contraction

    Z_t = <f,Q^t a> overline{<f,V Q^t a>}.

The full quadratic form <Q^t a,V Q^t a> is real by self-adjointness, but the exceptional scalar need not be real. We give an exact necessary/sufficient criterion on the time-invariant subspace, a one-positive-spectral-measure quantitative sufficient criterion for a time-averaged scalar on general vectors, a sharp shared-atom formula, and explicit exact unitary counterexamples. These distinguish a full Parseval/Fourier-integral-operator intertwining from an exceptional root square form. Local FIO covariance or short-time averages by themselves do not establish the needed condition.

## 1. Algebraic root/functional form and invariant compression criterion

Write P_f=|f><f|, so P_f x=f<f,x>. Directly,

    Z_t = <Q^t a,V P_f Q^t a>.

Indeed the right side is <Q^t a,V f><f,Q^t a>, and V*=V. Hence

    Im Z_t = (1/(2i)) <Q^t a,[V,P_f] Q^t a>.                         (1)

In particular summing over a complete orthonormal frame of f gives the real full pair <Q^t a,V Q^t a>, but the individual signed term is exactly the commutator defect (1). This is also the precise root-square-form version. For a finite root set with nonzero complex weights β_x, let ν({x})=|β_x|², H=L²(ν), and f(x)=1/β_x. Then the signed functional ℓ(g)=Σ_x β_x g(x) equals <f,g>. If two exact root marks are a and Va, their exceptional signed scalar is (1); any unitary change of frame transports all objects and the commutator unchanged. A real complete frame quadratic is not a relation on this particular distinguished f.

Suppose V preserves the time-invariant subspace K=ker(Q−I), with orthogonal projector Π (e.g. VQ=QV, or VQV=Q^-1). For a∈K, time averaging cannot change Z_t at all. Since VΠ=ΠV, the relevant rank-one operator on K is Π P_f Π=P_{Π f}, and

    Im Z = (1/(2i)) <a,[V|_K,P_{Π f}] a>.                           (2)

The following are equivalent:

 (i) Z is real for every a∈K;
 (ii) [V|_K,P_{Π f}]=0;
 (iii) Π f=0 or Π f belongs to one of the two eigenspaces of V|_K (eigenvalue +1 or -1).

Proof: (i)↔(ii) by the complex polarization identity for the self-adjoint skew commutator divided by 2i. For nonzero x=Πf, P_x commutes with V iff span{x} is V-invariant; a self-adjoint involution has only eigenvalues ±1. The zero case is immediate. More quantitatively, with Π_± the parity components on K and x_±=Π_±Πf,

    ||[V|_K,P_{Πf}]|| = 2 ||x_+|| ||x_-||,
    |Im Z| ≤ ||a||² ||x_+|| ||x_-||.                              (3)

The equality of norms follows by writing the off-diagonal blocks of the commutator as ±2|x_+><x_-| and its adjoint, zero on their orthogonal complement. Thus this uniform-in-a bound is sharp. For a SPECIFIC a, the necessary and sufficient scalar condition is Im(<f_+,a_+> overline{<f_-,a_->})=0, which is much weaker than (iii) but still requires phase coherence information. A local FIO correspondence preserving the full Hilbert pairing or the parity map does not force any of these exceptional-vector conditions.

## 2. Exact time average and single-positive-measure sufficient theorem

Now suppose Q commutes with V and a need not be invariant. Let P_± be V's two parity projections, a_±=P_±a, f_±=P_±f. Let E_Q be the spectral projection-valued measure of Q on the unit circle. Use the finite complex measures

    ν_±(D)=<f_±, E_Q(D) a_±>,  c_±(t)=∫ z^t dν_±(z).

Since <f,Q^t a>=c_++c_- and <f,VQ^t a>=c_+−c_-,

    Im Z_t = -2 Im(c_+(t) overline{c_-(t)}).                         (4)

For T consecutive clocks starting at any integer R, exact averaging gives

    (1/T) Σ_(t=R)^(R+T-1) c_+(t) overline{c_-(t)}
       = ∬ (z bar w)^R K_T(z bar w) dν_+(z) d overline{ν_-}(w),
    K_T(ζ)=(1/T)Σ_(j<T) ζ^j,
    |K_T(ζ)|≤min(1,2/[T|1−ζ|]).                                     (5)

For fixed Q,a,f, dominated convergence for the finite product complex measures gives, as T→∞, uniformly in the chosen translate R (even R=R_T), the exact limit

    Σ_(z shared atoms of ν_+,ν_-) ν_+({z}) overline{ν_-({z})}.          (6)

Proof of uniformity: at z=w the kernel is identically 1; off diagonal its absolute value tends to zero with a bound independent of R. The product measure of the diagonal off its atoms is zero (by Fubini with total variation), and its atom masses are exactly the indicated products. The sums absolutely converge. In particular a sufficient and exact criterion for the averaged signed scalar to vanish is that the shared-atom sum in (6) is real; no shared atoms suffices. Shared atoms with nontrivial relative imaginary coherence are the exact obstruction. Neither the absolute autocorrelation profile nor its positive measure determines that coherence.

Here is the quantitative version using ONE positive spectral measure, varying with N if desired. Define

    μ=(1/2)(<f,E_Q(·)f> + <a,E_Q(·)a>).

The total variations |ν_±| are both dominated by μ: for every measurable set use spectral projection Cauchy–Schwarz and arithmetic-geometric mean, then sum over a finite measurable partition to obtain total variation dominance. If ||f||,||a|| are uniformly bounded, μ(Torus) is bounded by a fixed M_0. More generally one may use any positive common dominating measure with appropriate normalization. For R_0≥1 and T≥R_0, let

    q_μ(R_0/T)=sup_{z∈circle} μ({w : angular_dist(w,z)≤R_0/T}).

From (5), split the integral at this angular radius and use the exact geometric kernel envelope, obtaining

    |(1/T)Σ_(t=R)^(R+T-1) Im Z_t|
        ≤ 2 M_0 q_μ(R_0/T) + C M_0²/R_0.                           (7)

Constants independent of the window translate. Consequently if along a system sequence μ_N has uniformly small mass in windows of width any fixed R_0/T_N as N→∞ and T_N→∞, then the averaged exceptional signed scalar vanishes, by N→∞ then R_0→∞. In fact (5) with the actual parity-resolved measures can be stronger if one parity measure does not see the common atoms. This is a genuine sufficient spectral condition, not a consequence of local conjugation. It makes precise which extra spectral information is needed to exchange a complete quadratic orientation with one exceptional scalar.

An equivalent finite-dimensional operator formulation is obtained by the Cesàro average P_T=(1/T)Σ Q^-t P_f Q^t: the full signed average equals (1/(2i))<a,[V,P_T]a>. As T→∞, P_T→Σ_λ P_λ P_f P_λ in finite dimensions; commutation of that block diagonal operator with V is necessary and sufficient for reality for every a, by polarization. In each Q-eigenspace the term is the rank-one projector on P_λ f, so this occurs iff every nonzero P_λ f has definite V parity. These are exact sufficiency and obstruction statements, not bounds on an unknown FIO error. If the FIO intertwining is only approximate (operator norm ε on the vectors concerned), the exceptional scalar comparison additionally costs at most fixed constants times ε||f||²||a||² by Cauchy–Schwarz, and (7) still requires its spectral hypothesis.

## 3. Exact counterexample with physical swap and one common-origin periodic microscopic spectrum

Let dimension N=3L, L odd and tending to infinity. On C^N put the deterministic EXACT SIMPLE unitary U_N with eigenphases

    θ_(j,s)=(2π j+δ_s)/L,  j=0,...,L−1,
    (δ_0,δ_1,δ_2)=(0,π/2,2π/3).

All phases distinct. Under a single uniform common origin the unfolded point set is a shifted period-3 lattice pattern with within-cell positions (0,3/4,1), hence unit intensity and uniformly bounded counts on each fixed unfolded interval. It is not the sine process. U_N in the same diagonal basis is within O(1/N) in operator norm of the exact clock (θ^clock_(j,s)=(2πj+2πs/3)/L). Thus even exact simple spectra and strong count tightness do not preclude the following obstruction.

Take H=End(C^N⊗C^N) with normalized HS inner product <X,Y>=Tr(X*Y)/N². Let Swap be the physical exchange of the two Hilbert factors, V(X)=X Swap (an exact self-adjoint unitary), and Q=Ad(U_N⊗U_N). Then Q,V commute EXACTLY, because Swap commutes with U_N⊗U_N. This is the exact finite quantum interchange; it can also be represented as the usual relative parity Fourier/metaplectic operator, so no localization error is needed to obtain the obstruction. Let f=I and a=U_N^L⊗U_N^L. Both are norm-one and Q-invariant, as is Vf=Swap. Therefore every time average in (1) is identical to its original value. The full quadratic <a,V a>=Tr(Swap)/N²=1/N is real, while the exceptional scalar is exactly

    Z = p_L² overline{p_{2L}} / N^4,   p_m=Tr U_N^m.

Here p_L=L P_1, p_{2L}=L P_2 with P_j=Σ_s exp(i j δ_s). Direct calculation gives

    P_1=1/2+i(2+√3)/2,
    P_2=−1/2−i√3/2,
    Im(P_1² overline{P_2})=−2−√3.

So Im Z=−(2+√3)/(27 N) is nonzero for every N, and the scalar at the natural cubic normalization N^-3 is the fixed nonzero constant −(2+√3)/27. All vector spectral measures under Q here are exactly point masses at eigenvalue one. The local/full FIO interchange and exact time averaging and a one-common-origin density-one spectrum coexist with a nonvanishing signed cubic. There is no contradiction to the sufficient theorem (7), whose μ atom here is precisely the shared parity obstruction. This is an abstract unitary counterexample, not an assertion that the actual fixed native dynamics has this spectrum or obeys this perturbation.

For a counterexample whose normalized exceptional pairing itself stays of order one with norm-one vectors, use the same physical Q,V and f, and let S_±=(I±Swap)/2 (orthogonal physical projections). Take the exact unitary physical matrix a=S_++i S_- on C^N⊗C^N, considered as a vector in H. It is Q-invariant and norm one. The two parity overlaps are c_+=(N+1)/(2N), c_-=i(N−1)/(2N), so by (4), Im Z=(N²−1)/(2N²)→1/2. The complete pairing remains real. This version does not require the special product-of-powers choice of a, and the first example shows that even with that choice the natural cubic sign obstruction persists.

## 4. Correct scope for root and FIO applications

If an exact unitary intertwining transports a concrete root form to the above representation, it transports the exceptional vector too, and (1)–(7) apply. A signed scalar equality can legitimately be concluded under a checked parity-invariance/commutator estimate for that vector on the preserved time sector, or under the actual spectral anti-concentration/shared-atom condition of (5)–(7) for a genuine time average. Merely evaluating a complete Hilbert frame sum, or proving local kernel intertwining and a weak time-averaged classical correlation, does not verify either hypothesis. In the fixed native application with product powers and the exceptional identity mark, the relevant adjoint Q leaves those vectors invariant, so time averaging Q in this form is tautologically unable to eliminate their parity coherence. Establishing some different signed physical cancellation for the actual root-mark vector remains a separate BGS mathematical problem. No claim is made about the original native Sine2 law or canonical J₂.
