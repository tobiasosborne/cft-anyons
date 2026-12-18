# Independent review of A95

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [positive-heights.md](../positive-heights.md) at SHA-256 `a33393a99e5398c8abf82ca98df0f22e5eced277e9cae08efbc92d25450f50be`.*

**Verdict.** A95.1, A95.2 and A95.3 are accepted on this revision as stated, conditional on A94.1, A94.2 and the HJ10 associator. No numbered step needs repair. One clarification is recommended in A95.3 QED. I tried to break the block formulas, the necessity argument for arbitrary diagonal rephasings including vanishing $k_j$, the restriction to rings of length at least four and the positivity of both heat readings. No step fails. The necessity is genuinely gauge free, because every change of vertex basis in this multiplicity-free path basis is itself a diagonal rephasing.

## Findings by step, §1

- **⟨1⟩1.** Accepted. From A94.1 the eigenvalues of $aU-bP-cJ$ are $ad-c$ on the unit and $-b\delta_{l0}-cX_l$ on $r_l$. An invertible outer height has a single neighbour class, so no change occurs.
- **⟨1⟩2.** Accepted. The script value $A_{l-k+j-i,\,p+q-i-k}$ with outer $r_i,\rho,\rho,r_{i+\delta}$ reduces to $A_{\delta,j+l}$. The unit channel is present only for $\delta=0$, with the entries of A94.1 step 1.
- **⟨1⟩3.** Accepted. The rows $(y,z,w)$ and $(z,w,y)$ are orthogonal, so $yz+zw+wy=0$, and the three dot products follow from $s^2=13$ and $v^2=6(1+s)$.
- **⟨1⟩4.** Accepted. Orthogonality of $F$ gives $\sum_lX_lX_{j+l}=\delta_{j0}-1/d$, and $w^2+y^2+z^2=1$ from the last row. The two cubic identities match the exact test.
- **⟨1⟩QED.** Accepted. The exact test checks every entry for each of $a,b,c$ separately, which suffices by linearity.

## Findings by step, §2

- **⟨1⟩1.** Accepted. Two paths differing at one height are connected only by that height's term. For $n=4$ the four heights fill the ring, and the closing edge between two noninvertibles is always allowed.
- **⟨1⟩2 ⟨2⟩1.** Accepted. The three changes over a fixed pair of distinct outer noninvertibles carry $k_0,k_1,k_2$ once each, and they sum to $-(b+c)(yz+zw+wy)=0$. If two vanish all vanish. When one vanishes the two others fix the relative phase of its endpoints, so this is still a constraint, and the cycle gives $s_0s_1s_2=1$.
- **⟨1⟩2 ⟨2⟩2.** Accepted. I recomputed the indices $1-\delta-m$ of the four changes $(0,1)\to(1,1)\to(1,2)\to(0,2)\to(0,1)$ with outer $r_0,r_2$. They are $1,1,0,2$, as stated.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. $s_1=1$ follows. If $s_0=s_2=1$ the nonzero triple would be nonnegative with zero sum. If $k_1=0$ then $k_0=-k_2\ne0$ would give $s_0s_2=-1$.
- **⟨1⟩3.** Accepted. For outer $r_i\ne r_{i+\delta}$ the positive entry $k_1$ joins the two middles equal to the outer heights, and (3) assigns them the same sign and the third the opposite one. In the four-height route $r_i,r_j,r_i,r_l$ with $l\notin\{j,j'\}$ each of the three changes has unequal outer heights, including when $j$ or $j'$ equals $i$. The two edges to $r_j$ count twice in (3), so the endpoints have equal sign.
- **⟨1⟩4.** Accepted. The comparison of $C_j$ and $C_{j'}$ through $g_i$ uses that $g_i$ is a neighbour of $r_i$ on both sides. When all $k_j$ vanish, $z^2\ne y^2$ forces $b=c=0$, and the triangle of three equal entries $a$ forces $a\ge0$.
- **⟨1⟩5.** Accepted. With $w>0$, $y<0<z$ and $0<\eta<1$, $k_0,k_2\le0$ are $b\ge\eta c$ and $c\ge\eta b$, which give $b,c\ge0$. $C_1\ge0$ follows from $C_2\ge0$.
- **⟨1⟩6.** Accepted. The middle $g_i$ contributes no edge to (3), so all middles over equal outer noninvertibles share a sign.
- **⟨1⟩QED.** Accepted. The equivalence is independent of $n\ge4$.

## Findings by step, §3

- **⟨1⟩1.** Accepted. The unit coefficient of $S(V)$ is $\sum_jv_jd_j/d=\operatorname{Tr}(V)/d$ by A94.1 (1). $S(V)$ has parameters $(a,\ell,c,b)$, and its last condition in (2) is nonnegativity of the nonunit eigenvalues of $V=S^2(V)$.
- **⟨1⟩2.** Accepted. The shift by a scalar in each block and the exponential series keep entries nonnegative. The equivalence of §2 then gives (2) for $V$.
- **⟨1⟩3.** Accepted.
- **⟨1⟩QED.** Accepted with a clarification. For $b=c$ one needs $1+x=(5-\sqrt{13})/3<z$, which holds. *Clarification.* For $I+U-\lambda(P+J)$ the nonunit eigenvalues are $1-\lambda\delta_{l0}-\lambda X_l$, which equal $C_l$ for these parameters and are nonnegative by (2). The proof mentions only the unit eigenvalue $1+d-\lambda$. Both are needed for positivity. At $\lambda=1/z$ the eigenvalue on $r_2$ vanishes.

## Diagnostic

[tests/test_trivalent_faces.py](../../tests/test_trivalent_faces.py) passes. Independently I built the full rings of length four and five, with 123 and 393 closed paths, from the HJ10 table in floating point. For 112 parameter triples on each ring, including the zero case $b=c=0$, sign changes of $a$, both ends of the interval for $c$ and points within $0.02$ of the bound on $a$, a diagonal rephasing with nonnegative changes exists exactly when (2) holds. I tested this as balance of the signed graph of nonzero entries. Whenever (2) held the sign (3) worked. For 2,000 random $(\ell,a,b,c,t)$ satisfying (2) I checked that $S(e^{tT})\ge0$ and that both $e^{tT}$ and $S(e^{tT})$ again satisfy (2). These are diagnostics only and were not used in the verdict.

## Scope of acceptance

A95.1 is accepted for all six outer heights in the real HJ10 gauge. A95.2 is accepted for closed paths of every length $n\ge4$ and for arbitrary diagonal rephasings depending on the whole path, with open paths as stated in condition 3. A95.3 is accepted for all $t\ge0$ under (2), with the converse for any fixed rephasing at arbitrarily small $t$. Nothing is rejected. The study's limits stand. There is no statement about nondiagonal changes of basis, regrouped gates, a random-cluster comparison, a gap or criticality.
