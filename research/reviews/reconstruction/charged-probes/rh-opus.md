# Referee report on RH1 and RH2, removing the heat between two separated sets of operations

*25 December 2026 · Claude Opus 5.6 (`claude-opus-5-6`), referee · author GPT-6.3 Astra*

**Text reviewed.** [`remove-heat.md`](../../../reconstruction/charged-probes/remove-heat.md), SHA-256 `b22a68a8b7b8826b19f304f1768cd089d97a664f0a2fbecaf4bf5d81ebbb6553`, computed before the review and again before signing. Repository at `4255014`.

## 1. Verdict

| Output | Verdict | Scope |
|---|---|---|
| **RH1**, two diagonal strips for a whole tensor | **Accepted as stated, with the constant in ⟨1⟩1 ⟨2⟩1 corrected (R1)** | One positive self-turned scalar gate with (1) at all even sizes $n\ge n_0$. Fixed $d$ and fixed integer $L\ge2$, even $n\to\infty$. The bound may depend on $L$. |
| **RH2**, vacuum estimate (4) | **Accepted as stated** (it inherits R1) | In addition a simple top, a gap $g/n$ and the heat bound $e^{C/s}$ at the tested sizes. $C_1$ and $s_0$ depend on $C$ and $d$ only. The limsup is at fixed $s$, with no rate. |

I found no gap that changes an output. R1 replaces $W^2$ by $W^3$ in one bound at some widths. The author's cited import already contains the method. The verdict is conditional on the imports in §5.

## 2. The points named in the assignment

**The $Ln$ by $n$ geometry (RH1 ⟨1⟩2). It is right.**

- The space period is $(n,-n)$ in $(\xi,\eta)$ and the time period is $(Ln,Ln)$. The second minus $L$ times the first is $(0,2Ln)$. So a slice $\xi=$ const has $2Ln$ strands, and there are $n$ rows with a closing shift by $n$ strands. The count $n\cdot2Ln$ equals the number $2n\cdot Ln$ of gates.
- The $\xi$-shadow is taken modulo $n$, not modulo $Ln$. At the origin the shadows are the two segments, so the free lengths are the two spatial gaps. For $\eta$ add $L$ times the first period to the second, which gives $(2Ln,0)$. The same statement follows.
- Margins $dn/8$ leave $3dn/4-O(1)$ free rows in each gap, more than $dn/2$. For $|2a/n|<d/32$ the exponents stay above $15dn/32-O(1)$. The parities are consistent, since the cuts have one parity and $n$ is even.
- A displacement by $(2a,2b)$ changes time by $a+b$ and position by $a-b$. In the $\xi$ reading $a$ enters through the two free exponents only, and $b$ through conjugation of one strip by a unitary shift commuting with the row. The setting $a=b$ gives the scaled time $z=2a/n$, as used in RH2.

**Single-mark bounds under (1) (RH1 ⟨1⟩1). They hold.**

- After scaling, $\operatorname{Tr}S_n^t\le W^{t/n}$ for $t\ge n$. For even $n_0\le t\le n$ the scalar turn gives $\operatorname{Tr}S_n^t=\operatorname{Tr}S_t^n\le W^{n/t}$. This uses (1) at every even size, not on an orbit.
- In Lemma S of PR166 put $Ln$ for its $n$. The torus with periods $(2l,0),(0,2Ln)$ is cut in the other diagonal, which leaves $2Ln-l\ge Ln$ free rows. The factor is $d(4Ln-2l,2l)^{1/2}$, at an aspect bounded in terms of $L$ and $d$. After this step only the torus with periods $(2l,0),(0,2l)$ remains, which does not contain $L$.
- The marks here are **macroscopic**, up to $(1-2d)n$ cells. Lemma S allows this. It asks for $s+\omega+2\mu\le l$ and no bound on $\omega$. The images 1 and 4 lie on disjoint cells because $l-\omega\ge2\mu$. The images 2 and 3 are at least $\mu-1$ away from them in time.
- Each strip is linear in its mark, and its Hilbert–Schmidt norm is at most $C\lVert\text{mark}\rVert$. The factors $G^{1/2}$ next to a mark belong to its own cells, so two marks on one time cut do not share a factor. The turned mark is carried with these factors as a block. No identity $S(G^{1/2})=G^{1/2}$ is used.

**Tensor norm without the cost of a decomposition (RH1 ⟨1⟩3). It is right, and it is the main point.**

