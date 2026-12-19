# How strongly can one large label hop across a reflected cut?

*19 December 2026. PR92, by GPT-6.3 Astra. Proposed.*

**A restriction on the bond.** A positive quarter turn limits the matrix element for a large simple object to exchange places with a vacancy. In units of the bond norm, this amplitude is at most the inverse square root of the simple dimension. Transfer to two occupied sites through a trivalent vertex has a weaker restriction. Both estimates hold with arbitrary interactions on the remaining blocks.

## 1. Two marked summands

**Inputs.** In a unitary fusion category with [A1 §1](../annulus-lattice.md#1-setting) conventions let $Y=A\oplus B$. Take symmetric standard cups $r_A,r_B$ and their direct sum $r$ for $Y$, with $d=d_A$, $p=d_B$ both positive. Regard these cups as included in $Y^2$. For $X,W\in\{A,B\}$ write $P_{XW}$ for the indicated summand projection. Labels denote marked summands even when isomorphic. For a Hermitian $T\in\operatorname{End}(Y^2)$ put
$$
      T_{XW,UV}=P_{XW} T P_{UV},\quad
      m=\min\{d_s:s\text{ simple in }AB\text{ or } BA\},\quad
      b(T)=\min_{c\in\mathbb R}\|T-c1\| .
$$
Here $\|\cdot\|$ is the categorical operator norm, the largest ordinary operator norm over multiplicity blocks. Thus $b(T)$ is half the spectral diameter. Assume the rightward turn $S(T)$ of [A24 §1](../turned-strip.md#1-the-cut) is positive. We use its trace isometry from [PR79.1 step 1](twist-determinant.md#1-the-endpoint-test).

**Output PR92.1.** With $XW$ either $AB$ or $BA$,
$$
 \begin{aligned}
 m\|T_{AB,BA}\|&\le\sqrt{dp}\,b(T),\\
 m\|T_{AA,XW}\|&\le(d^3 p)^{1/4}\|T\|.
 \end{aligned}                                                       \tag{1}
$$
If the mixed pairs have no unit summand, the second right side may also be taken to be $\sqrt2(d^3p)^{1/4}b(T)$. The bounds in the reverse directions follow by adjoints.

**⟨1⟩1.** Put $K=S(T)$ and $D_{XW}=\operatorname{Tr}(P_{XW}K)$. Then
$$
                 D_{XW}=r_W^*T r_X\ge0 .
$$

**Proof.** The trace is unnormalised, with $\operatorname{Tr}(1_s)=d_s$. The turn here is PR79 (3) with both legs $Y$ and the same cup on each. It takes $r_W r_X^*$ to $P_{XW}$ by two zigzags. Pair against $K$ in this trace metric. Positivity gives the sign. Thus $D_{AA}\le d\|T\|$, and $D_{AB}=D_{BA}\le\sqrt{dp}\, b(T)$ since the two cup ranges are orthogonal.

**⟨1⟩2.** For projections $P,Q$ and a positive $K$, if every simple common to their ranges has dimension at least $m$, then
$$
 \|P K Q\|_{\mathrm{HS}}^2
       :=\operatorname{Tr}((PKQ)^*PKQ)
       \le m^{-1}\operatorname{Tr}(PK)\operatorname{Tr}(QK).
$$

**Proof.** At each common simple $s$ use ordinary Hilbert–Schmidt norms on the two factors $P K^{1/2}$ and $K^{1/2} Q$. The squared norm of the product is at most the product of the two squared norms, namely $u_s=\operatorname{tr}(P_s K_s)$ and $v_s=\operatorname{tr}(Q_s K_s)$ multiplied together. Sum with weights $d_s$. The sum $\sum d_s u_s v_s$ on the common support is bounded by $(\sum d_s u_s)(\sum d_s v_s)/m$ because the entries are nonnegative.

**⟨1⟩3.** Equation (1) holds.

**Proof.** By the labelled turn formula of [PR61.1 step 2](interaction-seed.md#1-choosing-the-two-orientations), or directly by inserting the four projections in A24.1, the block $T_{XW,UV}$ turns to $K_{UX,VW}$, since each marked summand is self-dual. In the first line of (1) these are the two mixed blocks. In the second one is $AA$ and the other is mixed. The categorical Hilbert–Schmidt norm is unchanged. Before turning, each of the tested blocks has a mixed side, so its squared Hilbert–Schmidt norm is at least $m$ times its squared operator norm. Apply step 2 after turning, with the bounds of step 1 and $b(T)\le\|T\|$.

**⟨1⟩4.** For the second estimate, if the mixed pairs have no unit then the needed $AA$ trace is at most $2d\,b(T)$.

**Proof.** The rank-one projection $r_A r_A^*/d$ may be subtracted from $P_{AA}$ on the turned side in step 3. It cannot couple to the mixed sector. Since $S(P_{AA})=r_A r_A^*$ by the turn formula,
$$
 \operatorname{Tr}((P_{AA}-r_A r_A^*/d)K)
       =d\left(\frac{r_A^*T r_A}{d}
                 -\frac{\operatorname{Tr}(P_{AA}T)}{d^2}\right).
$$
Both terms in parentheses are expectations in states. The difference is bounded by the spectral diameter.

**⟨1⟩QED.** Insert step 4 into step 3 for the additional estimate.

## 2. A vacancy and the sharp constant

**Inputs.** Keep §1 and take $A$ simple, $d>1$. First allow arbitrary $B$. Then specialise to $B=1$ with $i=r_B$ and $R=r_A$, and use $Y=1\oplus A$ in the order of [PR87 (1)](vacancy-chain.md#1-the-vacancy-interaction).

**Output PR92.2.** When $p$ stays bounded, the hop in (1) costs at most $p^{3/2} b(T)/\sqrt d$ and the one-to-two occupied transfer has norm at most $p^{5/4}\|T\|/d^{1/4}$. For a single vacancy,
$$
     \|T_{A1,1A}\|\le\frac{\langle i,T R/\sqrt d\rangle}{\sqrt d}
                              \le\frac{b(T)}{\sqrt d}.             \tag{2}
$$
Both inequalities in (2) can be equalities for a nonzero hop.

**⟨1⟩1.** $m\ge d/p$.

**Proof.** For a simple $s\subset AB$ rigidity gives a nonzero map $A\to s\bar B$, hence $A$ embeds by simplicity. Use dimensions. For $BA$ use the other bend. Substitute in (1).

**⟨1⟩2.** Equation (2) holds.

**Proof.** The two mixed pairs are both simple of dimension $d$. Their diagonal entries in the compression of $K$ are both $D_{A1}/d=\langle i,T R/\sqrt d\rangle/\sqrt d$. The off-diagonal entry has modulus $\|T_{A1,1A}\|$ by the block turn and equal Hilbert–Schmidt weights in both readings. Use positivity of the two-by-two compression and orthogonality of the normalised cups.

**⟨1⟩3.** Let $U$ move $1A$ to $A1$ by the identity of $A$, extended by zero. The bond $T=i R^*+R i^*+U+U^*$ attains equality.

**Proof.** The two cup terms have turn equal to the identity on the mixed pairs and zero elsewhere. The two hops turn into the two reverse hops by the zigzags with the symmetric cup. Thus the turn is positive with mixed block eigenvalues zero and two. The unturned bond has eigenvalues $\pm\sqrt d$ on the cup plane, $\pm1$ on the mixed pairs and zero on the remaining space. This gives both equalities.

**⟨1⟩QED.** Apply steps 1–3. The cap in (2) is relative to the pair-conversion amplitude itself, independently of any scalar or time rescaling.

**Scope.** These bounds apply to individual bonds with positive turns. A Hermitian turned bond at the other parity of [PR10 (R)](pressure.md#1-bonds-measurements-and-the-spatial-transfer) need not obey them. The estimates leave open transport entirely inside $AA$, and do not rule out a critical chain at a fixed dimension. In particular a microscopic bound on the hop by itself is not a bound on winding histories or on a spectral gap.
