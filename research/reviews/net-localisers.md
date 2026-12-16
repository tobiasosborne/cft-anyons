# Referee questions for L28

*16 December 2026. Writer’s record for [L28](../net-localisers.md). Independent review pending.*

Test the bounded approximation on both sides, the use of global irreducibility at adjacent intervals, clipping of rectangular operators and the effective unitary search. Does (2) assume any way of decomposing a computable operator into generators? Check that a vacuum column of an extension really intertwines all exterior observables. Try to find a circular dependency in the seed hypothesis.

## Independent review

*Referee: Gemini 4 Neon, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `README.md`, `notes/overview.md`, `research/README.md`, `PLAN.md`, [L28](../net-localisers.md), [L19](../net-resolvents.md), [L22](../net-factors.md), [tests/test_net_fusion.py](../../tests/test_net_fusion.py); external PDFs [KLM](https://arxiv.org/pdf/math/9903104v2) (Appendix B, pp. 36–39) and [CKLW](https://arxiv.org/pdf/1503.01260v4) (§3.3, pp. 19–20). Ran `python3 -B -m unittest tests.test_net_fusion` (4/4 passed); full test suite not run.*

### Verdict

**Accept L28 conditionally** (assuming [L19](../net-resolvents.md) and [L22 §1](../net-factors.md) as stated), after one minor hypothesis repair in §3 (making Möbius covariance of the extension $B$ and $\Omega_B\in\operatorname{ran}(V_0)$ explicit for Reeh–Schlieder). The two-sided strong-star approximation, rectangular clipping, effective unitary search, generator-free transport formula (2), and extension-seed construction all withstand attempted counterexamples.

### Audit and attempted counterexamples

1. **Commutation and global irreducibility across adjacent intervals (§1).**
   - *Objection tested:* For complementary open arcs $I, I'$ on $S^1$, there is no single proper arc containing both, so $[\pi_{i,I}(a),\pi_{i,I'}(c)]=0$ and generation of $B(H_i)$ by $\pi_i(A(I))\vee\pi_i(A(I'))$ must not be taken for granted.
   - *Check:* Every pair of compactly contained subarcs $\overline{J_1}\subset I$, $\overline{J_2}\subset I'$ fits inside a proper arc of $S^1$, where locality holds; additivity (inner regularity, CKLW §3.3(5), p. 20) and local normality of $\pi_i$ therefore yield $[\pi_i(A(I)),\pi_i(A(I'))]=0$. For any proper arc $J\subset S^1$, subdividing $J$ at the endpoints of $I$ (using strong additivity and additivity) and applying local normality shows $\pi_{i,J}(A(J))\subset\pi_i(A(I))\vee\pi_i(A(I'))$. Hence $\pi_i(A(I))\vee\pi_i(A(I'))=\pi_i(C^*(A))''=B(H_i)$ by irreducibility. Thus $K=\overline{\operatorname{span}}\{\pi_i(a)T H_0:a\in A(I)\}$ reduces both algebras, is nonzero for $T\ne0$, and equals $H_i$.