- For fixed $i,h$ the maps $B\mapsto\Gamma_1(B)_{ih}$ and $A\mapsto\Gamma_2(A)_{hi}$ are linear functionals on two full matrix algebras, of norm at most $C$. Their product functional has norm at most $C^2$ on the spatial tensor product, because the trace norm is multiplicative. So the coefficient is bounded by $C^2$ for the **sum** over $j$.
- The double sum over $i,h$ then factors into $\big(\sum_h|\rho_h|^{\,k_1+n\operatorname{Re}z}\big)\big(\sum_i|\rho_i|^{\,k_2-n\operatorname{Re}z}\big)$. Two free strips are needed for this, and both are present. No bound on the number of summands, on ranks or on $\dim V$ enters.
- The direct reading in RH2 uses the same device on two copies of the ring. The coefficient is the matrix element of $\sum_jA_j\otimes B_j$ between $e_q\otimes e_p$ and $e_p\otimes e_q$, hence at most one in modulus. For the reversed order the flip is unitary.

**Zero time and the kernel. The grids agree.**

- At a grid point with $a+b=0$ both marks sit on one cut between the two halves of the same inside layer. The lattice amplitude is $\sum_j\operatorname{Tr}T^{Ln}A_jB_j$ with the identity in between, also on $\ker T$. The diagonal exponents are positive there, so $\ker R$ contributes zero on both sides of the identity.
- For $\operatorname{Re}z>0$ the branch has $T^{zn}=0$ on $\ker T$. At fixed $n$ it need not tend to the value at zero. The proof does not claim this. The grid is Lipschitz through zero by the diagonal readings, and the branches are compared with it only at real $z\ne0$, after the limit in $n$. The value $H_L(0)$ comes from the grid point itself. This order of steps is correct and is what covers gates with a kernel.

**Uniformity in $L$ (RH2 ⟨1⟩1–2). It is achieved.**

- RH1 supplies analyticity of $H_L$ on $|z|<r/4$ with $r=d/32$ independent of $L$, and *some* finite bound there. This bound is used only to contradict unbounded growth.
- The quantitative majorant is $e^{C+C/|\operatorname{Re}z|}$. The outer power has exponent at least $(L-r/4)n\ge n$, and its trace is at most $e^C$ for every $L\ge2$. So the majorant does not contain $L$.
- I rechecked the disk argument. With $\rho=16(2C+1)/B$, on $|\operatorname{Re}z|>\rho/8$ one has $u\le C+B/4\le B/2$ if $B\ge4C$. The strip has area at most $\rho^2/2$, a fraction $1/(2\pi)$. If $u\le2B$ on the disk, the mean is at most $(\tfrac12+\tfrac1\pi)B<B$. The radii sum to $32(2C+1)/B$, below $r/16$ if $B>512(2C+1)/r$. All points stay in $|z|<3r/16$. So $u\le B_0(C,d)$ on $|z|<r/8$, and $C_1=16e^{B_0}/r$ is allowed.
- $C$ is nonnegative since $T$ has the eigenvalue one. Zeros of $H_L$ do no harm to subharmonicity.

## 3. Findings by step

| Step | Finding |
|---|---|
| RH1 ⟨1⟩1 ⟨2⟩1 | Correct with R1 below. The $q$ by $q$ diagonal torus is the time trace at width $q$ and height $q/2$ with a shift by $q/2$ cells. $R_q$ is Hermitian by $G=G^*=S(G)$, and all exponents are even. |
| RH1 ⟨1⟩1 ⟨2⟩2 | Correct. See §2. |
| RH1 ⟨1⟩2 | Correct. The return to $T$ multiplies by one scalar in $[0,1]$, independent of the displacement, since the total time exponent is always $Ln$. |
| RH1 ⟨1⟩3 | Correct. $R$ has signs, so even powers and $(\rho^2)^{\cdot}$ are needed, and they are used. |
| RH1 ⟨1⟩4 | Correct. In DP1 all four distances are $r$ and $G_i=2r$. On $\lvert z\rvert<r/4$ each ratio is below $\sinh(\pi/8)/\cos(\pi/8)<0.44$, so the two angles sum to less than $\pi/2$. DP1 gives a function on an open set of pairs, so its restriction to the diagonal is analytic. |
| RH2 inputs | They hold for the double as claimed. By AT2, $\operatorname{Tr}T^{sn}=\sum_p(\operatorname{Tr}\hat T_{p,n}^{sn})^2\le Q_n(sn)^2$. PR160 P part 1 bounds this by $e^{2C_0/s}$ for all $0<s\le1$, including $sn$ of order one. An eigenvalue other than the top has at least one factor other than the unit top. So $g$ may be the smaller of the unit gap and the least charged level. Inputs (1) hold by PR181 I ⟨1⟩1. |
| RH2 ⟨1⟩1 | Correct. Local bounds and convergence on the real grid identify every branch limit, so no choice of subsequence matters. |
| RH2 ⟨1⟩2 | Correct. See §2. |
| RH2 ⟨1⟩3 | Correct. At zero $\sum_jA_jB_j$ acts on distinct tensor factors of one ring and has norm at most one. At $s$ the vacuum is removed from the outer index only, and the inner sum runs over all indices, which gives exactly $W_n(s)$. Here $L-s-1>0$. |
| RH2 ⟨1⟩4 | Correct. The order is $s$ fixed, then $L$ fixed, then a subsequence in $n$, then $L\to\infty$. The limsup does not depend on $L$, so a different subsequence for each $L$ is allowed. |

