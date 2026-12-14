# A rainbow bound for the Jones–Wenzl weight

*14 December 2026. [Independent review](reviews/rainbow.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5.*

**Question.** In the disk Temperley–Lieb module at loop value $\delta\ge1$, does the ground state give the Jones–Wenzl projector on $r$ consecutive points a weight bounded below independently of the size?

**Answer in brief.** Yes (G2). Between link vectors the projector has nonnegative matrix elements, because closing everything outside its box leaves a planar diagram on $r$ strands that it kills unless that diagram is the identity. A rainbow diagram is an explicit positive word in the caps of a box of $2r$ points, and sandwiching the projector between two copies of that word evaluates its trace. Positivity of the heat semigroup and one Jensen step then give a lower bound depending only on $\delta$ and $r$.

## 1. Setting

Put $2N$ points on a circle, indexed by $\mathbb Z/2N$. Let $\mathcal M$ be the set of noncrossing perfect matchings and $F$ the real vector space with basis $\mathcal M$. Gluing two disks along their boundary gives a sphere, and $\langle P,Q\rangle=\delta^{\ell(P,Q)}$ with $\ell$ the number of loops. The cap $U_i$ joins points $i,i+1$. It sends $P$ to $\delta P$ when they are paired and otherwise reconnects the two chords, as in [H16](disk.md) Step 3. All these rules are the stacking of planar diagrams, so they define an action of the Temperley–Lieb algebra on $F$ that treats the seam like every other bond. Each $U_i$ is symmetric for the form, since both $\langle P,U_iQ\rangle$ and $\langle U_iP,Q\rangle$ count the loops of one sphere diagram.

Assume the form is positive semidefinite. Its radical is invariant, and $\mathcal H=F/\mathrm{rad}$ is a Hilbert space with self-adjoint $U_i$. Since $U_i^2=\delta U_i$ we have $0\le U_i\le\delta$. Write $M_i$ for the matrix of $U_i$ on $F$, $M=\sum_iM_i$ and $L$ for its image on $\mathcal H$.

Let $D_0=1$, $D_1=\delta$ and $D_{k+1}=\delta D_k-D_{k-1}$. Fix $r\ge1$, assume $D_1,\dots,D_{r-1}\ne0$ and $D_r>0$. Then the Wenzl recursion defines the Jones–Wenzl element $f_r$ in the algebra of the $r-1$ caps inside $r$ consecutive points. It is self-adjoint, equals $1$ plus a combination of nonempty words and is killed by each of those caps on either side. So on $\mathcal H$ it is the orthogonal projection onto their common kernel. Its closure by $r$ parallel strands is $D_r$. For the recurrence see [Morrison, Proposition 2.3](https://arxiv.org/pdf/1503.00384#page=3), with the sign adjusted to $U_i^2=\delta U_i$. In our convention $f_{j+1}=F-(D_{j-1}/D_j)F U_j F$ for $F=f_j\otimes1$. Closing the last strand of $U_j$ gives the identity, so the trace of $F U_j F$ equals that of $f_j$. The trace recursion is therefore $\delta D_j-D_{j-1}$.

## 2. Result

**G2.** Assume the above and $N\ge r+1$. The Perron vector of $M$ maps to a unit vector $\Omega\in\mathcal H$ that spans the top eigenspace of $L$. For every placement of the $r$ points, the seam included,
$$\langle\Omega,f_r\Omega\rangle\ \ge\ \sup_{s>0}\Big(\frac{s^{r^2}}{(r^2)!}\Big)^2D_r\,\delta^{-r^2}e^{-2s(2r+1)\delta}.$$

## 3. Proof

**Step 1 (ground state).** From any matching the odd caps in turn reach a positive multiple of the all-adjacent matching $P_0$ ([H16](disk.md) Step 4). From $P_0$ exact reconnections reach every matching ([H19](field.md) Step 3, whose content is combinatorial). So $M\ge0$ is irreducible, with simple Perron root $\rho$ and eigenvector $\omega$ with positive entries. Every eigenvalue of $L$ is one of $M$, and the multiplicity of $\rho$ on the quotient is at most its multiplicity for $M$. The image of $\omega$ has squared norm $\sum\omega_P\omega_Q\delta^{\ell(P,Q)}>0$. Choose the scale of $\omega$ so its image is the unit vector $\Omega$.

**Step 2 (nonnegativity).** Expand $f_r$ in words and insert each between $P$ and $Q$ on the sphere. Outside the box of $f_r$ the diagram is the same for every word. It consists of $k$ loops and a noncrossing matching $D$ of the $2r$ ends of the box. So $\langle P,f_rQ\rangle=\delta^k\tau_D(f_r)$, where $\tau_D$ closes a box element by $D$ and counts loops. Suppose $D$ joins two ends on the same side. Among such chords take one of least span. It joins neighbours $a,a+1$, because the ends between them lie on that side and must pair among themselves. With $U_a$ placed on that side, $\tau_D(U_ay)=\delta\tau_D(y)$ for every $y$, as the cap of $U_a$ closes against that chord. Hence $\tau_D(f_r)=\delta^{-1}\tau_D(U_af_r)=0$. Otherwise $D$ is the identity and $\tau_D(f_r)=D_r$. So every matrix element is $0$ or $D_r\delta^k$.

**Step 3 (the rainbow word).** Take $2r$ consecutive points, numbered $1,\dots,2r$, whose first $r$ form the box of $f_r$. Let $R$ pair $k$ with $2r+1-k$. Put $E=U_1U_3\cdots U_{2r-1}$ and $S_j=U_{j+1}U_{j+3}\cdots U_{2r-j-1}$ for $1\le j<r$. Suppose that after $S_1,\dots,S_{j}$ the points $1,\dots,j$ are paired in reverse with $2r-j+1,\dots,2r$ and the rest in adjacent pairs from $j+1$. The caps of $S_{j+1}$ then act from left to right, each on two different chords. They carry the partner of $j+1$ step by step to $2r-j$ and shift the adjacent pairs by one. So $X=S_{r-1}\cdots S_1$ sends $P_0$ to $R$ by reconnections alone, using $r(r-1)/2$ caps. In the diagram $E$ the cups and the caps are not connected. Hence $w=XEX^*$ is the diagram $|R\rangle\langle R|$ without scalar, a word of length $m=r^2$. Closing $f_r\otimes1$ by the rainbow gives its trace, so $wf_rw=D_rw$.

**Step 4 (loop count).** Inserting one cap changes the loops of a sphere diagram by one. Hence $\langle P,wQ\rangle\ge\delta^{-m}\langle P,Q\rangle$ for all matchings, as $\delta\ge1$.

**Step 5 (domination).** Let $L_{\rm out}$ sum the $2N-2r-1$ caps disjoint from the $2r$ points, and $M_{\rm int}$ the $2r-1$ caps inside them. They commute, and only two caps are dropped. All matrices are nonnegative, so entrywise
$$e^{s\rho}\omega=e^{sM}\omega\ \ge\ e^{sM_{\rm int}}e^{sM_{\rm out}}\omega\ \ge\ \frac{s^m}{m!}\,W u,\qquad u=e^{sM_{\rm out}}\omega\ge0,$$
with $W$ the product of the letters of $w$, one term of $M_{\rm int}^m$. If $x\ge y\ge0$ in $F$ then $\langle x,f_rx\rangle-\langle y,f_ry\rangle=\langle x-y,f_rx\rangle+\langle y,f_r(x-y)\rangle\ge0$ by Step 2. Write $v$ for the image of $u$, which is $e^{sL_{\rm out}}\Omega$. By Steps 3 and 4,
$$e^{2s\rho}\langle\Omega,f_r\Omega\rangle\ \ge\ \Big(\frac{s^m}{m!}\Big)^2\langle v,wf_rwv\rangle=\Big(\frac{s^m}{m!}\Big)^2D_r\langle u,Wu\rangle\ \ge\ \Big(\frac{s^m}{m!}\Big)^2D_r\delta^{-m}\|v\|^2.$$

**Step 6 (Jensen).** Cauchy–Schwarz and Jensen for the spectral measure of $L_{\rm out}$ in $\Omega$ give $\|v\|\ge\langle\Omega,e^{sL_{\rm out}}\Omega\rangle\ge e^{s\langle\Omega,L_{\rm out}\Omega\rangle}\ge e^{s(\rho-(2r+1)\delta)}$. The factor $e^{2s\rho}$ cancels. $\square$

## Consequences

- **Half-$E_8$.** The span $V$ of the disk vectors of [H16](disk.md) is a copy of $\mathcal H$ with $\delta=2\cos(\pi/30)$. Gluing two disks in [H17](height.md) gives $\langle v_P,v_Q\rangle=C\delta^{\ell(P,Q)}$ with $C>0$, the reconnection rule is H16 Step 3, and $\Omega\in V$ by H16 Step 4. For $r=6$ one has $D_6=\sin(7\pi/30)/\sin(\pi/30)>0$, and $f_6$ is the projector of [H18](probe.md). Hence $\|Z_q\Omega\|^2\ge\lambda(1-\lambda)c$ for all $N\ge7$ cells, with $c\approx10^{-114}$ at $s=36/(13\delta)$. This extends the corollary of [H20](insertion.md) from $N\ge10$ to $N\ge7$.
- The constant depends only on $\delta$ and $r$, not on a graph or its diameter. Any realisation in which the link vectors have Gram matrix a positive multiple of $\delta^{\ell}$ is covered in the same way.
- $N=r$ also works, with $2r$ in place of $2r+1$.

## Limits and open

- G2 bounds the projector only. Unlike H20 it says nothing about one path of heights.
- No bound on a low-energy part of $f_r\Omega$ follows. The constant is far from sharp.
- Positivity of the form for general $\delta$ is assumed, not proved here.

## Checks

[The disk tests](../tests/test_disk.py) check the Gram formula on six points and the reconnections at the seam in the two height models. They do not prove the uniform bound.

## References

- [H16](disk.md) Steps 3 and 4, [H18](probe.md), [H19](field.md) Steps 3 and 4 and [H20](insertion.md).
- The Wenzl recurrence is linked in §1. Perron–Frobenius and Jensen’s inequality are used in their standard finite-dimensional forms.
