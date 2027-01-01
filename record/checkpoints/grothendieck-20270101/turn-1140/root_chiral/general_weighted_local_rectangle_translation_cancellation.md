# Weighted local rectangle cancellation by exact finite-group translation averaging

**General exact lemma, intended quantitative interface for the actual anti-periodic difference fiber.** This does not cancel the original positive pressure (H/2), identify a physical normalized operator, or prove native signed Half. It removes the need to compare a full h-time positive amplitude with flat Haar: local conditional comparisons and nearly factorized translated actions suffice. No independent orbit draws are assumed.

Let G be any finite abelian group with uniform probability m. Let a:G→(0,∞) and f:G→U(1). For j=1,…,J choose a finite set Q_j, with probability ν_j (uniform is enough), and translations u_{j,q}, v_j, w_j∈G. The local shift distribution s_j is the displacement u_{j,q}+s v_j+t w_j, with q∼ν_j, s,t independent fair bits. Put A_j(x;s_j)=a(x+s_j)/a(x), F_j(x;s_j)=f(x+s_j)/f(x).

Assume all local ratios B_j^−1≤A_j≤B_j uniformly in x and local choices. Suppose the four-point phase mismatch satisfies

    E_{q∼ν_j} | f(x+u_{j,q}+v_j+w_j) f(x+u_{j,q})
               conj f(x+u_{j,q}+v_j) conj f(x+u_{j,q}+w_j) −1 |² ≥ ρ_j

uniformly in x. Set δ_j=ρ_j/(32 B_j²). Suppose also uniform multiplicative factorization with relative error η<1/2, for every x and tuple of these local translations:

    | a(x+Σ_j s_j)/(a(x)Π_j A_j(x;s_j))−1 |≤η,
    | f(x+Σ_j s_j)/(f(x)Π_j F_j(x;s_j))−1 |≤η.

Then the actual weighted phase average satisfies

    |E_m a f| / E_m a ≤ [exp(−Σ_j δ_j)+3η]/(1−η).              (1)

Proof. For four unit complex numbers f_i with weights b_i>0, write p_i=b_i/Σb_i, c=Σp_if_i, choose ω=c/|c| if nonzero else arbitrary unit phase. Directly

    1−|c|=(1/2) Σ_i p_i |f_i−ω|²
            ≥(min_i p_i /8) | f_11 f_00 conj(f_10 f_01)−1 |².

The bound uses triangle telescoping after replacing each unit entry by ω (the mixed product of four ω/ω-bar is 1) and Cauchy with four terms. This remains true when c=0. Multiplying by the total mass and averaging the q-grid shows

    |E_{s_j} A_j F_j| ≤ E_{s_j} A_j − (1/32) B_j^−1 ρ_j
                     ≤ (1−δ_j) E_{s_j} A_j.

The coefficient 1/32 accounts for averaging four bits; no independence between the actual dynamic coordinates of x is needed. Given x the external shift labels s_j are independent mathematical averaging choices. The two relative factorization bounds give

    |E_s a(x+Σ s_j) f(x+Σ s_j)|
      ≤ a(x) Π_j E_{s_j} A_j [Π_j(1−δ_j)+3η].

Also E_s a(x+Σ s_j)≥(1−η) a(x)Π_j E A_j. Integrate over x and use uniform translation invariance for each fixed tuple. This gives (1), with 1−δ≤exp(−δ).

Localized orbit mechanism: suppose phase and log amplitude are sums over a cyclic h-time linear toral orbit, of a uniformly Hölder potential (centers may depend on time). If local shift trajectories have two-sided exponential tails away from their block centers, with height at most polynomial in N and blocks separated by C log² N, then at each date all but one nearest block shift have total torus norm O(exp(−c log² N)) (times polynomial). The difference between the combined potential increment and sum of separate block increments is bounded by the Hölder modulus times the sum of small shifts' Hölder powers, even when the nearest shift is large; sum over h dates. For phase potential multiplied by N and the log-amplitude potential N Im ψ with uniform O(τ) norm this yields η=O(exp(−c' log²N)) on h∼N. Each individual shift has O(log N) affected dates, plus summable tails, so B_j≤exp(C τ log N)=N^{Cτ} for the actual small-amplitude potential, provided the uniform Holder bound is established. A grid of such localized shifts approximating the torus in the block center turns a Haar L² mixed phase mismatch bound into uniform-in-x ρ_j; the required mesh depends only on the established modulus. No factorization in the base x distribution is used. If a positive fraction of h dates has center separation giving ρ_j≥N^−c with c<1 (including B_j loss), select J≥c h/log²N of these, so Σδ_j grows as a positive power, and (1) gives arbitrary fixed inverse-power relative cancellation. This is a relative weighted bound, not an absolute bound after the exponentially large historical pressure factor: the actual unitary or an exact pressure-zero Gram/transfer normalization remains required.

