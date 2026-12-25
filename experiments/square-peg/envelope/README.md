# An interior region missed by eligible chords

![Seven-sided polygon with an excluded observer rectangle and enclosing boxes](Envelope_Map.png)

Read the [hypotheses and argument](Envelope_Notes.md) before interpreting the image. The orange chord reaches one interior point. The rectangle tests whether any eligible chord can reach a different set of points. It was chosen after inspecting the unperturbed bounds.

| Allowed coordinate error | Cases retained out of 196 | Relaxed boxes reaching the region | Conclusion |
|---|---:|---:|---|
| 0 | 94 | 0 | Excluded |
| 0.0005 | 96 | 0 | Excluded under the enclosure assumptions |
| 0.001 | 100 | 2 | Inconclusive |

Run `python3 Envelope_Check.py --csv` and then `python3 verify_envelope.py`. The second script uses constraint-line intersections and checks all 588 cases. Compare the [box data](Envelope_Boxes.csv) and [recorded output](Envelope_Results.txt). These calculations do not certify the topological inference in [L12](../../../lemmas/topology/L12-eligible-chord-sweep.md) or the stronger location claim in [L13](../../../lemmas/topology/L13-filled-square-parity.md).
