"""Exact-rational regression test for the full-residual Schur identity.

This is a finite-dimensional algebra check, not a Weil-form computation.
It tests both the general residual expansion and the Galerkin cancellation.
"""
from fractions import Fraction as Q


def zeros(m, n):
    return [[Q(0) for _ in range(n)] for _ in range(m)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def matmul(A, B):
    assert len(A[0]) == len(B)
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), Q(0))
             for j in range(len(B[0]))] for i in range(len(A))]


def add(A, B):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(A, B)]


def sub(A, B):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(A, B)]


def scale(c, A):
    return [[c * x for x in row] for row in A]


def diagonal_inverse(d):
    return [[Q(1, x) if i == j else Q(0)
             for j, x in enumerate(d)] for i in range(len(d))]


def is_psd_2x2(A):
    # Exact Sylvester criterion for a symmetric 2x2 matrix.
    assert A[0][1] == A[1][0]
    return A[0][0] >= 0 and A[1][1] >= 0 and (
        A[0][0] * A[1][1] - A[0][1] ** 2 >= 0
    )


# D >= delta I, with an explicitly diagonal positive high block.
d = [Q(2), Q(3), Q(5)]
delta = Q(2)
D = [[d[i] if i == j else Q(0) for j in range(3)] for i in range(3)]
Di = diagonal_inverse(d)

# Two low directions coupled to three high directions.
B = [
    [Q(2), Q(1)],
    [Q(3), Q(-1)],
    [Q(4), Q(2)],
]
A = [[Q(100), Q(1)], [Q(1), Q(100)]]

# Galerkin trial space is the first two high coordinates.
# Solve P_F D Z = P_F B exactly; the last row is zero.
Z = [
    [B[0][0] / d[0], B[0][1] / d[0]],
    [B[1][0] / d[1], B[1][1] / d[1]],
    [Q(0), Q(0)],
]
R = sub(B, matmul(D, Z))
assert R[0] == [0, 0] and R[1] == [0, 0]
assert matmul(transpose(Z), R) == zeros(2, 2)

# Exact Schur complement and the residual-certified lower matrix.
S = sub(A, matmul(matmul(transpose(B), Di), B))
ZtDZ = matmul(matmul(transpose(Z), D), Z)
RtR = matmul(transpose(R), R)
C = sub(sub(A, ZtDZ), scale(1 / delta, RtR))

# Full identity: B*D^-1*B = Z*DZ + Z*R + R*Z + R*D^-1*R.
expanded = add(
    add(ZtDZ, matmul(transpose(Z), R)),
    add(matmul(transpose(R), Z),
        matmul(matmul(transpose(R), Di), R)),
)
assert matmul(matmul(transpose(B), Di), B) == expanded

# The Galerkin mixed terms vanish, and D^-1 <= delta^-1 I.
assert S == sub(A, add(ZtDZ, matmul(matmul(transpose(R), Di), R)))
assert is_psd_2x2(sub(S, C))
assert is_psd_2x2(S)
assert is_psd_2x2(C)

# Adversarial check: arbitrary Z need not be Galerkin-orthogonal.
Z_bad = [[Q(0), Q(0)], [Q(0), Q(0)], [Q(1), Q(0)]]
R_bad = sub(B, matmul(D, Z_bad))
assert matmul(transpose(Z_bad), R_bad) != zeros(2, 2)
full_bad = sub(
    A,
    add(
        add(matmul(matmul(transpose(Z_bad), D), Z_bad),
            matmul(transpose(Z_bad), R_bad)),
        add(matmul(transpose(R_bad), Z_bad),
            matmul(matmul(transpose(R_bad), Di), R_bad)),
    ),
)
assert full_bad == S

print("PASS: exact full-residual Schur expansion.")
print("PASS: Galerkin orthogonality cancels both mixed terms.")
print("PASS: D^{-1} <= delta^{-1} I gives the residual penalty.")
print("PASS: arbitrary trial maps retain mixed terms; omitting them is invalid.")
print("Scope: finite-dimensional rational algebra only; no Weil source matrix,")
print("infinite-dimensional operator domain, interval enclosure, ARP, or RH.")
