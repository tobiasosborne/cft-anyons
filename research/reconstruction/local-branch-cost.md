# How short can a charged preparation be on the branching chain?

*19 December 2026. PR106, proposed by GPT-6.3 Astra. [Review](../reviews/reconstruction/local-branch-cost.md).*

**Inputs.** In $\mathcal H_3$ take exactly the reflected bond [PR103.4 (9)](branching-turn.md#4-a-rank-one-branching-turn-and-an-excluded-control) on $Y=1\oplus\rho$, its unit heat maximum $\Lambda$ and its normalised simple ground $\Omega$ on $M=2N$ literal sites, $N\ge5$. Put $D=d_Y$, $X_j=Y^j$, $X_0=1$, and take the nonunit central simple $b$ of [L26 §3](../central-blocks.md#3-haagerup) with $Z=Fb$, $d_Z$ its dimension and $e_Y:ZY\to YZ$ its crossing. Write $L_b$ for the sum of heat bonds in the actual $b$ puncture. For a single arbitrary coupon $s:X_k Z\to X_k$ put
$$
     v(s)=(1_{X_{M-k}}\otimes s)(\Omega\otimes1_Z)
                  \in\operatorname{Hom}(Z,Y^M).
$$
Use the categorical trace metric and [A1–A2](../annulus-lattice.md) conventions. A coupon with $Z$ on the other side uses the same formula after precomposition with $e_{X_k}^*$. Recut for any placement. Coefficients and the entire coupon may vary with size.

**Output PR106.** Uniformly for $0\le k\le N-2$ and all nonzero $s$, the vector is nonzero and for a fixed $C>0$
$$
    \frac{\langle v(s),(\Lambda-L_b)v(s)\rangle}{\|v(s)\|^2}
                      \ge \exp[-C\,28^k].                            \tag{1}
$$
In particular bounded mean in $M(\Lambda-L_b)$ units requires
$$
                 k\ge\frac{\log\log M}{\log 28}-O(1).
$$
For each fixed $\epsilon>0$ this excludes supports of at most $(1-\epsilon)\log\log M/\log 28$ sites. The conclusion concerns one coupon applied to the ground. It does not apply to a sum spread over a longer interval or to a spectral projection of the output.

**⟨1⟩1.** At any $j\le N$, a norm-one positive word has unit vacuum probability at least $\exp(-C_0 28^j)$.

**Proof.** In [PR103.3 step 5](branching-turn.md#3-uniform-probability-estimates-on-short-words) renormalise the reduced effect to norm one at each step. For a positive $E$ the inequality $E\le D(1_Y\otimes\operatorname{ptr}^{L}_Y E)$ is the cup estimate of PR103.1 step 3 applied to this shorter word. Consequently $\|D^{-1}\operatorname{ptr}^{L}_Y E\|\ge D^{-2}$ if $\|E\|=1$. The upper recurrence in PR103.3 step 5 for probability plus unscaled deficit therefore pays at most an extra factor $D^2$ per step. With $p=6$ from PR103.4, writing $z$ for the minimum of one and that sum, the new value is bounded by $C_1 D^2 z^{1/28}$, $C_1\ge1$. The final scalar effect is one. Iteration gives $1\le (C_1D^2)^{28/27} z_{\rm initial}^{1/28^j}$. Initially the state has zero deficit, giving the claim.

**⟨1⟩2.** Set $P_k s=(1_Y\otimes s\otimes1_Y)(1_{X_{k+1}}\otimes e_Y^*)$ and let $H_r$ be the open heat sum on $X_r$. Define
$$
      B_k s=H_{k+2} P_k s-P_k s(H_{k+2}\otimes1_Z).
$$
For $k\le N$ the vector $(L_b-\Lambda)v(s)$ is $v(B_k s)$ up to a shift and a phase.

**Proof.** Pad one spectator on the left and move the first exterior $Y$ to the right by the A1 left bend. In the recut the new right spectator passes through the coupon input by $e_Y^*$. Indeed the crossing $e_{\bar Y}$ followed by the returning cup uses
$$
   (e_{\bar Y}\otimes1_Y)(1_Z\otimes R_Y)
              =(1_{\bar Y}\otimes e_Y^*)(R_Y\otimes1_Z)
$$
by naturality and multiplicativity. The unit ground is a shift eigenvector by [PR103.2](branching-turn.md#2-strictness-in-the-charged-spaces). Subtract the action of its heat sum on the input. All bonds outside the $k+1$ links in the padded word pass the coupon by tensor interchange after a common recut, including the wrap since the exterior is nonempty. The remaining links give the displayed difference. At $k=0$ the two added spectators enclose the original cut.

**⟨1⟩3.** In categorical operator norm one has
$$
         \|B_k s\|\ge e^{-C_2(k+1)\log(k+2)}\|s\| .
$$

> **⟨2⟩1.** Write $P_k s=1_Y\otimes V$ and $u=\|B_k s\|$. Then
> $$
>        \|V-1_Y\otimes D^{-1}\operatorname{ptr}^{L}_Y V\|
>                                                     \le C_3u .
> $$
>
> **Proof.** Subtract from $B_k s$ its normalised left trace padded back on the first site. All but the boundary term vanish. This gives
> $$
>        \|(T^\circ\otimes1)(1_Y\otimes V)
>                 -(1_Y\otimes V)(T^\circ\otimes1)\|\le 2u,
> $$
> with spectator identities of the respective types and $T^\circ$ as in [PR103 §1](branching-turn.md#1-two-cuts-and-a-positive-eigenmatrix). The normalised trace contracts also on rectangular maps, by its cup formula with normalised caps. Telescoping the fixed polynomial for $E(T^\circ)$ gives the same estimate with a fixed factor. As in PR103.1 step 4, bend the first input, cancel the invertible $S(E(T^\circ))$ on the first two outputs using PR103.4, and close the middle cup. These three operations have fixed norms independent of the spectator objects. The bend identity uses only the first two legs, so leaves the two distinct spectator identities on their respective sides.
>
> **⟨2⟩2.** $B_0$ is injective.
>
> **Proof.** At $k=0$ a kernel element satisfies $(s\otimes1_Y)e_Y^*=1_Y\otimes g$ by ⟨2⟩1. Compression to the vacancy gives $g=s$ by naturality. Thus $s$ is a central arrow by multiplicativity on powers of the generator and naturality on summands. Since $b$ is simple nonunit this gives $s=0$.
>
> **⟨2⟩QED.** For $k>0$ set $s'=D^{-1}\operatorname{ptr}^{L}_Y s$. Remove the right crossing and last spectator in ⟨2⟩1 by unitarity and faithful padding. This gives $\|s-1_Y\otimes s'\|\le C_3u$. Since $B_k(1_Y\otimes s')=1_Y\otimes B_{k-1}s'$ and $\|B_k\|\le2(k+1)\|T\|$, one has $\|B_{k-1}s'\|\le C_4(k+1)u$. A bound $\|s'\|\le a_{k-1}\|B_{k-1}s'\|$ therefore gives $a_k=C_3+C_4(k+1)a_{k-1}$. Start with the finite-dimensional bound of ⟨2⟩2. This growth is at most $e^{C_2(k+1)\log(k+2)}$ with fixed $C_2$.

**⟨1⟩4.** For $s$ of norm one, $H=\Lambda-L_b$ satisfies $\|Hv(s)\|^2\ge e^{-C_5 28^k}$ and $\|H^2v(s)\|\le C_6(k+3)^2$.

**Proof.** For $a:X_j Z\to X_j$ one has $\|v(a)\|^2=\omega(\operatorname{ptr}^{R}_Z(a^*a))$ by A1 (P), with $\omega$ the ground expectation on the last $j$ sites. The traced positive matrix has norm between $d_Z^{-1}\|a\|^2$ and $d_Z\|a\|^2$ by the right version of step 1's cup inequality and the cup norm. Use steps 1–3 at $j=k+2$. The extra fixed shift of two in the exponent and the factorial cost of step 3 are absorbed by $C_5$. For the upper bound apply step 2 twice, using the elementary norm bound on $B_k,B_{k+2}$, with no faithfulness requirement at $k+4$. The shifts commute with $H$.

**⟨1⟩QED.** The same partial trace comparison at $k$ gives $0<\|v(s)\|^2\le d_Z$ for norm-one $s$. By PR103.2, $H\ge0$, so spectral Hölder gives $\|Hv(s)\|^3\le\langle v(s),Hv(s)\rangle\,\|H^2v(s)\|$. Apply step 4 and divide by the squared norm. Homogeneity removes the normalisation. Taking logarithms at bounded scaled mean gives the stated threshold.

**Scope.** The commutator uses two additional sites. Its norm comparison cannot be applied this way to a half-ring coupon. No lower bound of order $1/M$ on the true lowest energy is asserted.
