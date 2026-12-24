"""Reproduce the finite-dimensional checks with Python and NumPy."""

import numpy as np

p = np.array([0.9, 0.05, 0.05])
v = np.sqrt(p)
P = np.outer(v, v)
I3 = np.eye(3)
TOL = 2e-12


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=TOL, rtol=0)


def projector(x):
    return np.outer(x, x.conj())


def normalized(x):
    return x / np.linalg.norm(x)


def trace_norm(h):
    close(h, h.conj().T)
    return np.abs(np.linalg.eigvalsh(h)).sum()


def multiplier(theta):
    z = np.exp(1j * theta)
    q, h, _ = p
    a, b = 1 - h + h * z, q + 2 * h * z.conjugate()
    return np.array([[1, a, a.conjugate()], [a.conjugate(), 1, b],
                     [a, b.conjugate(), 1]])


def analytic_bounds(theta, lam):
    """Return the two analytic bounds and the physical recovery amplitudes."""
    phase = np.exp(1j * theta * np.array([0, -p[1], p[1]]))
    M = lam * projector((phase * v).conj())
    simple = trace_norm(P - M)
    check(simple <= 0.025 * theta**2, "Phase bound exceeded")
    lower = 2 * (1 - np.linalg.eigvalsh(M)[-1])
    u = normalized(v - (I3 - P) @ M @ v)
    amplitudes = phase * u.conj()
    upper = trace_norm(P - lam * projector(amplitudes.conj()))
    check(0 < lower <= upper + TOL and upper <= simple + TOL,
          "Inconsistent bounds")
    return lower, upper, amplitudes


def numerical_bracket(lam):
    """Evaluate two feasible points. The update needs no convergence theorem."""
    x = v
    for _ in range(7):
        values, vectors = np.linalg.eigh(lam.conj() * projector(x))
        C = projector(vectors[:, -1])
        lower = 2 * (np.vdot(x, P @ x).real - values[-1])
        H = P - lam * C
        upper = trace_norm(H)
        if abs(upper - lower) <= 1e-14:
            break
        x = normalized(x + (I3 - projector(x)) @ H @ x)
    check(abs(upper - lower) <= TOL, "Numerical bracket too wide")
    return lower, upper


def choi(kraus):
    """Normalized Choi matrix, in output then reference order."""
    n, m, d = kraus.shape
    vectors = kraus.reshape(n, m * d)
    return (vectors.T @ vectors.conj()) / d


def flag_kraus(W, amplitudes):
    # Fixing the discarded receiver index gives one Kraus operator.
    return (amplitudes[:, None, None] * W).transpose(1, 0, 2)


