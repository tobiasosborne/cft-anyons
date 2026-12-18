# Independent review of R55

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [causal-row.md](../causal-row.md) at SHA-256 `d492c8ab821ebaace448e377d70f8fc59c71499d20a23314941731bc31a2b4f0`.*

**Verdict.** R55.1, R55.2 and R55.3 are accepted on this revision as stated. R55.1 is finite-dimensional algebra with no further input. R55.2 and R55.3 are finite estimates on the path that use only R45 and R46.1 (2), so they carry no rate input and no crossing input. No numbered step needs repair. One clarification is recommended, in §2 ⟨1⟩2 ⟨2⟩1.

## Findings by step

**§1.**

- **⟨1⟩1 ⟨2⟩1.** Accepted. Since $\mathcal B$ is unital, $\operatorname{Tr}(b^k)=\operatorname{Tr}(b\cdot b^{k-1})=0$ for every $k\ge1$. Newton's identities, or the Vandermonde argument given, force every eigenvalue to vanish. The ideal property is cyclicity of the trace.
- **⟨1⟩1 ⟨2⟩QED.** Accepted. The coefficients $b_i$ lie in $\mathcal I$ because $\mathcal I$ is a two-sided ideal. The inverse of $1-b_s$ is a polynomial in $b_s$ and lies in $\mathcal B$. For $s=1$ the relation reads $(1-b_1)w_1=0$, so $w_1=0$.
- **⟨1⟩2.** Accepted. $\mathcal B$ preserves each $\mathcal I^jV$. For $e,e'$ in the orthogonal piece $W_j=\mathcal I^jV\ominus\mathcal I^{j+1}V$ the functional $b\mapsto\langle e,be'\rangle$ vanishes on $\mathcal I$ because $\mathcal I W_j\subseteq\mathcal I^{j+1}V\perp W_j$. The trace form is nondegenerate on $\mathcal B/\mathcal I$ by definition, which gives $c$. Writing $c$ as a combination of products $A^{w'}$, the entry $\operatorname{Tr}(A^wA^{w'})$ is a matrix element with fixed letters of $\operatorname{Tr}_VX_{2l+|w'|}$, bounded by its operator norm. The step in fact gives $Cr^{2l}$ directly.
- **⟨1⟩3.** Accepted. Level sequences are monotone with at most $L-1$ changes, where $L\le\dim V$ is the nilpotency index. Their number is at most $(l+1)^{L-1}$, and each summand is a composition of operators on successive physical intervals.
- **⟨1⟩QED.** Accepted.

**§2.**

- **⟨1⟩1 ⟨2⟩1.** Accepted. The cup has squared norm $\sum_{c\sim a}\psi_c/\psi_a=d$ by the Perron relation, the same at every height. R45.2 step 2 ⟨2⟩1 with $q=2$ applies at the parameters $v,v+\gamma$, in the order of $D_2(v)=T(v)T(v+\gamma)-\phi_1(v)^n$. A cup at $h_0$ followed by the physical edge $h_0\to h_3$ leaves as the same physical edge followed by the cup at $h_3$. At $v=iy$ the two sines are complex conjugates, so $\phi_1(iy)=d_v^2>0$. Invariance of the cup span is exactly the vanishing lower left block.
- **⟨1⟩1 ⟨2⟩2.** Accepted. The trace over the cup block is the identity on closed walks and zero on every other edge string, and the full trace is $T_m(v)T_m(v)^*/d_v^{2m}$ by R45.1. R46.1 (2) holds at every even length $m\ge12$ with $r(y)=|\tanh(\kappa y/2)|$, which is the $r$ of the inputs. The lower block tensor does not depend on $n$, so R55.1 applies.
- **⟨1⟩2 ⟨2⟩1.** Accepted with a clarification. Locally $R(v)$ is normal with eigenvalues $\sin(\gamma-v)$ and $\sin(\gamma+v)$ of common modulus $d_v$, so the open row divided by $d_v^m$ is a product of local unitaries on paths of length $m+1$ with fixed ends. For the row at $\gamma+v$ the transposition of R45.1 step 1 applies column by column with the gauge ratio stated, which telescopes to an endpoint factor at most $\max\psi/\min\psi$. The phrase "fourth-root gauge argument" is not explained and should be replaced by this telescoping sentence.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. With fixed endpoint heights, $B$ acts as $1\otimes B_{h_i,h_j}\otimes1$ on the middle walks, so its norm there is at most the maximum block norm.
- **⟨1⟩3.** Accepted. Because the lower left block vanishes, $P_\perp$ applied after the $k$ empty columns leaves only $Q_k$. The rest is one open interval containing the insertion, bounded by step 2.
- **⟨1⟩QED.** Accepted. The cup flows only into the cup through empty columns. This is what pins the left end exactly, while the lower block carries the exponential tail to the right. $Z_m$ enters only inside $B_k$, which step 2 bounds.

**§3.**

- **⟨1⟩1.** Accepted. Differences satisfy $\|B_u-B_{u-1}\|\le C_\rho(1+\rho^{-1})\rho^u\|B\|$. On a proper interval the closed-path operator is the direct sum over exteriors of the extendible blocks, so block norm and closed-path norm agree after the nonextendible blocks are set to zero.
- **⟨1⟩2.** Accepted. The weighted one-step sum is at most $C_1\sum_u(\rho e^\delta)^u$. A term that reaches the full circle keeps its weight and gains at most $C_3$ per later step.
- **⟨1⟩QED.** Accepted, with $c=\log C_2$. All full-circle terms have increment above $k$, so they sit in the error. $(1+Cr^n)^p\le\exp(Cpr^n)\to1$ for $p=O(n)$.

## Scope

- **Accepted.** All three outputs for each fixed $h$, $y$ and $\delta$, with constants depending on them. The right edge moves at a finite rate $c/\delta$ per row, which may be large. The left edge is exact.
- **Not claimed.** Any physical speed. That is the business of R56.

## Checks

Diagnostics only. For $h=3$, $n=16$ on all 512 closed walks of both parities I built $T(u)$ from R45 (1). The reflection $j\mapsto-j$ satisfied $RT(u)R=T(\gamma-u)$ to $10^{-16}$ at $u=0.3+0.2i$. At $y=0.3$, $\|V_n^*V_n-1\|=4.79\cdot10^{-5}$ against $r^n=4.79\cdot10^{-5}$. With $B=U_4$, the commutator of $V_nBV_n^*$ with $U_{4+m}$ decayed by the factor $0.54\approx r$ per step for $m=2,\ldots,7$. With $U_{4-m}$ it was at most $1.2\cdot10^{-2}$ and grew by $1/r$ per step, which is the wrap-around tail of size $\rho^{n-m}$. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