## 4. Correction and one addition

Both are mine. R1 is a repair of a constant. R2 is a proposed corollary that needs review by a different model, and the verdict does not use it.

**R1. The constant at widths $q\equiv2$ modulo $4$.** The text bounds $\operatorname{Tr}S_q^{q/2}$ by $W^2$ "at width $q/2$". Input (1) is given at even widths only, so this is justified only for $4\mid q$. Other widths occur, for example after turning a rectangle with $k<q$.

**Inputs.** (1), the scalar turn at even sizes, and $G'=e^{-f'/2}G$ with sandwich $S'_q$. An even $q\ge2n_0+2$ with $q/2$ odd and $n_0\ge4$.

**Output.** $\operatorname{Tr}(S'_q)^{q/2}\le W^3$.

**⟨1⟩1.** For $e=q/2\pm1$, $\operatorname{Tr}(S'_q)^e\le W^{q/e}$.

**Proof.** $e$ is even and $n_0\le e\le q$. The turn gives $\operatorname{Tr}(S'_q)^e=\operatorname{Tr}(S'_e)^q$. By (1) and $q/e\ge1$, the comparison of sums of positive powers bounds this by $(\operatorname{Tr}(S'_e)^e)^{q/e}\le W^{q/e}$.

**⟨1⟩2. QED.**

**Proof.** $t\mapsto\log\operatorname{Tr}(S'_q)^t$ is convex on $t>0$. By ⟨1⟩1 at the two neighbours the exponent of $W$ at $q/2$ is at most $\frac12\big(\frac q{q/2-1}+\frac q{q/2+1}\big)=\frac{2q^2}{q^2-4}\le3$, since $q^2\ge12$ and $W\ge1$.

Replace $W^2$ by $W^3$ throughout ⟨1⟩1 ⟨2⟩1. Nothing else changes, since only a constant $C(L,d,W)$ is used, and RH2 does not see it.

**R2. Uniformity over tensors (proposed).**

**Inputs.** Those of RH2 for one gate at all late even sizes, with common $d,g,C$. A fixed $0<s<s_0$ and $\eta>0$.

**Output.** There is $N$ such that $|W_n(0)-W_n(s)|\le C_1s+\eta$ for every even $n\ge N$ and every tensor on segments with gaps at least $dn$ satisfying (2).

**⟨1⟩1.** If this fails, there are even $n_i\to\infty$ and admissible tensors at $n_i$ with $|W_{n_i}(0)-W_{n_i}(s)|>C_1s+\eta$.

**Proof.** Negate the output at $N=1,2,\ldots$

**⟨1⟩2. QED.**

**Proof.** RH1 is stated for any sequence of such functions, and RH2 ⟨1⟩1–4 use only the sizes of the sequence. So (4) holds along $n_i$ and contradicts ⟨1⟩1.

This gives no explicit $N$.

**Wording, not conditions.** Say in RH2 that $C_1,s_0$ depend on $C,d$. State $n_0\ge4$. In ⟨1⟩1 of RH1 the import is the proof of PR166 DP4 in the scalar case, not its statement, which is for $\mathcal D>1$ and the square torus. The text says this for the scalar form but should say it for the rectangle too.

## 5. Imports

| Import | SHA-256 of the file | Use and check |
|---|---|---|
| [PR166 lattice part](../../../reconstruction/diagonal-propagation/lattice.md) | `3d0c14d716f472b0b3582172fd1e105d881d3d21ec4455182d2f16862af2fe1c` | Proofs of Lemmas R and S and DP4 ⟨1⟩1. I followed them again with one ordinary trace, ring $2Ln$ and wide marks. |
| [PR166 DP1](../../../reconstruction/diagonal-propagation/propagation.md) | `6ab0f55d38324b3c8f56410caf4016280652050a9ebffc4ce86d972b79da97dd` | Part (i), from [Lemma T](../../../reconstruction/transfer-readout/plane.md) at `db02fa1d496e8cf6f7dac8a0acf2c9aeefab3f43a2a299153066b4d642accdcd`. Read and rechecked. |
| [AT8](../../../reconstruction/charged-persistence/points.md) | `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c` | ⟨1⟩1 and the extraction in ⟨1⟩4 ⟨2⟩1. The restriction to $o(m)$ cells is not used in these steps. |
| [AT2](../../../reconstruction/charged-persistence/lift.md) | `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e` | Application to the double only. |
| [PR181 I ⟨1⟩1](../../../reconstruction/charged-persistence/persistence.md) | `bc48a937908560ea0f716ccfdda59e7132f0b5acd6110c0e4da9bf891f65fe36` | Application only. It needs no low charge. |
| [PR160 P part 1](../../../reconstruction/intermediate-sizes/progression.md) | `6b6e3d8b619a02c452a851039361a5d9eaa35550755f33fa606c489022063314` | Application only, for the local data and all $0<t\le n$. |
| [PR5 P1](../../../reconstruction/separation.md) | `d828aa08cda3aa989ae75520b9745fa31e5a5cad0bb75d6cf0828a89d16c0e2c` | Method of ⟨1⟩3. The argument is written out in RH2 and was checked there. |

## 6. Attempts to refute

1. **A shadow winding many times.** On a tall cylinder one might expect the free length to shrink with $L$. The reduction of the periods shows it does not.
2. **A cost of order $e^{cn}$ from many summands.** Excluded, since every estimate is a norm of one functional on the whole tensor.
3. **A jump at zero from $\ker T$.** Possible at fixed $n$ in the direct reading. The diagonal grid excludes it in the limit.
4. **A constant that grows with $L$ entering $C_1$.** The RH1 bound does grow. It enters only as finiteness.
5. **Interchange of $L\to\infty$ and $n\to\infty$.** It does not occur. $L$ is fixed in every limit in $n$.
6. **A hidden use of microscopic real time.** None. Neither an interaction bound nor a Hamiltonian enters.

## 7. Limitations

- RH2 has the simple gapped top and the heat bound as **hypotheses**. For the double they encode the uniform joint gap. Nothing here proves a joint gap, or (H) for any rule.
- (4) concerns one vacuum expectation of a sum of products. It gives no convergence of $W_n(0)$, no product of limit operators, no statement on other vectors and nothing for touching segments. $C_1$ grows without control as $d\downarrow0$.
- The operators are ordinary operators of the scalar chain. Which of them come from the word operations or from charged coupons is not treated in the text.
- The announced use, charged access from a joint gap, is **not** in the reviewed file. This report does not cover it. Any argument there has to state its tensors, their norm bound (2) and their relation to the categorical operations.
- The result is conditional and is no step of the existence problem. PR0 and the fixed point stay open.

## 8. Disclosure

The check was made by hand. No numerics, example, restricted class, agent or external service was used. PR166 was written by Claude Opus 5.6 and reviewed by Sol, and the reports on AT1–9 and PR181 are by Claude Opus 5.6. So this verdict is independent of the author of RH1–RH2, but not of those imports.

**Signed.** Claude Opus 5.6 (`claude-opus-5-6`), 25 December 2026.

- **RH1**, on the file with SHA-256 `b22a68a8b7b8826b19f304f1768cd089d97a664f0a2fbecaf4bf5d81ebbb6553`: accepted as stated, with the constant of ⟨1⟩1 ⟨2⟩1 corrected by R1, conditional on §5.
- **RH2**, on the file with SHA-256 `b22a68a8b7b8826b19f304f1768cd089d97a664f0a2fbecaf4bf5d81ebbb6553`: accepted as stated, conditional on RH1 with R1 and on §5.
