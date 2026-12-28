# L10 · Circumdisk parity

Status: Proof draft

Depends on: L5, L9

Three boundary contacts and one interior test are proposed to predict the parity of square circumdisks covering an observer.

## Hypotheses and proposed identity

Choose a base point off the Jordan curve and take it as the origin. Let $f$ be signed distance, negative inside, $b=\mathbf1_{f(0)<0}$, $J$ the positive quarter turn and $e_\theta=(\cos\theta,\sin\theta)$. If zero lies on a square circumcircle, [L9](../geometry/L09-circumdisk-clearance.md) already supplies the size bound. Otherwise let $P_{\rm disk}$ be the mod-2 degree of geometric squares with zero in their open circumdisks, counting each cyclic orbit once.

For $a,u>0$ take

$$
A=ae_\theta,\quad D=ue_{\theta+3\pi/4},\quad B=A+J(A-D),\quad C=D+J(A-D).
$$

Define $W_{135}$ as the mod-2 degree of $(f(A),f(D),f(C))$ on $f(B)<0$. The draft claims $P_{\rm disk}\oplus W_{135}=b$, with addition modulo two.

## Proof sketch

Deform the scalar function to a positive constant for $b=0$ or to a centered near-circle ellipse equation for $b=1$, retaining strict sign near zero and positivity far away. Those margins bound the relevant sizes above and away from zero. Perturb the same homotopy transversely for both counts as in [L5](L05-isolated-parity.md). Their moving zero sets acquire identical extra boundary events. At a circle through zero the first corner after zero selects exactly one labeling in the displayed chart. Adding the endpoint counts cancels these events. At the constant both degrees vanish. The ellipse with semiaxes $1,1.1$ has one transverse square and no triple, since $|C|\ge1+\sqrt2$. See the [full derivation and regularity argument](../../experiments/square-peg/observer/parity.md).

## Controls

The [finite comparison](../../experiments/square-peg/observer/run.py) reported 500 matches across 20 polygons. Retaining nearest hits alone gave 82 errors. There were 139 positive even coverage counts. Zero degree cannot exclude coverage. The comparisons do not establish the transversality argument for arbitrary continuous input.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