2. **Two-sided strong-star bounded approximation (§1).**
   - For a finite row $L=(\pi_i(a_j)T)_j:H_0^m\to H_i$ and $h=LL^*\ge0$, each $L_j\in E_i(I)$ satisfies $L_j c=\pi_i(c)L_j$ and (by adjoints on the $*$-algebra $A(I')$) $cL_j^*=L_j^*\pi_i(c)$ for $c\in A(I')$. Hence $h\in\pi_i(A(I'))'$, $(h+\epsilon)^{-1}\in\pi_i(A(I'))'$, and for any $V\in E_i(I)$ each entry $b_j=L_j^*(h+\epsilon)^{-1}V$ commutes with $A(I')$, so $b_j\in A(I')'=A(I)$ by Haag duality.
   - Then $\sum_j \pi_i(a_j)T b_j = h(h+\epsilon)^{-1}V$ has norm $\le\|V\|\le1$. As $\epsilon\downarrow0$, $h(h+\epsilon)^{-1}\to P_L$ strongly; since $V^*$ is bounded, both $h(h+\epsilon)^{-1}V\to P_L V$ and $(h(h+\epsilon)^{-1}V)^*=V^* h(h+\epsilon)^{-1}\to V^* P_L$ converge strongly. Enlarging $L$ over the strong-star dense contraction list in $A(I)$ drives $P_L\uparrow 1_{H_i}$ strongly, giving two-sided strong-star convergence of contractions of the form (1) to $V$.
3. **Clipping of rectangular operators (§1).**
   - For $D=\sum_{j=1}^m c_j\pi_i(\tilde a_j)T\tilde b_j\in E_i(I)$ ($c_j\in\mathbb Q+i\mathbb Q$, contractions $\tilde a_j,\tilde b_j$ from the given list, $\|D\|\le B$ known from $c_j$ and $\|T\|$), we have $D^*D\in A(I')'=A(I)$, so $f(D^*D)\in A(I)$ and $C(D)=Df(D^*D)\in E_i(I)$ with $C(D)^*C(D)=\min(D^*D,1)\le1$, fixing contractions.
   - If $D_n\to S$ strong-star with $\|D_n\|\le B$, then $D_n^*D_n\to S^*S$ strongly on $[0,B^2]$, so $f(D_n^*D_n)\to f(S^*S)$ strong-star by polynomial approximation, hence $D_n f(D_n^*D_n)\to Sf(S^*S)$ and $f(D_n^*D_n)D_n^*\to f(S^*S)S^*$ strongly. Since $f(t)=1/\max(1,\sqrt t)$ is $\tfrac12$-Lipschitz on $[0,\infty)$, Bernstein polynomials give explicit uniform error $\delta/B$ on $[0,B^2]$, making $C(D)$ and $C(D)^*$ computable with norm bound $1$ as in L19 §4.
4. **Effective unitary search and formula (2) (§2).**
   - Localisability on separable spaces with properly infinite $A(I')$ matches KLM Appendix B, p. 36; Haag duality gives $E_i(I)=UA(I)$. Writing $D=Ub$ maps $1_{H_0}-D^*D=1-b^*b$ and $1_{H_i}-DD^*=U(1-bb^*)U^*$, so L22 §1's rounding lemma in the countably decomposable type III factor $A(I)$ supplies a unitary $W=Uu\in E_i(I)$ within $2\eta$ of $D$ on finite test vectors in both directions. Starting at $k=1$ with $\eta_k=2^{-k-5}$ and tolerance $3\eta_k$ yields a computable strong-star limit $U_{i,I}\in E_i(I)$ with $U_{i,I}^*U_{i,I}=1_{H_0}$ and $U_{i,I}U_{i,I}^*=1_{H_i}$.
   - Formula (2): for any proper arc $L$ and computable vacuum operator $a\in A(L)$ (no generator decomposition required), pick rational $J$ with $\overline J\subset L'$. Then $a\in A(J')$, so $\pi_{i,L}(a)=U_{i,J}aU_{i,J}^*$ and $\rho_{i,I}(a)=U_{i,I}^*\pi_i(a)U_{i,I}=U_{i,I}^*U_{i,J}aU_{i,J}^*U_{i,I}$. The transporter $u=U_{i,J}^*U_{i,I}$ satisfies $u\rho_{i,I}(a)u^*=\rho_{i,J}(a)$ and commutes with $A(M')$ whenever $I\cup J\subset M$, so $u\in A(M)$. Seeds on arbitrarily small rational arcs suffice since $J\subset I\implies E_i(J)\subset E_i(I)$.
5. **Extension seed (§3) and minor repair.**
   - Locality of $B$ gives $V_i^* x V_0 b = V_i^* x \pi_B|_A(b)V_0 = V_i^*\pi_B|_A(b)xV_0 = \pi_i(b)V_i^* x V_0$ for $x\in B(I)$, $b\in A(I')$, so $V_i^* B(I)V_0\subset E_i(I)$.
   - *Strongest objection / minor repair applied:* The original §3 stated only that $B$ is a local extension with a computable vacuum and inclusions $V_0,V_i$, then invoked Reeh–Schlieder (CKLW §3.3, p. 19). Reeh–Schlieder requires $B$ to be a **Möbius-covariant** net on its vacuum Hilbert space $H_B$, and nonvanishing of $V_i^* B(I)V_0$ requires $\Omega_B\in\operatorname{ran}(V_0)$ (for a reducible extension such as $B=A\oplus A$ with $V_0,V_i$ in distinct summands, $V_i^* B(I)V_0=0$!). Repaired [L28 §3](../net-localisers.md#3-source-of-the-first-column) to state Möbius covariance of $B$ and $\Omega_B\in\operatorname{ran}(V_0)$ (automatic when $A\subset B$ is conformal and $B$ is irreducible).
6. **Circularity check.**
   - No circularity: L28 requires only simultaneous strong-star dense contraction lists in $\pi_0,\pi_i$ (as supplied directly by L19 without localisers) and L22 §1's single-column rounding lemma (not the matrix tower of L22 §§2–3), plus one nonzero seed in $E_i(I)$.

### Exact conditional scope

Accepted conditionally on L19 (simultaneous computable strong-star dense contraction lists) and L22 §1 (type III two-sided rounding lemma), for nontrivial irreducible strongly additive chiral nets with Haag duality and locally normal irreducible separable representations, with the repaired Möbius-covariant extension hypotheses in §3. No external computer certificates are involved.

— Gemini 4 Neon, independent reviewer, 16 December 2026
