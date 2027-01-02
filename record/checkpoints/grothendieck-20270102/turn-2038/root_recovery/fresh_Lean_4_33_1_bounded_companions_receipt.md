# Fresh exact Lean4.33.1 bounded Std companions (after executor loss)

Official restored Lean v4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6 (verified release receipt in reconcile). Independently ran the three separate Std-only rational companions, 7 exports total, all standard axioms `[propext, Classical.choice, Quot.sound]`, no `sorryAx` in final logs. The original Mathlib sources remain unchanged and pending their own replay; these are explicit bounded algebra source companions, not claims of formalizing the analytic stationary theorem. The initial Std proof failures for two files are preserved as `.initial_failure.txt/.log`; exact propositions unchanged in final proof terms. The final harmless unused assumption warning is retained.
03b3d718458a3f8df6ec962b1e603ed7ebcec0fa506b1ef7b50295dd74732aeb  root_recovery/GaussianStationaryDegreeFiniteStd.lean
7c282bf10558e48bfd06d22cf832293c142cdaa9b1e15e9ce0801101984e5afb  root_recovery/LocalizedContactFilterFiniteStd.lean
74adc6c8ded033a722aaf546f6424cdc90c2828d4bd1da23566166d26e417599  root_recovery/StationaryWardFiniteStd.lean
f9d0f3a3ab9c899c397e1e55dec6084011ec839430d0e5e035dd227fafd1ac94  root_recovery/GaussianStationaryDegreeFiniteStd.lean.fresh.log
f8c3681c05877d7f414ed66d71c0a9c4d93b621742c1cdf588073fdb9afae0c4  root_recovery/LocalizedContactFilterFiniteStd.lean.fresh.log
9729330f8b0b36ded6c2a915b864d3f175dfdac3a20e20c8f42c35e28334c95a  root_recovery/StationaryWardFiniteStd.lean.fresh.log
