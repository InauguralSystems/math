# A signed area barrier for two graphs

Status: Proof draft

## 1. An independent statement about functions

Let $f,b$ be Lipschitz on $[0,c]$, both zero at zero, with $f<b$ elsewhere. Suppose their Lipschitz constants have product at most one. Define
$$
 \begin{aligned}
 h&=b(q)-f(x),\quad d=x-q,\quad s=q-h,\quad z=x-h,\\
 B&=b(s)-b(q)+d,\qquad F=f(x)-d-f(z).
 \end{aligned}                                                     \tag{1}
$$
There is **no** nontrivial connected subset of $[0,c]^2$ containing the origin on which every other point has $0<h<\min(q,x)$ and $B,F>0$.

This is a real variable assertion. It assumes nothing about squares or Jordan curves. By [L187 §1](cuspray.md) it forces zero arc value at such a tip under all-good square exclusion, adding this alternative to [L184](coneband.md) via [L183](capchain.md). It includes two 1-Lipschitz graphs with arbitrarily frequent slope reversals. The area calculation uses the method of Tao's *An integration approach to the Toeplitz square peg problem*. Here a stopping level is chosen using the upper graph, and the proof allows equality in the product bound.

By replacing $(f,b,q,x)$ by $(-b,-f,x,q)$ if necessary, take the lower constant at most one. Choose $0<l\le1$ such that $f$ is $l$-Lipschitz and $b$ is $K$-Lipschitz with $K=1/l$. This includes a flat lower graph. Extend both constantly outside their intervals.

## 2. A rectangle that the connected set cannot leave

For fixed $q$, $B$ is nondecreasing in $x$. For fixed $x$, $F$ is nondecreasing in $q$. In each case the composition term changes by at most $lK=1$ times the input change. Choose a positive point $(q_*,x_*)$ of the alleged set. For $0<q\le c$ and $0<x<x_*$ we must have
$$
                         F(q,x)\le0\ \Longrightarrow\ B(q,x)>0.  \tag{2}
$$
Otherwise the rectangle $[0,q)\times[0,x)$, open relative to the closed quadrant, would separate the set. Its right edge has $B\le0$ and its upper edge $F\le0$, while the origin is inside and the chosen point outside.

For small $x>0$, $F(0,x)<0$. Indeed $F(0,x)\le l|f(x)|-x$, strict below zero unless $l=1$ and $|f(x)|=x$. Then $f(x)=x$ contradicts $b(x)>f(x)$ and $K=1$, and $f(x)=-x$ gives $-2x$. Also $F(q,0)>0$ for every $0<q\le c$. This is immediate if $b(q)\ge0$, and otherwise $-b(q)<-f(q)\le q$. It follows that for all small $x>0$ roots $F=0$ exist with $0<q<c/2$, and all roots in $[0,c/2]$ tend uniformly to zero as $x\downarrow0$.

At every such root $B>0$. Also $h>0$ since $h>f(q)-f(x)\ge-l|d|$ and $|d|=|f(x)-f(z)|\le l|h|$. If $z\le0$ then $d=f(x)$, $h\ge x$, $s\le-d$ and
$$
             x\le h=b(q)-d<b(s)\le K\max(s,0)\le Klx=x.
$$
If $s\le0$ then $0<z\le d\le h$ and $b(q)<d$, giving $f(z)=b(q)-h-d<-h\le-z$, also impossible. Thus every such root has $s,z>0$.

## 3. Area along the lower equation

On $F=0$ put
$$
        Y=f(z)+h=b(q)-d,\qquad
        A=\int_s^q b(r)\,dr-\int_z^x f(r)\,dr-(h^2-d^2)/2 .
$$
Along any Lipschitz path of roots,
$$
             b(q)\,dq-Y\,ds=f(x)\,dx-f(z)\,dz
                                       +\mathrm d((h^2-d^2)/2).
$$
Indeed $q=s+h,\ x=z+h,\ z=s+d$ and $b(q)-f(x)=h$. Substituting gives the signed action identity
$$
                        \mathrm d A=(Y-b(s))\,ds.                 \tag{3}
