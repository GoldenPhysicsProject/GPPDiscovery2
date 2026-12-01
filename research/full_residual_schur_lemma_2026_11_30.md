# Full-residual Schur lemma: exact algebra and formalization target

**GPPDiscovery2, 2026-11-30.** This note isolates the operator algebra used by the first-prime residual certificate. It is a reusable Hilbert-space lemma, not a new positivity result for the Weil form.

## Statement

Let (H_L,H_H) be Hilbert spaces and let
[
Q=egin{pmatrix}A&B^*\B&Dend{pmatrix}
]
be bounded self-adjoint on (H_Loplus H_H), with (Dgedelta I) for some (delta>0). For a bounded (Z:H_L	o H_H), put
[
R=B-DZ,qquad S=A-B^*D^{-1}B.
]
Since (B=DZ+R), direct expansion gives
[
B^*D^{-1}B
=Z^*DZ+Z^*R+R^*Z+R^*D^{-1}R.
]
Thus, without any Galerkin assumption,
[
Sge A-Z^*DZ-Z^*R-R^*Z-delta^{-1}R^*R.
	ag{1}
]
If (Z) is a Galerkin solution in a trial subspace (F\subset H_H), then (R\perp F). Since (operatorname{ran}Z\subset F), (Z^*R=0), and (1) sharpens to
[
oxed{Sge A-Z^*DZ-delta^{-1}R^*R.}
	ag{2}
]
Positivity of the right-hand side is a sufficient condition for positivity of the full block operator (Q), not merely its finite compression.

## Why the full residual matters

The residual is (R=B-DZ) in the entire high space. Replacing it by a finite tail projection changes the theorem. The estimate (D^{-1}\le\delta^{-1}I) controls the full residual norm and is the only step in (2) that turns the exact identity into a finite sufficient bound.

The mixed terms in (1) cannot be dropped for an arbitrary trial map. The companion script constructs an exact rational Galerkin example and an exact rational non-Galerkin countercheck. All matrix identities and 2-by-2 semidefinite checks use fractions, not floating point.

## Exact test

Run:

```bash
python experiments/abel_prime_common_map/verify_full_residual_schur_identity.py
```

The script verifies:
- the exact expansion for (B^*D^{-1}B);
- Galerkin orthogonality and cancellation of both mixed terms;
- the residual penalty bound from (D^{-1}\le\delta^{-1}I);
- the failure of the mixed-term cancellation for a deliberately non-Galerkin trial map.

## Formalization target

A mathlib-ready theorem should be independent of zeta-specific definitions:

1. a positive bounded self-adjoint operator (D) with (D\ge\delta I);
2. the inverse order bound (D^{-1}\le\delta^{-1}I);
3. the exact residual expansion;
4. a Galerkin orthogonality hypothesis yielding (Z^*R=0);
5. the resulting operator inequality (2).

The inverse-order lemma and the residual expansion are separate reusable components. The Weil-specific obligations are proving the source operator is bounded/self-adjoint on the chosen domain, establishing the high-block lower bound, and rigorously enclosing the entries of the actual Schur matrix.

## Evidence boundary

**Exact algebraic regression test.** This does not compute any Weil matrix entry, certify a residual for the zeta source operator, prove positivity at a support width, establish all-width ARP, or prove RH. Those remain separate obligations.
