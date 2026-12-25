# A81 · The parity question on one loop of chords

Status: Proof draft

**One open statement.** Suppose a positively traversed Jordan curve has no inscribed square in any order. On the loop below, prove independently that the zero-defect side count $S$ and the diagonal count $D$ failing the right-vertex angle test satisfy
$$
                              S=D\pmod 2.                         \tag{1}
$$
It suffices to obtain this for **one** choice of three distinct support points on each such curve. The deduction below gives $S+D=1$ for **every** choice under the same hypothesis. Thus (1) would prove the square peg conjecture. This is an equivalent formulation of the unresolved step. We have no proof of (1) and no evidence that the reformulation is easier.

## 1. What is counted

Let $p$ have period one and let $\Omega$ be the interior. A support point lies on the boundary of the convex hull. Choose three support times $a<b<c<a+1$. Such a choice exists since the hull has interior and its extreme points belong to the curve. In the ordered chord cylinder use straight segments in **time coordinates** between
$$
 \begin{aligned}
 (a,b)&\longrightarrow(a,c)\longrightarrow(b,c)\longrightarrow(b,a+1)\\
      &\longrightarrow(c,a+1)\longrightarrow(c,b+1)
                           \longrightarrow(a+1,b+1).
 \end{aligned}
$$
Both clocks wind once, the endpoints stay distinct and at least one is always supported.

Label the geometric square $U,P,Q,R$ counterclockwise. Only contacts with $U,P,Q$ on the curve and $R$ strictly inside are counted. Run the same loop three times. The formula in the last column gives the point tested for boundary contact.
$$
 \begin{array}{c|c|c}
 \text{count}&\text{prescribed ordered chord}&\text{tested point}\\\hline
 x&UP&Q=P+i(P-U)\\
 z&PQ&U=P+i(Q-P)\\
 y&UQ&P=U+(1-i)(Q-U)/2
 \end{array}
$$

At a boundary vertex $B$ choose a continuous real argument of $Z-B$ on $\overline\Omega\setminus\{B\}$. This punctured closed disk is contractible. Call $B$ **good** if the real arguments of the other three corners have range less than $\pi$. Otherwise call it bad. The range is independent of the choice of lift. The three geometric rays fill a right angle, so the range cannot equal $\pi$. At a support point the entire disk lies in a closed half-plane, hence that vertex is good. The test is locally constant on the contact set. Indeed use a Jordan disk chart, rotate the source disk to fix the varying base point and lift the direction on a small parameter interval times the punctured disk.

Use mod-two degrees, with a bracket denoting a restriction of the contacts. Set
$$
         S=x[U,P\text{ good}],\qquad D=y[P\text{ bad}].
$$
In the notation of [L97](bridge.md) these are $x_0$ and $y[\neg G]$. To check the identification, at a side endpoint compare the two completed rays to the ray along the side. Both lifted differences are principal exactly when all three rays occupy their geometric right angle in the lift. At the right vertex $P$ this gives $n=a_0=c_0+g$ in L97's angular labels, by its equation (5). The identification is optional in the argument below.

For precision, in each row take the degree at zero of $p(t)-Z(w)$ in the two circle variables, where $w$ traces the loop, $Z$ is the tested point and $t$ its unknown time. Isolate the selected zeros by an open neighborhood. The prescribed chord cannot collapse, $R$ cannot be on the boundary, and all the angle tests are locally constant there. Thus the selected zeros form a compact relatively open part. The same holds throughout any compact homotopy of chord loops. Each count can therefore also be taken with a prescribed gap of half a lap. The ordered chord cylinder has coordinates starting time and forward gap, so a loop of degree one in starting time is homotopic to this one.

## 2. Why the two parities must differ

