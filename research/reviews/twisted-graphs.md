# Independent review of A108

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [twisted-graphs.md](../twisted-graphs.md) at SHA-256 `8bcb4d12d855d4e98ed11b2ecd0de4d8969a97948fdd9236d63e6d78e2c30a87`.*

**Verdict.** A108.1 and A108.2 are accepted as stated, conditional on A101.1, A103.1, A103.2, G4, G5, A45.1 and L3 as accepted in their reviews. Two steps hide a short argument and are repaired below in Lamport form. These are §1 ⟨2⟩1, transferring the trivial pointed associator to the bimodule 2-category, and the §2 QED bound $p_1\le2\delta p_0$. Neither repair changes a statement. I ran no numerics.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. By A101.1 steps 2 and 3, $g_iu=u$ and $r_iu=u+n_0+n_1+n_2$, each once. Common neighbours give $B$. On block-constant vectors $B$ acts as $3\begin{pmatrix}1&1\\1&4\end{pmatrix}$ with eigenvalues $3(5\pm\sqrt{13})/2$. These are $3(1+d)=Q$ and $3(1-1/d)=q$ since $1/d=d-3$. $Q=\delta^2$ agrees with A101.1. $PB=BP=B$.
- **§1 ⟨2⟩1.** Accepted with the repair below. HJ10 gives the trivial associator in its skeletal gauge, while the heights live in the Grossman–Snyder 2-category.
- **§1 ⟨2⟩2.** Accepted. I checked the cyclic equation. Apply $D$, use $Dh=hD$, multiply by $w_a$ and use naturality $h_{Pa}D^3(w_a)=w_ah_{Da}$. Cancelling the invertible $D^3(w_a)$ gives the equation at $Pa$.
- **§1 ⟨2⟩QED.** Accepted. The orbits of $P$ are $\{g_i\}$, $\{r_i\}$, $\{n_i\}$ and the fixed $u$. $\operatorname{Hom}(\alpha^3u,u)$ is one-dimensional, so the defect at $u$ is a phase removed by a cube root.
- **§1 ⟨1⟩3, edge transport and closure.** Accepted. For $f:b\to au$ the transport lands in $\operatorname{Hom}(Pb,(Pa)u)$. Its third iterate is $(h_a\otimes1_u)D^3(f)h_b^*=f$ by naturality of $h$ and $h_{au}=h_a\otimes1_u$. The orbits have length three because $P$ fixes no even height. Edges are simple by ⟨1⟩1, so one unit vector per orbit fixes the whole basis without phase ambiguity. The reversed edges of G5 §3 step 1 use a right cup and dimension ratios, which commute with the left transport. G5 §3 step 3 permits any orthonormal choice of forward edges with reversals defined from them, so the cup coefficients stay $\sqrt{d_b/d_a}>0$.
- **§1 ⟨1⟩QED.** Accepted. L3 item 5 with $c=\alpha$ uses $\gamma=w_a^*$ and factor one. Inserting $w^*w$ at each intermediate height makes $C$ the permutation $P$ on fine paths with coefficient one.
- **§2 ⟨1⟩1, blue and red parity.** Accepted. I checked this against A103.1 step 2. An internal cup on $(u_j,\bar u_j)$ deletes a vertical edge and a boundary cup on $(\bar u_j,u_{j+1})$ adds a horizontal edge. So the occupied graph joins the odd heights inside cells, and blue is odd. This matches A103.1 (3), where $g$ is the genus of the thickened blue graph, and A103.2 step 1 with $g=\mathbf1_{B_2}$. With the colours exchanged the residual counts on $B_0$ and $B_2$ would swap and (1) would fail.
- **§2 ⟨1⟩2.** Accepted. The Perron identity $\sum_{y\sim x}d_y/d_x=\delta$ holds at every label, and $P$ preserves dimensions.
- **§2 ⟨1⟩3.** Accepted. On $B_0$ the red residue carries both generators, giving 6 ordinary labels and no even fixed point of $P$. On $B_2$ the blue residue gives 4 ordinary labels and the single fixed point $u$.
- **§2 ⟨1⟩4, time component on rank one.** Accepted. One twist $C^{-1}$ per period $M$ means a downstairs loop of slope $(s,p)$ in periods has monodromy $P^{\pm p}$. Every red label lies in a 3-cycle, and there is a red annulus because $2r\ge2$ interfaces alternate colours. So $3\nmid p$ gives zero. For $3\mid p$ every label is admissible. The transversal of time component $k$ gives $\operatorname{Tr}(P^{\pm k}B^r)=\operatorname{Tr}B^r=Q^r+q^r$ by $BP=B$. Note that this uses the block-constant form of $B$, not only $3\mid p$. Purely spatial interfaces with $p=0$ are always admissible.
- **§2 ⟨1⟩5.** Accepted. Dividing by $\delta^\ell Q^g$ with $g=\mathbf1_{B_2}$ reproduces the A103.1 normalisation, since the closed weight over the reference is $Q^{-g}$ times the residual count over $\delta^{2r}$ on $B_1$. The values $6$, $1+(q/Q)^r$ and $4/Q$ lie in $[Q^{-g},vQ^{-g}]$ with $v=10$, consistent with A103.1 (3). The ratios $R_1/R_0$ are $0$, $\mathbf1_{3\mid p}$ and $1/4$.
- **§2 ⟨1⟩QED.** Accepted with the repair below. The masses $6p_0$, $4p_0$ and at most $2p_1$ are correct and give $\mathbb P_{\rm cl}(B_2)=\tfrac23\mathbb P_{\rm cl}(B_0)$ and the lower bound.

## Repairs

**Repair of §1 ⟨2⟩1.**

⟨3⟩1. The restriction of the associator of $\mathcal H_3$ to $\{g_0,g_1,g_2\}$ has trivial class in $H^3(\mathbb Z/3,U(1))$.
**Proof.** HJ10 §2 sets every associator with an invertible outer edge to one. The class is invariant under unitary monoidal equivalence, so it is trivial also for the $P$–$P$ bimodules of Grossman–Snyder, Definition 3.19, p. 23.

⟨3⟩2. There is a unitary $h_0:\alpha^3\to1$ whose two reductions $\alpha^4\to\alpha$ agree.
**Proof.** ⟨3⟩1 gives a normalised trivialising cochain.

⟨3⟩3. $h_a=(h_0\otimes1_a)$ composed with the module associator $\alpha(\alpha(\alpha a))\to\alpha^3a$ satisfies $Dh=hD$ for every height $a$.
**Proof.** The coherence pentagon of the 2-category with ⟨3⟩2.

⟨3⟩QED. This is the claim of ⟨2⟩1.

**Repair of the §2 QED.**

⟨3⟩1. $p_1\le2\delta p_0$.
**Proof.** $p_0+p_1+p_2=1$ and $p_2=Qp_0$ give $p_1=1-(1+Q)p_0$. A103.2 (4) gives $p_0\ge(1+\delta)^{-2}$, hence $1\le(1+2\delta+Q)p_0$. Subtract $(1+Q)p_0$.

⟨3⟩QED. The rank-one mass is at most $2p_1\le4\delta p_0$, so $Z_1/Z_0\ge\tfrac14\cdot4p_0/(10p_0+4\delta p_0)$.

## Scope of acceptance

Accepted on the A103.1 checkerboard at zero staggering, $0<t<\lambda$, even $N\ge6$, $M=2m$, full closed path trace of the stated base colour, with the twist the left action of $\alpha=g_1$. Equation (2) is accepted at $M=N$, $t=\lambda/2$. No large-size statement, travelling probe or other seam is claimed or accepted. Nothing is rejected.