$$
If the generated path $(s,Y)$ is simple, stays strictly below $b$, and its two endpoint abscissae strictly bound all intermediate ones in increasing order, **the action decreases**. Close by verticals to the graph of $b$ and by that graph in reverse. This is a positive Lipschitz Jordan loop with interior on the left of the right vertical. The integral in (3) is minus its area. No monotonicity of $s$ along the path is required.

## 4. A terminal value of the opposite sign

Choose small $x_0<x_*$ so §2 holds through $x_0$ and $F(c/2,x)>0$ on $[0,x_0]$. There are arbitrarily small positive levels $s_*$ with
$$
     b(r)+lr\ge b(s_*)+ls_*\qquad(s_*\le r\le c/2).              \tag{4}
$$
Indeed $b(r)+lr>0$ for positive $r$, so minimizers on $[\epsilon,c/2]$ tend to zero. Choose one such level strictly below the minimum $s$ at roots with $x=x_0$, $0\le q\le c/2$.

At any root in our range with $s=s_*$ write $a=d/h\in[-l,l]$ and
$$
                      E=(K-a)(l+a)/(K+l).
$$
For $0\le t\le1$ the following two bounds hold:
$$
 \begin{aligned}
 b(s+th)&\ge \max\{b(s)-lth,\ b(q)-K(1-t)h\},\\
 f(z+th)&\le \min\{f(z)+Kth,\ f(x)+l(1-t)h\}.
 \end{aligned}
$$
The first uses (4) and only the **upper** slope bound $K$ on $b$. In the second we used $l\le K$. Replace $b(s)$ in the first bound by the strictly smaller $Y=f(z)+h$. The weakened bound is strict near zero since $a\le K$ and $b(q)=Y+d$. Integrating the two piecewise linear bounds gives
$$
 \begin{aligned}
 \int_s^q b &> h f(z)+h^2(1+a/2-E/2),\\
 \int_z^x f &\le h f(z)+h^2(a/2+E/2).
 \end{aligned}
$$
For example the first two lines after weakening meet at $t=(K-a)/(K+l)$, and the second pair at its complement. Hence
$$
       \frac{2A}{h^2}>1+a^2-2E
             =\frac{(1-l-(1+l)a)^2}{1+l^2}\ge0 .                \tag{5}
$$
In particular the action is strictly positive even when the square on the right vanishes.

## 5. Closing the argument at equality

The root in §2 need not be unique. Choose $\epsilon_n\downarrow0$ below $x_0$ and replace both graphs by $\lambda_n$ times their heights with $0<\lambda_n<1$ tending to one. For each fixed band $[\epsilon_n,x_0]$ choose $\lambda_n$ close enough to one that the roots of $F_n=0$ with $0\le q\le c/2$ exist throughout the band, are interior in $q$, and satisfy $s,z,h,B_n>0$. The two end signs and the strict properties of **all** original roots give this by compactness and uniform convergence on each band.

The lower difference quotient of $F_n$ in $q$ is at least $1-\lambda_n^2>0$, so the root $q_n(x)$ is unique and Lipschitz. Its generated path is simple. Indeed equality of $(s,Y)$ at two points gives the difference relations
$$
    \Delta d=\Delta z,\qquad \Delta q=\Delta h=-\Delta f_n(z),
                        \qquad \Delta b_n(q)=\Delta z .
$$
They imply $|\Delta z|\le\lambda_n^2|\Delta z|$, so $z,h,x$ coincide.

At $x=\epsilon_n$ the root data tend to zero by the limiting axis tests. At $x_0$ their $s$ values eventually exceed $s_*$ by its strict choice. Stop at the first attainment of $s_*$ and start at the last earlier attainment of the initial $s$ value. The intermediate abscissae lie strictly between the endpoints and $Y<b_n(s)$. Therefore §3 gives
$$
                  A_n(\mathrm{stop})<A_n(\mathrm{start}).
$$
The start data tend to zero. Otherwise some original root at positive $x$ would have $s=0$, excluded by §2. Thus the right side tends to zero. But any subsequential limit of stop data is an original root with $s=s_*>0$ and $x>0$ by the axis tests. Its action is strictly positive by §4 and is the limit of the corresponding actions by uniform convergence. This contradiction proves §1.

The [rational examples](../CUSPACTION.md) check (3) even on edges where $s$ runs backwards, and (5) at finite record levels. The argument leaves open a connected set satisfying (1) on general continuous graphs.