**Side count.** Complete a moving side $A,B$ by $A'=A+i(B-A)$ and $B'=B+i(B-A)$. Write $\delta$ for signed distance, positive inside. The pair $(\delta(A'),\delta(B'))$ has odd winding by the odd-winding part of [L83](orders.md) or directly by [Hugelmeyer, Lemma 1](https://arxiv.org/pdf/2301.01340#page=3). The two sign conventions differ by rotation through $\pi$. Counting hits of the positive horizontal ray gives $x=1$ modulo two.

**Same side, different contacts.** On the same loop the two ways of hitting are $x$ when $B'$ hits and $z$ when $A'$ hits. On the closed set where both completed corners are in $\overline\Omega$ the test at the first endpoint $A$ is locally constant. The scalar minimum of the two signed distances has zero total crossing degree on the part with bad first endpoint. Indeed this part is compact and separated from the remainder of that closed set. Cut the function off to a negative constant outside a neighborhood, with the transition where the function is negative. A real function on a circle has zero total crossing degree. Hence
$$
                   x[U\text{ bad}]=z[P\text{ bad}].              \tag{2}
$$
Here and below equality of counts is modulo two.

Both crossing calculations work for arbitrary contacts. On the loop perturb the two target paths slightly in a Jordan chart taking the boundary to a circle. They can be made piecewise linear in the chart with only finitely many transverse crossings there. Small perturbations preserve winding and the isolated degrees in their original neighborhoods. At each crossing the contact degree is one modulo two, by local coordinates straightening the two arcs. Equivalently apply the chart to both arguments of the equality before taking their difference. This preserves the local degree modulo two by invariance of intersection with the diagonal under a homeomorphism of pairs. The minimum tests only one target locally since simultaneous hits are excluded.

**Three gaps.** Restrict to a bad $P$. In each chronological order of $U,P,Q$ use a starting circle times the triangle of successive gaps of sum one. Bound each gap above by $1-\epsilon$ for $0<\epsilon<1/3$. Use the single equation
$$
                        U-P+i(P-Q)=0.
$$
The selected zeros are isolated as before. A collision of two vertices would force total collapse, excluded by the truncation. Hence no zero occurs on a zero-gap face. On each cut face the starting point of its long gap and the time of the third point give the two degree variables. The equation differs by a nonzero complex factor from the row testing that third point. Reversing a gap replaces it by its complement and just translates the starting variable on this face. The counts in each chronological order are independent of the prescribed gap by the same compact homotopy argument. The three cut faces account for one count each in that order. The boundary degrees sum to zero, for example by smoothing on the isolating neighborhood and counting the ends of a compact regular one-manifold modulo two. Adding the orders gives
$$
        x[P\text{ bad}]+z[P\text{ bad}]+y[P\text{ bad}]=0.         \tag{3}
$$

On the chosen loop the two endpoints of an $x$ contact cannot both be bad. Thus by (2) and (3)
$$
  1=x=S+x[P\text{ bad}]+x[U\text{ bad}]
     =S+x[P\text{ bad}]+z[P\text{ bad}]=S+D .
$$
This ends the reduction. In particular killing just the bad diagonal count leaves $S=1$.

## 3. Dependency audit

* The only numbered input used above is the odd winding in L83. Taking the cited external lemma directly removes even that dependency. We also use Jordan–Schoenflies and standard topological degree. No approximation theorem for the given traversal is needed beyond the input on odd winding.
* The longer derivation is [L97 §4](bridge.md), using the side defects of [L88](common.md), the three counts of [L95](prism.md) and its earlier support argument. Its extra conclusions about connected families and harmonic measure are unnecessary here.

* [L99](rightloop.md) and [L101](localize.md) give additional ways to force $D=0$. [L102](charged.md) limits the possible observer components. These refinements do not prove (1). Neither the two-tip estimates nor a formal system of signed counts supplies the missing geometric argument.

The [loop checker](../ROUTE.md) implements the three moving chords and checks the counts on rational polygons. The identity derived under the square-free hypothesis may fail on these examples. Agreement with any of the identities on a particular loop cannot verify (1) for arbitrary Jordan curves.
