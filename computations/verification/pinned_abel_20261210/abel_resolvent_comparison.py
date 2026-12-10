#!/usr/bin/env python3
"""Independent finite checks of the all-time Abel comparison on adjoint matrices."""
import json
import numpy as np


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def unitary(rng, n):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return np.linalg.qr(z)[0]


def resolvent_abel(u, q):
    n = len(u)
    operator = np.kron(u.conj(), u)
    resolvent = np.linalg.solve(np.eye(n * n) - q * operator, np.eye(n * n))
    return (1 - q * q) * np.linalg.norm(resolvent, "fro")**2 / n**2


def poisson_abel(u, q):
    w = np.linalg.eigvals(u)
    return float(np.mean((1 - q * q) / np.abs(1 - q * w[:, None] * w.conj()[None, :])**2))


def replay():
    rng = np.random.default_rng(20261210)
    checked = 0
    worst_identity_error = 0.0
    for n in (2, 3, 5, 7):
        for s in (0.25, 1, 3):
            q = np.exp(-2*s/n)
            e = np.linspace(-1, 1, n)
            for style in ("regular", "scalar", "two_clusters"):
                v = (
                    unitary(rng, n) if style == "regular" else
                    np.eye(n) if style == "scalar" else
                    np.diag(np.exp(1j * np.where(e < 0, 0, 0.01)))
                )
                for strength in (0, 0.0625, 0.125, 0.25):
                    b = unitary(rng, n)
                    u = ((b * np.exp(1j * strength * (1-q) * e)) @ b.conj().T) @ v
                    A, B = resolvent_abel(u, q), resolvent_abel(v, q)
                    error = max(abs(A-poisson_abel(u, q)), abs(B-poisson_abel(v,q)))
                    worst_identity_error = max(worst_identity_error, error)
                    require(error < 2e-10, "adjoint/Poisson exact identity, finite floating replay")
                    delta = 2*q*np.linalg.norm(u-v, 2)/(1-q)
                    require(delta < 1 and (1+delta)**(-2)-1e-11 <= A/B
                            <= (1-delta)**(-2)+1e-11, "multiplicative bounds")
                    checked += 1
    print(json.dumps({"cases": checked, "worst_floating_disagreement": worst_identity_error,
                      "scope": "finite independent floating replay of exact identities and inequalities"}))


if __name__ == "__main__":
    replay()
