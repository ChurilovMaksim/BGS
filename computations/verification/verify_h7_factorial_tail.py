#!/usr/bin/env python3
"""Regression against omitting the positive infinite factorial remainder.

Directly tests the maintained H7 helper against an independent high-precision
exp-minus-finite-prefix expression. It does not certify the monodromy tail.
"""
if not __debug__:
    raise RuntimeError("The maintained H7 helper requires normal Python mode")

from pathlib import Path
import importlib.util
import json
from flint import arb, ctx

def require(condition, label):
    if not condition:
        raise ArithmeticError(label)

def main():
    source = Path(__file__).resolve().parent / "h7_scope/code/h7_multidisc_cert.py"
    spec = importlib.util.spec_from_file_location("maintained_h7", source)
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load H7 tail helper")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    ctx.prec = 640
    module.RHO = arb(6)/5
    alpha = arb.pi()*module.RHO/(2*arb(2).sqrt())
    count = positive = historical_rejections = 0
    for n in range(module.N_MAX + 1):
        z = alpha*n
        for m in range(1, module.K_MODES + 1):
            actual = module._fact_tail(z,m)
            true = z.exp()-sum((z**k/arb.fac_ui(k) for k in range(m)),arb(0))
            count += 1
            if n == 0:
                require(actual == 0 and true == 0, "zero argument")
                continue
            positive += 1
            require(true < actual, f"complete positive remainder: n={n}, m={m}")
            truncated = sum((z**k/arb.fac_ui(k) for k in range(m,m+41)),arb(0))
            require(truncated < true, f"negative old truncation: n={n}, m={m}")
            historical_rejections += 1
    cap = module.tail_report()
    require(cap["eps_hi"] < 9.65e-5, "old rounded one-step cap")
    print(json.dumps({"actual_helper_cases":count, "strict_positive_containment":positive,
                      "historical_truncation_rejected":historical_rejections,
                      "corrected_one_step_eps_hi":cap["eps_hi"],"scope":"one step only"},sort_keys=True))

if __name__ == "__main__":
    main()
