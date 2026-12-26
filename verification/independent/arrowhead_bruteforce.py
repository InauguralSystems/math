"""Independent brute-force sanity check of the circular connector on the arrowhead,
experiments/square-peg/traversal/Connector_criterion.md, section 2.

Written from the text of the note alone. It shares no code with
arrowhead_connector.py. Floating-point sampling of ordered boundary pairs. It can
refute the claim that every weak base misses the observer box with the connector
K(s) = s/(s - (1 - s)(15 - 4i)). It certifies nothing, and it does not test redraws.

A hit at z means (z - Q)/(z - P) lies on the ray through 15 - 4i. The script
reports how far the phase of that ratio stays from the phase of 15 - 4i.

Run from anywhere with: python3 -I arrowhead_bruteforce.py   (needs NumPy)
"""
import numpy as np

V = np.array([-1 + 0j, 0 + 6j, 1 + 0j, 0 + 12j])      # counterclockwise
c = 15 - 4j


def in_closed_arrowhead(x, tol=1e-9):
    """Union of the two closed triangles sharing the edge from (0,6) to (0,12)."""
    def triangle(p, a, b, d):
        s1 = (np.conj(b - a) * (p - a)).imag
        s2 = (np.conj(d - b) * (p - b)).imag
        s3 = (np.conj(a - d) * (p - d)).imag
        return (((s1 >= -tol) & (s2 >= -tol) & (s3 >= -tol))
                | ((s1 <= tol) & (s2 <= tol) & (s3 <= tol)))
    return triangle(x, V[0], V[1], V[3]) | triangle(x, V[1], V[2], V[3])


if __name__ == "__main__":
    n = 900
    pts = np.concatenate([V[i] + (V[(i + 1) % 4] - V[i]) * np.linspace(0, 1, n, endpoint=False)
                          for i in range(4)])
    P, Q = pts[:, None], pts[None, :]
    d = Q - P
    weak = ((np.abs(d) > 1e-12)
            & in_closed_arrowhead(P + 1j * d) & in_closed_arrowhead(Q + 1j * d))
    print(f"{pts.size} boundary samples, {int(weak.sum())} sampled weak chords")
    for z in (8j, 0.001 + 8.001j, -0.001 + 8.001j, 0.001 + 7.999j, -0.001 + 7.999j):
        ratio = (z - Q) / (z - P)
        circular = np.abs(np.angle(ratio / c))[weak].min()
        straight = np.abs(np.abs(np.angle(ratio)) - np.pi)[weak].min()
        print(f"z = {z}: circular connector stays {circular:.4f} rad from a hit, "
              f"straight base within {straight:.5f} rad")
        assert circular > 0.01, "a sampled weak base nearly hits with the circular connector"
        if z == 8j:
            assert straight < 1e-3, "expected a straight base through the center"
    print("Sampling control only. No proof status changed.")
