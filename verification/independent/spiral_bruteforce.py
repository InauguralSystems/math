"""Independent brute-force sanity check of the bent connector on the capped spiral,
experiments/square-peg/traversal/L12_joint.md, section 2.

Written from the text of the note alone. It shares no code with L12_joint.py and
uses a different method: floating-point sampling of ordered boundary pairs with an
analytic membership test in untwisted coordinates. It can refute the claim that
every weak chord's bent path misses z. It certifies nothing, and it does not test
the perturbation statement.

Run from anywhere with: python3 -I spiral_bruteforce.py   (needs NumPy)
"""
import numpy as np

b = 2.5
c = 0.55 + 0.55j
z = 0.77 - 0.05j
phi = np.pi / 4 - b * np.log(abs(c))      # untwisted angle of the returning arm

# On the cap the untwisted phase increases from 0 to phi. Tabulate radius against it.
u = np.linspace(0.0, 1.0, 200001)
cap = 1 + u * (c - 1)
cap_phase = np.unwrap(np.angle(cap)) - b * np.log(np.abs(cap))
cap_radius = np.abs(cap)
assert np.all(np.diff(cap_phase) > 0)
assert abs(cap_phase[0]) < 1e-12 and abs(cap_phase[-1] - phi) < 1e-9


def in_closed_domain(x, tol=0.0):
    """Closed region between the arms and under the cap. tol > 0 enlarges it."""
    r = np.abs(x)
    out = np.ones(x.shape, dtype=bool)                 # the tip itself belongs
    nz = r > 0
    xr, rr = x[nz], r[nz]
    phase = np.angle(xr * np.exp(-1j * b * np.log(rr)))  # untwist, principal angle
    slack = tol / rr
    radius = np.interp(np.clip(phase, 0, phi), cap_phase, cap_radius)
    out[nz] = (phase >= -slack) & (phase <= phi + slack) & (rr <= radius + tol)
    return out


def boundary(n_arm, s_max, n_cap):
    s = np.linspace(s_max, 0.0, n_arm)
    arm_out = np.exp(-(1 + 1j * b) * s)                # tip -> 1
    straight = 1 + np.linspace(0, 1, n_cap)[1:-1] * (c - 1)
    arm_back = c * np.exp(-(1 + 1j * b) * s[::-1])     # c -> tip
    return np.concatenate([arm_out, straight, arm_back])


def distance_to_segment(p, a0, a1):
    d = a1 - a0
    length2 = (d * np.conj(d)).real
    safe = np.where(length2 > 0, length2, 1.0)
    t = np.clip(np.where(length2 > 0, ((p - a0) * np.conj(d)).real / safe, 0.0), 0, 1)
    return np.abs(p - (a0 + t * d))


if __name__ == "__main__":
    assert in_closed_domain(np.array([z]))[0]
    G = boundary(1500, 15.0, 300)
    print(f"{G.size} boundary samples, distance from z to the samples "
          f"{np.abs(G - z).min():.4f}")
    for tol in (0.0, 2e-3):
        bent = straight = np.inf
        weak_pairs = 0
        where = None
        for i in range(G.size):
            P = G[i]
            Q = np.delete(G, i)
            d = Q - P
            keep = np.abs(d) > 1e-12
            Q, d = Q[keep], d[keep]
            weak = in_closed_domain(P + 1j * d, tol) & in_closed_domain(Q + 1j * d, tol)
            if not weak.any():
                continue
            Q, d = Q[weak], d[weak]
            weak_pairs += Q.size
            start = np.full_like(Q, P)
            bend = P + 0.5j * d                        # midpoint of the side P -> R
            dist = np.minimum(distance_to_segment(z, start, bend),
                              distance_to_segment(z, bend, Q))
            j = dist.argmin()
            if dist[j] < bent:
                bent, where = dist[j], (P, Q[j])
            straight = min(straight, distance_to_segment(z, start, Q).min())
        print(f"tolerance {tol}: {weak_pairs} sampled weak chords, "
              f"bent path stays {bent:.4f} from z "
              f"(closest at P={where[0]:.4f}, Q={where[1]:.4f}), "
              f"straight bases come within {straight:.4f}")
        assert bent > 0.017, "a sampled weak chord's bent path comes too close to z"
        assert straight < 0.005, "expected the straight bases to reach z"
    print("Sampling control only. No proof status changed.")