def raw_checks(d, lam, amplitudes, upper, lower, rng):
    """Compute with the actual clock, shift, Kraus operators and references."""
    I = np.eye(d)
    Z = np.diag(np.exp(2j * np.pi * np.arange(d) / d))
    X = np.roll(I, 1, axis=0)
    W = np.stack([I, Z, X])
    N = v[:, None, None] * W
    close(Z @ X, np.exp(2j * np.pi / d) * X @ Z)
    for i in range(3):
        for j in range(3):
            A = W[i].conj().T @ W[j]
            close(sum(K.conj().T @ A @ K for K in N), lam[i, j] * A)

    U = sum(np.kron(projector(e), A.conj()) for e, A in zip(I3, W))
    target = choi(flag_kraus(W, v))
    close(U @ target @ U.conj().T, np.kron(P, I / d))

    def check_recovery(D, structured=False):
        close(sum(K.conj().T @ K for K in D), I)
        # C_ij = Tr(W_i D*(e_ij) W_j^dagger) / d.
        rows = np.stack([D[:, i] @ W[i].conj().T for i in range(3)])
        rows = rows.reshape(3, -1)
        C = (rows.conj() @ rows.T) / d
        close(np.trace(C), 1)
        check(np.linalg.eigvalsh(C)[0] >= -TOL, "Compression lost positivity")
        composed = np.stack([K @ L for K in D for L in N])
        residual = target - choi(composed)
        rotated = U @ residual @ U.conj().T
        compressed = np.trace(rotated.reshape(3, d, 3, d), axis1=1, axis2=3)
        H = P - lam * C
        close(compressed, H.T)
        error = trace_norm(residual)
        reduced = trace_norm(H)
        check(lower <= reduced + TOL and reduced <= error + TOL,
              "Reference bound violated")
        if structured:
            close(C, projector(amplitudes.conj()))
            close(rotated, np.kron(H.T, I / d))
            close(error, upper)

    check_recovery(flag_kraus(W, amplitudes), structured=True)
    for rank in ((d + 2) // 3, d, 2 * d):
        shape = (3 * rank, d)
        G = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
        Q, _ = np.linalg.qr(G)
        check_recovery(Q.reshape(rank, 3, d))

    # The sampled determinant path uses the order ZX to XZ.
    start, end = Z @ X, X @ Z
    phase, floor = [], np.inf
    for s in np.linspace(0, 1, 65):
        A = (1 - s) * start + s * end
        phase.append(np.angle(np.linalg.slogdet(A)[0]))
        floor = min(floor, np.linalg.svd(A, compute_uv=False)[-1])
    angles = np.unwrap(phase)
    turns = (angles[-1] - angles[0]) / (2 * np.pi)
    close(turns, -1)
    close(floor, np.cos(np.pi / d))
    return turns, floor


def structure_checks():
    """Test a singular exact degrader and both sides of amplitude damping."""
    E = np.eye(3)
    ratios = [E, E[[1, 0, 2]] - projector(E[2]),
              E[[2, 1, 0]] - projector(E[1])]
    Q = projector(E[0])
    base = np.diag(1 / np.sqrt([3, 2, 2]))
    close(sum(ad.T @ Q @ ad for ad in ratios), E)
    isom = np.stack([A @ base for A in ratios])
    close(isom, isom.swapaxes(0, 1))
    close(sum(K.T @ K for K in isom), E)
    A, B = ratios[1:]
    close(np.linalg.norm(A @ B - B @ A), np.sqrt(2))
    close(Q @ (A @ B - B @ A), np.zeros_like(Q))
    for gamma in (0.25, 0.5, 0.75):
        R = np.array([[0, np.sqrt(gamma / (1 - gamma))], [0, 0]])
        T = np.diag([1, (1 - 2 * gamma) / (1 - gamma)])
        close(T + R.T @ T @ R, np.eye(2))
        check((np.linalg.eigvalsh(T)[0] >= 0) == (gamma <= 0.5),
              "Damping threshold mismatch")


def circuit_checks():
    """Every basis action, phase and carry in the three occupied branches."""
    for n in range(3, 10):
        d = 2**n
        for j in range(d):
            for flag in range(3):
                data = [(j >> k) & 1 for k in range(n)]
                phase = 1.0
                if flag == 1:
                    for k in range(n):
                        if data[k]:
                            phase *= np.exp(2j * np.pi * (2**k) / d)
                carry = [int(flag == 2)] + [0] * (n - 1)
                for k in range(n - 1):
                    carry[k + 1] ^= carry[k] & data[k]
                for k in reversed(range(1, n)):
                    data[k] ^= carry[k]
                    carry[k] ^= carry[k - 1] & data[k - 1]
                data[0] ^= carry[0]
                output = sum(bit << k for k, bit in enumerate(data))
                check(output == (j + int(flag == 2)) % d, "Incorrect shift")
                check(not any(carry[1:]), "Nonzero carry")
                close(phase, np.exp(2j * np.pi * j * int(flag == 1) / d))



def main():
    structure_checks()
    circuit_checks()
    rng = np.random.default_rng(1701)
    delta = np.sqrt(1 / 400)
    dominant = (v[0] - delta)**2
    radius = (np.sqrt(p[0] / p[1]) + 1) * delta / (v[0] - delta)
    shift = 2 * radius + radius**2
    check(dominant > 0.5, "Dominance margin lost")
    check(shift < np.cos(np.pi / 8), "Homotopy margin lost")
    print(f"Leading weight >= {dominant:.8f}, ratio error <= {radius:.8f}")
    print(f"Path perturbation <= {shift:.8f}, floor >= {np.cos(np.pi/8):.8f}")
    print("Errors divided by theta squared")
    print("    d    lower         numerical     upper         turns   min sigma")
    for d in (8, 9, 16, 23, 32, 64, 128, 256, 1024, 4096):
        theta = 2 * np.pi / d
        lam = multiplier(theta)
        lower, upper, amplitudes = analytic_bounds(theta, lam)
        lo, hi = numerical_bracket(lam)
        check(lower <= hi + TOL and lo <= upper + TOL, "Bounds disjoint")
        scaled = [z / theta**2 for z in (lower, min(hi, upper), upper)]
        row = f"{d:5d}    " + "  ".join(f"{z:.10f}" for z in scaled)
        if d <= 32:
            turns, floor = raw_checks(d, lam, amplitudes, upper, lower, rng)
            row += f"  {turns:4.0f}    {floor:.8f}"
        print(row)
    for bound in (lower, upper):
        check(abs(bound / theta**2 - 0.009) < 1e-8, "Large-d value off target")
    print("All checks passed.")


if __name__ == "__main__":
    main()
