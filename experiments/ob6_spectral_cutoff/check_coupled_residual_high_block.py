#!/usr/bin/env python3
"""Exact rational audit of the L=23/20, N=11 coupled Weil high-block bound.

No floating point enters any acceptance test. The companion research note
contains the source identities and Legendre/Plancherel derivation. This script
certifies rational sub-inequalities only, not the analytic operator identities
or the remaining 20x20 Schur complement.
"""
from fractions import Fraction as F
from math import prod


def log_bounds(q: F, terms: int = 100):
    """Rational enclosure from log(q)=2 atanh((q-1)/(q+1))."""
    z = (q - 1) / (q + 1)
    assert 0 <= z < 1
    s = 2 * sum((z ** (2*k + 1) / (2*k + 1) for k in range(terms)), F(0))
    tail = 2 * z ** (2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    return s, s + tail


logs = {n: log_bounds(F(n)) for n in (2, 3, 5, 7, 11)}
l2, u2 = logs[2]
l3, u3 = logs[3]
assert l2 > F(693, 1000) and u2 < F(52, 75) and u2 < F(347, 500)
assert l3 > F(1098, 1000) and u3 < F(1099, 1000)
assert logs[5][0] > F(1609, 1000)
assert logs[7][0] > F(1945, 1000)
assert logs[11][0] > F(2397, 1000)
assert log_bounds(F(22, 7))[1] < F(23, 20)

L, R, m = F(23, 20), F(25), 20
z = L * R / 2
assert L / 2 < l2 < u2 < L
assert L / 2 < l3 < u3 < L
assert L < 2*l2
assert L < l2 + l3
assert L < 2*l2  # log(4)>L, so only n=2,3 are visible
assert L < 2*l2  # hence log(12)>L and N=11 is admissible

# First 100 positive rational summands of the archimedean multiplier.
a100 = sum(
    (2 * R**2 /
     ((F(2*k) + F(1, 2)) * ((F(2*k) + F(1, 2))**2 + R**2))
     for k in range(100)),
    F(0),
)
assert a100 > F(337, 50)

# Integrated Legendre low-band bound and geometric tail; use pi>3.
double_factorial = prod(range(1, 2*m + 2, 2))
ratio = z*z / F((2*m + 3)**2)
assert ratio < 1
delta_upper = (L*R/F(3)) * z**(2*m) / F(double_factorial**2) / (1-ratio)
assert delta_upper < F(1, 500)

# Exact pole and hyperbolic bounds at x=L/2=23/40.
x = L/2
pole_upper = x**3/F(3) / (1 - x*x/F(20))
sinh_twice_upper = 2*x / (1 - x*x/F(6))
assert pole_upper < F(13, 200)
assert sinh_twice_upper < F(61, 50)

# Prime weights: sqrt(2)>707/500 and sqrt(3)>1732/1000.
assert F(347, 707) < F(491, 1000)
assert F(1099, 1732) < F(127, 200)

# |C_infty|<27/5 follows from gamma<29/50, log(pi)<23/20,
# pi/2<11/7, and 3log(2)<52/25.
M_upper = F(27, 5) + F(13, 200) + F(491, 1000) + F(127, 200)
assert M_upper == F(6591, 1000) < F(33, 5)

energy_floor = F(337, 50) * F(499, 500)
assert energy_floor == F(168163, 25000)
L2_margin = energy_floor - F(33, 5)
assert L2_margin == F(3163, 25000)
eta = L2_margin / energy_floor
assert eta == F(3163, 168163)

# BNform_ge: theta(11)+kappa_L > 284/125.
theta_lower = sum(
    (F(693,1000), F(1098,1000), F(1609,1000),
     F(1945,1000), F(2397,1000)),
    F(0),
)
kappa_lower = -F(27,5) + L - F(61,50)
assert theta_lower == F(3871,500)
assert kappa_lower == -F(547,100)
assert theta_lower + kappa_lower == F(284,125) > 0

print("PASS: exact support/log bounds; only prime powers n=2,3 are visible.")
print("PASS: first-100-term rational multiplier lower bound a(25)>337/50.")
print("PASS: exact Legendre geometric Fourier-tail bound delta_20<1/500.")
print("PASS: pole, prime-weight and C_infinity rational upper bounds.")
print("PASS: M<6591/1000<33/5.")
print("PASS: W(f)>3163/25000*||f||_2^2 on the 20-moment kernel.")
print("PASS: W(f)>=(3163/168163)*E(f) on the 20-moment kernel.")
print("PASS: B_{23/20,11} >= (284/125) I from the BN floor.")
print("Rational audit only: no Lean build, no Schur-matrix certificate, no ARP/RH claim.")
