# Independent audit — sharp linear factorial and canonical transport; actual bare window

**Verdict:** PASS, with the original stated hypotheses and scope. No new fixed-literal conclusion.

## Exact linear hierarchy
Reviewed `twentieth-wave/spectral/sharp_linear_factorial_and_canonical_transport_rates.md`, SHA256 `dbf4ab029824146f8179fbe871a2530096ef987be5533d70f24258f6993578de`.

- At the sharp threshold the bad-moment exponents are at least k−1. For the mixed good/bad term take q=p/(p−k+1), θ=1−k/p; the resulting transport exponent is s−[k(s−1)+1]/p≥k−1. Terms containing multiple bad labels are bounded by BG^{k−1}+B^k; the cap branch k≤s+1 and endpoint s=1,k=2 are accounted for. The all-good term uses the displacement moment linearly, not a gratuitous nonlinear loss.
- The full canonical estimate is separate from local compact support convergence. The normalized kernel and its derivative have a uniform summable bin envelope from two integrations by parts for w and xw. Good mixed terms are controlled by weighted Hölder and the bad-bad term by ℓ² Young; the same sharp exponent condition applies globally. No limit of the canonical kernel is inferred merely from the local topology.
- Threshold failure examples and rate-optimal fixtures are sound: collapsed block M≈√N with lower source multiplicity q=N^α has background geometric sum zero in the specified band (m/(N−M)∈(1,2)); its original canonical contribution O(q^{-2}) differs from 8/3. The local k-cluster fixture has exact slope −(k−1)!ε. In the global two-clock fixture T=N/2, only m=3T survives, V=8(1+cos(3c/2)); at c=π/3 slope −12ε and e=ε/(2π2^{1/s}) for the normalized matching. This verifies optimal order, not a universal exact optimal constant.

Independent finite replay PASS: Python SHA256 `51e5d8ef7378e3894115beafb3cc563eb1e8df19abcfd97e9002f5c3e5ef7a54`, 72 exponent, 22 cap, 30 threshold failure, 81 local, 15 global, 16 collapse checks. Pinned Lean 4.33.1 SHA256 `e1a5a6cda59c9b91cf80d6bdd00d7d6875b26f648ecbe899ed03d5f2aa58a189`, exit 0, seven narrow kernels. These are finite scalar constituents, not a Lean formalization of the full asymptotic theorem.

## Actual bare all fixed local orders
Reviewed `twentieth-wave/spectral/native_bare_all_fixed_local_factorial_window.md`, SHA256 `0191c0d67c12998e2327e81b66da3c2329c53d04c179b1f33e381e9e495dd624`.

- TRACE1973 gives the *same* match with max displacement ≤Cu and RMS ≤Cu√(1+u)/√N. Consequently e_s^s≤C_s u^s(1+u)/N for s≥2. For each fixed k choose s>k−1 and η(s+1)<1 and a permissible source p. Thus u=N^{o(1)} covers every fixed order separately, without asserting uniform growing k. Pure weak convergence is also justified independently by averaged L1 translations of continuous compact tests.
- The exact bare multiplicity law truncates the valuation, with singleton correction only at l=0. The CRT construction of the uniform origin matches the 41-adic digits and mod5 independently; for each finite tooth window the local valuations eventually agree almost surely. All needed fixed moments are dominated by the geometric valuation tail, including the truncated exceptional tooth.
- With Z=1+v41(H), E Z=41/40 and E Z²=41·42/40². After division by spacing a=41/5, intensity is exactly one and ordered coincident distinct-label pair mass is 37/5. For d≠0 the simultaneous valuation tail is excluded above v41(d), giving the stated coefficient 42/5(1−41^{−1−v41(d)}). Periodic lifts and the origin offset give void probability (1−L/a)_+. The resulting arithmetic limit is manifestly not Sine₂. The transport result applies to shrinking t windows, never to the fixed τ in the problem.

Independent finite replay PASS: Python SHA256 `6f3f060d451c20a44296452016462abc8f6f3ca6a4e7ac3260c61be62f0c36f2`, 353220 multiplicity, 52 pair, 60305 CRT, 8 separation, 90 interval, 375 exponent checks. Pinned Lean 4.33.1 SHA256 `c33766a1b40b46a00763aa0415791af1fc8828d406569f64a7da7a9d1c6c8644` exit 0, seven narrow kernels, four report no axioms. The finite controls alone do not prove the dynamical limit.
