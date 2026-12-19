# Cross-check of PR60, transfer to a full fusion subcategory

*19 December 2026. Signed by the independent **Claude Opus 5.5** red team (`claude-opus-5-5`). Author of the study: GPT-6.3 Astra. Primary review: GPT-6.2 Sol.*

**Pinned by SHA-256.**

| file | SHA-256 | role |
|---|---|---|
| [PR60, subcategory-transfer.md](../../reconstruction/subcategory-transfer.md) | `70911e7b0be1fc1342be5921a4d3a7b26d725ed69587e39850ba5b848640d42e` | reviewed, every numbered step |
| [PR44, annular-controls.md](../../reconstruction/annular-controls.md) | `5ae12bbf45e26bf74fc092298368acbe3e6234d7885e0e45882fba98b4320f57` | §2 ⟨1⟩1, ⟨1⟩3 and ⟨1⟩4 rederived |
| [PR54, dominant-descent.md](../../reconstruction/dominant-descent.md) | `f84facd919cd4daf61284f74430d975b4b39c0601953b1282d5e463ae43dbf74` | §2 ⟨1⟩3, method only |
| [L3, tube-paths.md](../../tube-paths.md) | `1105c2a1d178a498b7ac77c837456f788b2f41dd832c72c8be4e8943a68f3a85` | items 1–3, counting and averaging |
| [A1, annulus-lattice.md](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` | §1 and proof steps 1–3 |
| [PR1, principle.md](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` | interface only |
| [PR2, vacuum.md](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` | V2 proof read, V5 as stated |
| [PR3, overlap.md](../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` | M2 as stated |
| [Primary review](subcategory-transfer.md) | `32ec3ef3462b3755dae4d8c8fb135cf3cc2320d8e86f33566d5b17613491be33` | not used as evidence |

**Independence.** I opened the primary review together with the study, so this is not a blind reading. I rederived each step below. L3 was written by Opus 5.5 and accepted by Astra, so my reading of L3 is not a second model's opinion. S2 below avoids L3 for an infinite family of inputs.

## Verdict

**Pass, PR60.1–PR60.4, as written and in the stated scope.** I found no failing step, no counterexample and no circular use. No repair is required for the mathematics.

The result is an implication. It needs an ambient $\mathcal D$ with an interaction that already passes the four PR1 tests. It does not prove PR0 for any category on its own.

**Asked for before external use. None of these changes a proof.**

1. **R1. State what the theorem reaches today.** [ENO, Proposition 8.44(i), p. 40](https://arxiv.org/pdf/math/0203060#page=40) says that a full fusion subcategory of a group-theoretical category is group-theoretical. With sources from finite groups, PR60 therefore adds no category outside that class. This extends S4 of the [descent cross-check](descent-cross-check.md) to PR60. Fibonacci, half-$E_8$ and Haagerup need a different source.
2. **R2. Carry the conditions of the source.** If the source is PR52, the conclusion inherits the external crossing input recorded as F1 in that cross-check.
3. **R3. Narrow the register dependencies.** They are A1, L3, PR1, PR2 (V2, V5), PR3 (M2) and PR44 §2. PR60 does not use the Morita context or the crossings of PR44 §1. From PR54 it takes a method, and the estimate is proved in full in §4 ⟨1⟩2. PR54 need not be accepted first.
4. **R4. Add "for all large $n$" to (7).** It is used there twice, for $\widetilde D_{p,n'}\ge0$ and for the open word of length $n-s_0\ge k$. Both hold uniformly in the number of failed joins because $n'\ge n$.
5. **R5. Say that a multiplicity-free site is not preserved.** In the example below with $V=b=1\oplus3$ one gets $Y=5\cdot1\oplus\varepsilon\oplus5\cdot2$.

## PR60.1

- **⟨1⟩1. Correct.** For $i\notin\mathcal C$ no simple of $\mathcal C$ occurs in $ic$, so $[tc]=[t]c$. Both module paths for $\epsilon_A$ at $tc$ reduce to $1\otimes(e_c^p)^*$.
- **⟨1⟩2. Correct. The weights are the crux.** With $R_A$ weighted by $\sqrt{d_i/d_j}$ and $\bar R_A$ by $\sqrt{d_j/d_i}$:
  - the zigzags have coefficient one;
  - the left closure of $AB$ over $A$ turns the weight $d_jd_k$ into $d_id_k$, and the right closure over $B$ turns $d_id_j$ into $d_id_k$.

  This uses blocks $(i,j)$ and no simplicity of the identity functor. It is therefore valid although $\operatorname{End}(1_{\mathcal D})$ has one dimension per component.
- **⟨1⟩3. Correct.** From $g_f=\sqrt{d_j/d_i}\,(1\otimes f^*)(R_b\otimes1_j)$ I get $\operatorname{Tr}_j(g_f^*g_{f'})=(d_j/d_i)\operatorname{Tr}_{bj}(ff'^*)=d_j\langle f',f\rangle$. The contractions give $\sqrt{d_i/d_j}\,g$ and $\sqrt{d_j/d_i}\,f$, as in ⟨1⟩2. The first cup lands in $[\bar bbj]$ because $j\in\mathcal C$. The second is cut down by the projection, which is a module map.
- **⟨1⟩4. Correct.** The sources and targets match for $A:\mathcal N\to\mathcal M$, $B:\mathcal M\to\mathcal N$. Transposition (T) holds for arbitrary module maps, since the coefficient depends only on the pair of labels. The isometry $i$ of §3 can therefore be moved, including its scalar on each component.
- **⟨1⟩QED. Correct.** The identifications $e_t^p:a_pt\to ta_p$ turn $(1\otimes e_c^{p*})$ into the trivial module structure and the identity crossing into $e_X^p\otimes1_t$. The trace factor is $\dim\mathcal C$.

## PR60.2

- **⟨1⟩1. Correct, and the reversal goes the right way.** In the reversed category a half-braiding is a family $BF\to FB$ multiplicative as $(e_{B'}\otimes1)(1\otimes e_B)$ on $B'B$. Inverse half-braidings of $\mathcal D$ satisfy exactly this. L3 then gives (4), with $\sqrt{d_i}$ absorbed by (1).
- **⟨1⟩2. Correct.** The difference of the two module paths is (4) for the seam $ca_p\bar c$ with coefficients $(e_c^r)^*(1\otimes s)-(s\otimes1)(e_c^p)^*$, bent. L3 is injective at any seam. The crossing of $a_r$ with $c\in\mathcal C$ preserves the maximal $\mathcal C$ summand, so $B_r$ is an object of $Z(\mathcal C)$.
- **⟨1⟩3. Correct.** Evaluation at $i$ gives $\operatorname{ptr}^L_V((k\otimes1_V)(e^r_V)^*)$, the left bend of L3 item 3. The external label $i$ stays to the right.
- **⟨1⟩QED. Correct.** The witness $(e^p_i)^*$ on $\mathcal C$ and zero elsewhere is a module map. S1 gives a second proof that no column is empty, with an exact weight.

## PR60.3

- **⟨1⟩1. Correct.** At $t$ in the component of $b_\alpha$ the squared cup is $d([\bar b_\alpha t])/d_t=d_{b_\alpha}\dim\mathcal C/\dim\mathcal M_\alpha$. It does depend on the component. For $b=1\oplus(1\boxtimes\tau)$ in $\mathrm{Fib}\boxtimes\mathrm{Fib}\supset\mathrm{Fib}\boxtimes1$ the values are $1$ and $1/\varphi$. The normalisation by $(\bar R_U^*\bar R_U)^{-1/2}$ is needed.
- **⟨1⟩2. Correct.** $V^l$ eventually contains every simple of $\mathcal D$, hence every simple of $\mathcal C$.
- **⟨1⟩3. Correct.** Moving the first $\bar U$ to the end leaves each density on its own $L_V$ factors. Each of the $n$ joins is penalised exactly once.
- **⟨1⟩4. Correct.** I recomputed the surplus for $r_0\ge1$ failed joins. After the two losses $(a+k-1)r_0\|h\|$ and $(ar_0+2s_0+2k-2)\|h\|$ the penalty leaves
$$r_0+\big[(2s_0+2k+1)r_0-(2s_0+2k-2)\big]\|h\|\ \ge\ r_0+3\|h\| .$$
- **PR44 §2 ⟨1⟩3 ⟨2⟩2. Correct in $\mathcal D$.** The open word omits $s_0+k-1$ starts on the short ring and $ar_0+s_0+k-1$ on the long one. It needs only that $V^{s_0}$ contains every simple.
- **⟨1⟩QED and the common subtraction. Correct.** The target unit may contain further source sectors $r\ne1$. They lie above the joint gap, so $e_n$ is the new unit ground energy. Min–max is used in the right direction. The time $tn/n'$ is at least $t/(1+a)$, and $n'$ stays on the schedule because $q$ divides $a$.

## PR60.4

- **⟨1⟩1. Correct.** With the segment at cells two to $s+1$ the $s+1\le n$ joins around it are all present, also at $s=n-1$. The compression never sees the puncture.
- **⟨1⟩2. Correct.** $\sum_{i,t}d_id_tN_{ji}^t=D_0^2d_j$. Both factors of $C_0$ range over finite label sets and ignore the sizes of the $H_j$.
- **⟨1⟩3. Correct.** Closing the complement of $L_{gf^*}$ uses the left multiplication cups of $L_Z$, so the result is again a left multiplication. Only then may $B$ be replaced by $E_X(B)$. This is where the extra matrices could have spoiled the comparison of vacuum states.
- **⟨1⟩4. Correct.** The order is right: source tests, then V5 for every $r$, then nonempty columns. The modes use the same lattice index, so there is no phase or change of speed.
- **⟨1⟩5. Correct.** The chain is: new effect, compression $B$, old effect $E(B)$ with the same vacuum probability, source band test on all $r$, transport by (3), then $B\le C_0L_{E(B)}$. V2 and M2 are used in both directions with a heat bound at half the time.
- **⟨1⟩QED. Correct.** PR1 is applied afresh. Compressions are never multiplied.

**Circularity.** V5, V2 and M2 are applied to the source, whose four tests are assumed. PR1 enters only at the end, for the target. None of the files cited by PR60 cites PR60.

## An adverse example: $\operatorname{Rep}S_4\supset\operatorname{Rep}S_3$

Here $\mathcal C=\{1,\varepsilon,2\}$ is not pointed and $\mathcal D$ is not a graded extension of it. Indeed $3\otimes3=1+2+3+3'$ meets both components $\{1,\varepsilon,2\}$ and $\{3,3'\}$. Take $b=1\oplus3$. S2 proves (3), its metric and its word action for every $\operatorname{Rep}G\supset\operatorname{Rep}(G/N)$, from equivariant matrices and without L3.

Write a source label as (class, character of the centraliser) and $V_4$ for the normal Klein group.

| source labels $r$ | $d_r$ | $B_r$ in $Z(\operatorname{Rep}S_3)$ |
|---|---|---|
| $(e,1),\ (e,\varepsilon),\ (e,2)$ | $1,1,2$ | $(e,1),\ (e,\varepsilon),\ (e,2)$ |
| $(e,3),\ (e,3')$ | $3,3$ | $0$ |
| $((12)(34),\pm)$, trivial on $V_4$ | $3,3$ | $(e,1)+(e,2)$ and $(e,\varepsilon)+(e,2)$ |
| $((12)(34),\cdot)$, the other three | $3,3,6$ | $0$ |
| $((12),\chi)$ with $\chi((12)(34))=1$, $\chi((12))=\pm1$ | $6,6$ | $(\text{reflection},\pm)$ |
| $((12),\chi)$, the other two | $6,6$ | $0$ |
| $((123),\omega^k)$ | $8,8,8$ | $(\text{rotation},\omega^k)$ |
| $((1234),\pm1)$ | $6,6$ | $(\text{reflection},\pm)$ |
| $((1234),\pm i)$ | $6,6$ | $0$ |

- **Weights.** The source weights $\sum_rd_r\dim\operatorname{Hom}(p,B_r)$ are $4,4,8,12,12,8,8,8$ on the eight targets. This is $d_p\cdot24/6$, as S1 requires.
- **Twists.** Every nonzero entry joins equal twists, as the full turn requires. The twists $\pm i$ do not occur in $Z(\operatorname{Rep}S_3)$, and those rows vanish.
- **Vacuum.** The target unit contains $(e,1)$ and $((12)(34),+)$. The second is a charged source sector and lies above the gap.
- **Local matrices.** A module endomorphism of $L_X$ is $B_t=\sum_{n\in N}B^n\otimes n$. The terms with $n\ne e$ are not source words. The expectation is $E_X(B)=B^e$, and $B\le|N|\,L_{B^e}$ by S2. The constant is $4$ at every length.
- **The channel at a join.** On $\{3,3'\}$ one has $U_3\bar U_3=1\oplus W_1$ with $W_1$ simple and twice the dimension of the identity, because $\operatorname{End}([3\otimes3])=\operatorname{End}(1\oplus2)=\mathbb C^2$. At $t=3$ the range of $P$ is a superposition of the paths through $1$ and $2$ with amplitudes $\sqrt{1/3}$ and $\sqrt{2/3}$.

A second route confirms the existence conclusion here. $\mathrm{Vec}_{S_4}\to\mathrm{Vec}_{S_3}$ is dominant. Given the two group Morita contexts, PR44, PR54 and PR44 again carry a passing chain from $\operatorname{Rep}S_4$ to $\operatorname{Rep}S_3$. For the order of tensor factors I used $\mathrm{Fib}\boxtimes\mathrm{Vec}_{S_3}\supset\mathrm{Fib}\boxtimes\mathrm{Vec}_{\langle s\rangle}$. There $K_p$ is induced over the cosets $gH$, as (3) predicts.

## Which changes to the construction break it

These show that the hypotheses do work. None is a counterexample to PR60.

1. **A weaker penalty.** In the example penalise only a mismatch of components and leave $W_1$ free. Replace $h$ by $h+\kappa1$, which changes none of the source tests. For $k\ge2$ one join in $W_1$ drops $k-1$ terms, so its sector lies below the good sector by at least $(k-1)\kappa-O(\|h\|)$. For large $\kappa$ the vacuum leaves the good sector. The penalty must cover all of $1-P$ and scale with $\|h\|$, as (5) does.
2. **One scalar for all cups.** With unequal squared cup norms $ii^*$ is not a projection, and the couplings would depend on the component.
3. **The wrong cosets.** In $\mathrm{Vec}_{S_3}\supset\mathrm{Vec}_{\langle s\rangle}$ with $c$ of order three, the list $\{1,c,cs\}$ represents the cosets $Hg$ but misses $c^2H$. Then $\bar R_U$ vanishes there. The definition through $j\subset ic$ is the right one.
4. **Dropping the component of a charge.** With $b=1$ the site is $[V]$, and the source dynamics is lost as the study says.

## Supplementary proofs (proposed and unreviewed, not part of the verdict)

### S1. The weight of each column of (3)

**Inputs.** PR60.1–PR60.2. $\mathcal M_\alpha$ are the components of $\mathcal D$ with simple representatives $b_\alpha$ and $\dim\mathcal M_\alpha=\sum_{t\in\mathcal M_\alpha}d_t^2$. $U_\alpha c=b_\alpha c$ and $\bar U_\alpha t=[\bar b_\alpha t]$ on $\mathcal M_\alpha$. $R=\sum_xd_xx$ over the simples of $\mathcal D$. Extend $\dim\operatorname{Nat}_{\mathcal C}$ linearly to such sums. Functors $\mathcal M_\alpha\to\mathcal D$ are module functors, with $\bar U_\alpha$ followed by the inclusion of $\mathcal C$.

**Output.** $\sum_rd_r\dim\operatorname{Hom}_{Z(\mathcal C)}(p,B_r)=d_p\dim\mathcal D/\dim\mathcal C$ for every simple $p$ of $Z(\mathcal C)$.

**⟨1⟩1.** The left side is $\sum_\alpha\nu_\alpha(Q_p)$ with $\nu_\alpha(T)=\dim\operatorname{Nat}_{\mathcal C}(T,L_R|_{\mathcal M_\alpha})$.

**Proof.** Sum the dimensions in (3) over simple $X$ with weight $d_X$, and use $\sum_Xd_X\dim\operatorname{Hom}(a_r,X)=d_r$. A module map on $\mathcal D$ is a list of module maps on the components.

**⟨1⟩2.** For $T\ne0$ there is $\delta_T>0$ with $d_{T(t)}=\delta_Td_t$. Moreover $\delta_{Q_p}=d_p$ and $\delta_{\bar U_\alpha}=d_{b_\alpha}\dim\mathcal C/\dim\mathcal M_\alpha$.

**Proof.** Right multiplication by the sum of all simples of $\mathcal C$ is a strictly positive matrix on the simples of $\mathcal M_\alpha$, by connectedness. Both $d_t$ and $d_{T(t)}$ are nonnegative nonzero eigenvectors for the same eigenvalue, since $T(tc)\simeq T(t)c$. Perron uniqueness gives $\delta_T$. For $\bar U_\alpha$ multiply by $d_t$ and sum. By reciprocity $\sum_td_t\,d([\bar b_\alpha t])=\sum_{c\in\operatorname{Irr}\mathcal C}d_c\sum_td_t[b_\alpha c:t]=d_{b_\alpha}\dim\mathcal C$.

**⟨1⟩3.** $\nu_\alpha(T)=\kappa_\alpha\delta_T$ with $\kappa_\alpha$ independent of $T$.

> **⟨2⟩1.** $\bar U_\alpha$ is simple, and every simple $T$ is contained in $L_y\bar U_\alpha$ with $y=T(b_\alpha)$.
>
> **Proof.** $\operatorname{End}(\bar U_\alpha)\simeq\operatorname{End}(U_\alpha)=\operatorname{End}(b_\alpha)=\mathbb C$ by duality. The normalised cup embeds $1$ in $U_\alpha\bar U_\alpha$ on $\mathcal M_\alpha$, so $T\subset TU_\alpha\bar U_\alpha$. Finally $TU_\alpha$ is a module functor on $\mathcal C$, hence left multiplication by $T(b_\alpha)$.
>
> **⟨2⟩2.** Left multiplication by the sum of all simples of $\mathcal D$ is strictly positive on the simple functors $\mathcal M_\alpha\to\mathcal D$.
>
> **Proof.** Given simple $T,T'$, ⟨2⟩1 and reciprocity give $\bar U_\alpha\subset L_{\bar y}T$ and $T'\subset L_{y'}\bar U_\alpha$. So $T'\subset L_{y'\bar y}T$, and a simple summand of $y'\bar y$ suffices.
>
> **⟨2⟩QED.** For simple $y$, $\delta_{L_yT}=d_y\delta_T$. Also $\nu_\alpha(L_yT)=\dim\operatorname{Nat}(T,L_{\bar yR})=d_y\nu_\alpha(T)$. Both are nonnegative nonzero eigenvectors of the same strictly positive matrix. For $\nu_\alpha$ nonvanishing is ⟨1⟩4. Apply Perron uniqueness and additivity.

**⟨1⟩4.** $\nu_\alpha(\bar U_\alpha)=d_{b_\alpha}$.

**Proof.** Bending $\bar U_\alpha$ on the right gives $\operatorname{Nat}_{\mathcal C}(\mathcal C\hookrightarrow\mathcal D,\,L_RU_\alpha)=\operatorname{Hom}(1,Rb_\alpha)$. Its dimension is the coefficient $d_{\bar b_\alpha}$.

**⟨1⟩QED.** By ⟨1⟩2–4, $\kappa_\alpha=\dim\mathcal M_\alpha/\dim\mathcal C$ and $\nu_\alpha(Q_p)=d_p\dim\mathcal M_\alpha/\dim\mathcal C$. Sum over $\alpha$ and use ⟨1⟩1.

At $p=1$ the weight is $\dim\mathcal D/\dim\mathcal C$. This is the index one expects for the new word net over the old one, and it agrees with the two-interval indices $(\dim\mathcal D)^2$ and $(\dim\mathcal C)^2$ of PR1. I use this only as a consistency check.

### S2. Equations (3)–(4) and the order bound for a quotient group

**Inputs.** A finite group $G$, a normal subgroup $N$, $Q=G/N$ with $g\mapsto\bar g$, $\mathcal D=\operatorname{Rep}G$ and $\mathcal C=\operatorname{Rep}Q$. Unitary representations with their ordinary traces. A central object is a representation $a=\bigoplus_ga_g$ with $x\,a_g=a_{xgx^{-1}}$ and $e_c(w\otimes u)=gu\otimes w$ for $w\in a_g$. $X\in\mathcal D$. Let $\pi^*p=\bigoplus_{g\in G}(a_p)_{\bar g}$, graded by $g$, with $x(g,w)=(xgx^{-1},xw)$.

**Output.** $\operatorname{Nat}_{\mathcal C}(Q_p,L_X)\simeq\operatorname{Hom}_G(\pi^*p,X)$, and (3)–(4) hold with the stated metric. Every module endomorphism of $L_X$ is $B_t=\sum_{n\in N}B^n\otimes n$ with $B^n\in\operatorname{End}(X)$, $E_X(B)=B^e$, and $B\ge0$ implies $B\le|N|\,L_{B^e}$.

**⟨1⟩1.** Ordinary natural maps $Q_p\to L_X$ are $\eta_t(v\otimes w)=\sum_{g\in G}\varphi_g(w)\otimes gv$ with $\varphi_{xgx^{-1}}(xw)=x\varphi_g(w)$.

**Proof.** Linear maps natural in $t\in\operatorname{Rep}G$ are $\operatorname{Hom}(a_p,X)\otimes\mathbb C[G]$, since the natural endomorphisms of the forgetful functor are $\mathbb C[G]$. Compare coefficients of $G$-equivariance.

**⟨1⟩2.** $\eta$ is a module map exactly when $\varphi_g$ vanishes on $(a_p)_q$ unless $\bar g=q^{-1}$. Then $\Phi(g,w)=\varphi_{g^{-1}}(w)$ is an arbitrary element of $\operatorname{Hom}_G(\pi^*p,X)$.

**Proof.** For $u\in c\in\operatorname{Rep}Q$ and $w\in(a_p)_q$ the module condition reads $\sum_g\varphi_g(w)\otimes gv\otimes\bar gu=\sum_g\varphi_g(w)\otimes gv\otimes q^{-1}u$. Take $t$ and $c$ regular and compare coefficients. The equivariance is that of ⟨1⟩1.

**⟨1⟩3.** $s=\sum_gs_g\mapsto S(g,w)=s_g(w)$ identifies $\operatorname{Hom}_{Z(\mathcal C)}(p,B_r)$ with $\operatorname{Hom}_{Z(\mathcal D)}(\pi^*p,r)$, and $\operatorname{Tr}(S^*S')=\operatorname{Tr}(s^*s')$.

**Proof.** $[a_r]=a_r^N$, graded by $\bar g$. Since $N$ acts trivially on $a_p$, invariance of $s(w)$ under $N$ is $ns_g(w)=s_{ngn^{-1}}(w)$, which is equivariance of $S$ under $N$. Equivariance under the remaining elements is the same on both sides. The trace on $\pi^*p$ sums over all lifts $g$ of each degree.

**⟨1⟩4.** (4) gives $\Phi=D_0^{-1}kS$, and (3) is unitary in the stated metric. Word operations act on $k$.

**Proof.** The first assertion is substitution, since $(e_t^r)^*(v\otimes w')=w'\otimes g^{-1}v$ for $w'\in(a_r)_g$. Decomposing $\pi^*p$ in $Z(\mathcal D)$ shows that (3) is onto. For the metric, $\sum_id_i\chi_i(g)=|G|\delta_{g,e}$ turns (1) into $|G|\operatorname{Tr}(\Phi^*\Phi')=\operatorname{Tr}(k^*k'S'S^*)$. Here $S'S^*$ is a central map between simples, so it is zero or the scalar $\operatorname{Tr}(S^*S')/d_r$. Postcomposition acts on $k$.

**⟨1⟩5.** The statements on $B$ hold.

**Proof.** The computation of ⟨1⟩1–2 with $p=1$ and output $X\otimes t$ gives the form of $B_t$. The identity $\sum_id_i\chi_i(n)=|G|\delta_{n,e}$ gives $E_X(B)=B^e$. On the regular representation of $N$, $B$ is a positive matrix with $|N|$ diagonal blocks, all equal to $B^e$. By Cauchy–Schwarz a positive matrix is at most $|N|$ times its block diagonal. Every $t$ restricted to $N$ lies in a multiple of the regular representation.

**⟨1⟩QED.** Combine ⟨1⟩2–5.

## Diagnostic

A small test, not evidence for the analytic tests. The target ring was built only from $\operatorname{Rep}Q$ data, with the density (5) at $k=2$, $\|h\|=1$, penalty $60$ and a generic complex Hermitian $h$. The source ring was built only from $\operatorname{Rep}G$ data.

| input | cells | squared cup norms | states without failed joins, per flux | largest discrepancy |
|---|---|---|---|---|
| $\operatorname{Rep}S_4\supset\operatorname{Rep}S_3$ | 2 and 3 | $1$, $1$ | 16 and 64 | $4\cdot10^{-12}$ |
| $\operatorname{Rep}(S_3\times S_3)\supset\operatorname{Rep}S_3$ | 2 | $1$, $1$, $1/2$ | 90 | $2\cdot10^{-12}$ |

- For every flux class I compared the low spectrum and the joint traces of heat, all shift powers and the centraliser action, against S2. All other states start above $58$.
- A random one-cell effect has the same vacuum probability as its expectation $E_X(B)$, to ten digits. The bound $B\le|N|L_{E(B)}$ held.
- Two negative controls on the second input failed as they should. Reversing the source shift gave a discrepancy of $0.75$ at the reflection flux and about $130$ at the rotation flux. Reversing the target group action gave about $130$ at the rotation flux. The test therefore detects orientation errors.

The script was a throwaway and is not in the repository. I did not run the repository test suite.

## Not checked

- The internal proofs of PR1, V4, V5 and M1–M2, and the reviews behind them. They are used as stated.
- PR44 §§1 and 3, and PR54 outside §2 ⟨1⟩3. PR60 does not need them. The second route for $\operatorname{Rep}S_3$ does.
- The four analytic tests of any source, including PR52. No source beyond those on record is supplied.
- S1 and S2 need review by a different model before use. The verdict does not depend on them.

**Safe statement.** *If an interaction on an ambient unitary fusion category passes the four PR1 tests, then every nontrivial full fusion subcategory has an explicit fixed finite-range interaction that passes them on the same sizes, with the same subtraction, speed and heat times. The ambient passing chain is a hypothesis.*
