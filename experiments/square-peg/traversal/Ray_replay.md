# What the ray count can distinguish

**Finite replay and regression tests for [L10](../../../lemmas/topology/L10-circumdisk-parity.md) and [L13](../../../lemmas/topology/L13-filled-square-parity.md).** The [supplied parity draft](supplied/Ray_Casting.md) uses a signed distance that is negative inside. Its square has vertices $A,B,C,D$ in counterclockwise order. The boundary holds $A,C,D$ at a contact, and $B$ must be strictly inside.

For an observer $O$ and viewing angle $\varphi$, let $P$ count covering square regions, $W$ count contacts, and $b$ indicate whether $O$ is inside the polygon. The question tested is whether $P+W\equiv b\pmod 2$. On the boundary, $N(X)$ counts admissible placements with either $A=X$ or $D=X$.

## Results

The [original script](supplied/ray_casting.py) reproduced the figures in section 5 of the draft. The [replay](ray_replay.py) checks extra properties on the same inputs. [Per-seed results](ray_replay.csv) include all controls.

| Measurement | Result |
|---|---|
| Accepted simple polygons with 3–7 vertices | 1,600 |
| Polygons dropped by the three-corner routine | 167 |
| Boundary samples with even $N(X)$ | 0 of 16,000 |
| Observer trials violating the identity | 0 of 19,200, with 0 skipped |
| Trials with at least one contact or covering square | 10,688 |
| Even boundary counts using $A$ alone | 11,436 of 16,000 |
| Identity failures when every contact counts regardless of $B$ | 5,166 of 19,200 |

The drop counter excludes failed polygon generation attempts. The four sampling groups each have 4,800 trials. Three groups prescribe 90°, 135° and 180°. The fourth uses integer pairs $(-u,v)$ with $1\le u,v\le30$ for the cosine and sine up to scale. This discrete group includes 162 more 135° trials. Its observers come from the fixed sampling box $[0,60]^2$. Each fixed-angle group also includes observers sampled inside and near an edge. Comparing failure rates across groups would mix angle and observer selection.

## A distinction parity loses

Among placements with $C$ on the boundary, let $W_{\rm in}$ and $W_{\rm out}$ count those with $B$ strictly inside and strictly outside, respectively. In all 19,200 trials their sum was even. Consequently, replacing one by the other **preserved every parity answer** even though the integer counts differed in **8,444 trials**. Ignoring $B$ altogether instead uses the sum, which explains why that control can fail.

Two small controls at $O=(1/2,-1/2)$ and $\varphi=90^\circ$ test the actual counts. Both give $P=b=0$.

| Counterclockwise triangle | $W_{\rm in}$ | $W_{\rm out}$ |
|---|---:|---:|
| $(-2,0),(5,0),(4,3)$ | 2 | 0 |
| $(-3,0),(3,0),(-9,4)$ | 0 | 2 |

To see the two candidate placements in each triangle, put $D=(x,0)$ and $A=(a,0)$. Then $C=(x,a-x)$ and $B=(a,a-x)$. In the first triangle, the upper edge at $C$ gives $a=1+3x/2$. In the second it gives $a=1+2x/3$. The right-angle condition $(a-1/2)(x-1/2)+1/4=0$ gives $x=0,1/6$ and $x=0,-1/4$, respectively. The roof rises from $C$ toward $B$ in the first triangle and falls in the second. The script checks the totals across all edge choices.

## Additional checks

- **Four sides per square.** From each recorded $(A,D)$ reconstruct the other two vertices. Require exactly the four records $(A,D),(B,A),(C,B),(D,C)$ once each. All 5,218 recovered squares across the polygons passed. The original divisibility test alone permits a repeated side to replace a missing one. The replay rejects this corruption and an unrelated fourth record. An entire missing orbit would escape this check.
- **Between samples.** Each returned piece projects to intervals on the edges holding $A$ and $D$. Cut each edge at all projected endpoints. On every open cell the list of contributing pieces is constant. Accumulate starts and ends together at a cut, then read the count immediately to its right. The count was odd on all 93,499 cells. A synthetic even interval of width $1/10{,}000$ must be detected. This check excludes cut points and depends on the supplied piece enumeration.
- **At 135°.** The region is the circumdisk. Compare the original coverage count to the number of recovered squares satisfying $|2O-A-C|^2 < 2|A-D|^2$. All 4,962 comparisons agreed. The test uses observers off the region boundary and shares the same square list.

The script does not enforce general-position condition 3 of the draft. It tests the contact case with $C$ on the boundary. It does not sample the other depth ratios in section 3 or establish the passage to arbitrary Jordan curves. The separate [arrowhead construction](supplied/Narrow_Arrowhead.md) illustrates why complete local ratio coverage can still leave the traversal disconnected.

## Reproduce

From this directory, run the unmodified script with Python 3.10+ and assertions enabled.

```sh
for seed in 1 2 3 4
do
    python3 -I supplied/ray_casting.py "$seed" 400
done
```

Running `python3 -I ray_replay.py` here regenerates the CSV using four worker processes. From the repository root, `python3 verification/check.py --suite traversal` does so in a disposable copy and compares it with the committed CSV.
