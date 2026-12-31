# Sparse true unmonitoring and exact symmetric dressed-echo access to the signed Half trace

**Scope.** True actual sparse block replacement of the monitored K by a literal uncompressed unitary block, with signed o(N) cost from existing actual Frobenius survival. It gives legal access to an actual folded deformed-holonomy echo average, not ordinary Kraus dephasing and not the full Half result.

Use U₂=Q⊗Q, K=P U₂P on the sharp actual aperture, tape-swap S commutes P,U₂, and the true survival bound from TRACE2619 on the appropriate all-traceless invariant space: ||K^a||_F²,||(K*)^a||_F²≤C N^{2−c_*} for proportional a. Projection losses g_t=(I−P)U₂ K^t, g'_t=(I−P)U₂* (K*)^t satisfy exact squared-loss telescopes. Use h~N on compact positive band.

## 1. Exact unmonitoring of one contiguous short block

For ℓ=o(N), h−ℓ proportional N, the exact difference in ran P is

    P U₂^ℓ P−K^ℓ=Σ_{j=0}^{ℓ−1} P U₂^{ℓ−1−j}(I−P)U₂ K^j

(last term zero). Split neighboring K^{h−ℓ}=K^a K^b at any central placement a+b=h−ℓ. In signed trace each term factors by Hilbert--Schmidt Cauchy into right forward loss ||g_{b+j}||_F and left

    ||(I−P)(U₂*)^{ℓ−1−j}(K*)^a||_F.

The latter bounded by Σ_{p<ℓ−1−j}||g'_{a+p}||_F via exact reverse telescope comparing (U₂*)^k(K*)^a to (K*)^{a+k}, whose endpoint lies P. Let D_R,D_L be adjacent original forward/reverse squared loss sums over the relevant ℓ dates. Each left ≤sqrt(ℓ D_L), sum right≤sqrt(ℓ D_R), so error ≤ℓ sqrt(D_L D_R). Average admissible splits over O(N) a choices, each original loss date counts ≤ℓ; their total squared loss after cN ≤||K^{cN}||_F² and analog reverse. Find a split with D_R+D_L≤Cℓ N^{1−c_*}. Cyclic trace and S commutation mean the compared quantity independent of a. Therefore

    |Tr(S K^h)−Tr(S K^{h−ℓ} P U₂^ℓ P)|≤C ℓ² N^{1−c_*}.

In particular any actual O(log N) contiguous block may be unmonitored at signed o(N) cost. This is not a substitution for the whole h clock or claim of tiny operator-norm perturbation. Independent analytic PASS, including orientations and central average.

## 2. Legal symmetric conjugation of the uncompressed block

Let E_l=Ad H_l⊗Ad H_-l actual deformed mixed holonomy, exact covariance U₂ E_l U₂*=E_{L l} in consistent sign, S E_l S=E_-l. Put X=K^{h−ℓ}, A=S U₂^ℓ, D_l=E_l−I normal. The exact identity

    (E_l* A E_l+E_l A E_l*)/2−A
      =(D_l* A D_l+D_l A D_l*)/2−(D_l*D_l A+A D_l*D_l)/2

cancels FIRST-order defects. The original signed trace equals Tr X A up to §1. Split X cyclically K^a K^b with both exponents proportional N as above. The first two quadratic defect terms factor by Frobenius products of D_l K^b and D_l (K*)^a (D_l and D_l* norms on a vector equal, unitary). For D_l*D_l A use D_l A=A D_{−L^{−ℓ}l} (A*E_l A=E_{−L^{−ℓ}l}); for A D_l*D_l use D_l A*=A* D_{−L^ℓl}. These shifted marks are in a fixed polynomial label box for ℓ=O(logN), so the genuine all-horizon log+boost defect estimates apply uniformly. Average over the same central splitting and use the forward/reverse true survival at proportional exponent. Each quadratic trace error ≤C N^{1−c_*} polylog(N)=o(N) for any such l; deterministic average over l retains the bound. Unsymmetric conjugation alone would have linear errors not controlled at this scale.

Exact covariance and folding give

    (E_l* A E_l+E_l A E_l*)/2
      = S [E_-l* E_{L^ℓ l}+E_-l E_{L^ℓ l}*]/2 · U₂^ℓ.

Thus actual signed Half trace can use one short uncompressed block, symmetrically twirled by actual deformed marks, with o(N) signed cost:

    Tr(S K^h)=Tr(K^{h−ℓ} S B_echo U₂^ℓ)+o(N),
    B_echo=(1/2) E_l^{sampling}[E_-l* E_{L^ℓ l}+E_-l E_{L^ℓ l}*].

Here the expectation is any fixed chosen deterministic sampling over a fixed polynomial label box, not an ensemble replacement of U. Independent analytic PASS including shifted defect signs, symmetric cancellation, exact block loss and central placement.

This is a genuine allowed echo insertion, distinct from the ordinary relative-character Kraus-selected interpolation L_P. It does not show B_echo small on the actual long surviving complement, or recover the ordinary twirl from the deformed one. Remaining precise goal is a sign-sensitive native mixed echo estimate or controlled ordinary dephasing anomaly. Existing broad first design does not bound correlated products with terminal matrices depending on the same label. Neither Half nor full J₂ is closed.
