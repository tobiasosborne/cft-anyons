# Independent cross-check of the PR61 interaction as a candidate for PR0

*19 December 2026. Signed by the independent **Claude Opus 5.5** cross-checker (`claude-opus-5-5`). The author of the three studies is GPT-6.3 Astra.*

| Reviewed | SHA-256 |
|---|---|
| [PR61](../../reconstruction/interaction-seed.md) §§1–5 | `0e95b62bd0404865bc8e930ac8f71f0f8e61c5530894692fe3b3558620de974e` |
| [PR62](../../reconstruction/seed-estimates.md) §§1–5 | `184a66e9d4a25eebfc19176a7def539344738f13c9b4d21a640d674a4d14cd7b` |
| [PR67.4](../../reconstruction/thermal-preparation.md#4-a-bit-shared-in-the-vacuum) only | `7df2887962cce3c77d0b5c2ff59d9fc96ea5b202d08c173b670d3be931ada9a7` |

I started at repository revision `1f56f0f`, and the branch moved to `079269a` during the review. The three hashes did not change, so no revision had to be pinned. I used PR1 at `bc563a85…`, PR10 at `9da4ce95…`, PR5 at `d828aa08…` and PR51 at `b86e2e83…`. I had seen Sol's report on PR61 before finishing. Sol's report on PR62 arrived after I had redone its steps.

## Verdict

1. **The numbered outputs pass.** PR61.1–5, PR62.1–5 and PR67.4 hold in their stated scopes. I found no gap in a numbered step.
2. **The candidate fails as a universal choice.** Theorem X below gives explicit inputs on which the rule of PR61 §5 leaves only equivalent choices, and the resulting interaction cannot have a uniform simple unit gap. Input 1 of [PR1 §2](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input) then fails. Theorem X is **proposed**. It needs a referee other than Opus.
3. **The smallest input points the same way.** For $\mathrm{Vec}_{\mathbb Z_2}$ exact diagonalisation up to 16 strands shows the same failure. This is a diagnostic, not a proof.
4. **PR0 itself is untouched.** Other interactions, or other choices of $V$, may pass on these inputs.

The failure is a repeated bit in the **unit** vacuum. The first-harmonic test of PR62 does not look for it. By PR62.2, $s_1\to0$ forces a repeated bit, but a repeated bit does not force $s_1\to0$.

## Required changes

- **R1.** Do not record PR61 as a live universal candidate for PR0. Record the finite estimates as reviewed, and the selection rule of §5 as refuted subject to review of Theorem X.
- **R2.** The last paragraph of PR61 names a vanishing first-harmonic variance or charged order as the first disproof to seek. Add the neutral bit $\tau$ of Lemma X0. PR62 should say that $s_1\ge s_*$ is necessary for the unit gap and is no evidence for it.

No numbered statement in the three files has to change.

## Lemma X0. Without $J_1$ the unit ground is always degenerate

**Inputs.** Any $\mathcal C$, $V$ and even $N$ allowed in PR61 §1, with $M=2N$. Put $\tau_i=2q_i(P_0-P_1)_i$ on strand $i$, where $P_b$ projects onto $V_b\oplus\bar V_b$. Let $L^{(0)}=\sum_i(J_0-q\otimes q)_{i,i+1}$.

**Output.** Every $\tau_i$ commutes with $L^{(0)}$. The top of $L^{(0)}$ on the unit puncture has multiplicity at least two.

**⟨1⟩1.** $J_0$ commutes with each $\tau_i$ and vanishes where $\tau_i=\tau_{i+1}$.

**Proof.** By PR61.2 step 3, $J_0$ takes a pair of one type with opposite orientations to the other type with the orientations exchanged. Both factors of $\tau$ change sign on each strand. Equal types with opposite orientations have $\tau_i=-\tau_{i+1}$.

**⟨1⟩2.** A unit top vector can be chosen with definite $\tau$-string, and that string is not constant.

**Proof.** The $\tau_i$ commute with each other and with $L^{(0)}$. On a constant string step 1 leaves only $-q\otimes q$, so $L^{(0)}\le M/4$. The dimer vector of PR61.2 step 2 has mean $5M/8$.

**⟨1⟩QED.** The one-strand shift $U$ commutes with $L^{(0)}$ and shifts the string. If the string is not shift invariant, $U$ gives an orthogonal top vector. A shift-invariant string is constant, which step 2 excludes.

So uniqueness of the vacuum rests entirely on $J_1/(4\|J_1\|)$, whose norm is $1/4$ for every input. PR61 and PR62 do not mention this.

**Overlap.** The concurrent draft [PR76.4 step 3](../../reconstruction/interaction-rigidity.md#4-both-exchanges-remain-active), at `2be529db…`, finds the same conserved sign for the Haagerup labels. I read it only after proving X0 and have not refereed it. Its positive density of the sign-changing exchange does not exclude a repeated bit. The bit of Theorem X is an arc majority, so it needs no conserved sign. Its new trial $a=b=1$ strengthens that exchange and is outside Theorem X.

## Theorem X. Inputs on which the rule fails

**Inputs.** Let $G$ be the nonabelian group of order 21. Let $\mathcal T_n$ be a Tambara–Yamagami category for $\mathbb Z_n$, with simples $a\in\mathbb Z_n$ and $m$, where $m^2=\bigoplus_a a$ and $d_m=\sqrt n$. Put $\mathcal C_n=\mathcal T_n\boxtimes\mathrm{Vec}_G$. Take the interaction (1) of PR61 with $V$ chosen by §5: multiplicity-free, the stated disjointness, generation by $u^2$, and least $d_V$.

**Output.** There is $n_0$ such that for $n\ge n_0$ and every such $V$, no sequence of even $N\to\infty$ has a simple unit ground with a uniform gap in $D_N$. Hence PR1 input 1 fails on every schedule of even sizes.

**Notation.** $M=2N$, $D=\sqrt n$, $d=1+D$, $n_i=(-1)^i\tau_i$ for $0\le i<M$. Link $i$ joins strands $i,i+1$. It is a **wall** if $n_i\ne n_{i+1}$. All strand indices are modulo $M$.

**⟨1⟩1.** Up to exchanging the two types, $V_0=(a,g_0)$ and $V_1=(m,g_1)$, where $g_0,g_1$ generate $G$. The object $V^2$ is multiplicity-free, so $D_1=1_{V^2}$ for every choice of the $t_c$. Such $V$ exist.

> **⟨2⟩1.** The least dimension is $1+D$ and is attained only by this form.
>
> **Proof.** Generation needs a simple $(m,g)$, and there are two nonzero types. The projection of $u^2$ to $\mathrm{Vec}_G$ must generate, so $g_0,g_1$ generate $G$. They do not commute. Conversely take such a pair. Then $u^2$ contains every $(a',1)$ from $V_1\bar V_1$ and elements of degrees $g_0^2,g_1^2$. These generate $G$ because its order is odd. With the mixed terms all simples occur.
>
> **⟨2⟩2.** The preferences in §5 exclude none of these.
>
> **Proof.** $V$ and $\bar V$ are disjoint since $g_0,g_1$ have odd order greater than one. The $m$-parts of $V\bar V$ have degrees $(g_0g_1^{-1})^{\pm1}$ and those of $\bar VV$ have degrees $(g_0^{-1}g_1)^{\pm1}$. Equality would give $g_0^2=g_1^2$ or a commuting pair. Squaring is injective in odd order, so both are excluded.
>
> **⟨2⟩QED.** The terms of $V^2$ are $(2a,g_0^2)$, $(m,g_0g_1)$, $(m,g_1g_0)$ and $(a',g_1^2)$ for all $a'$. They are distinct since $g_0g_1\ne g_1g_0$ and $g_0^2\ne g_1^2$. Each $t_c$ is then unique up to a phase, which cancels in $t_ct_c^*$.

**⟨1⟩2.** Write $T=J'+F-q\otimes q$, with $J'$ the part changing the type and $F$ the part preserving it. With $R_{b\bar b}$ and $R_{\bar bb}$ the cups of $V_b\bar V_b$ and $\bar V_bV_b$,
$$
 J'=\alpha\sum_{b\ne b'}|R_{b'\bar b'}\rangle\langle R_{\bar bb}|+\text{h.c.},\qquad
 F=\tfrac1{4d}\sum_b|R_{b\bar b}\rangle\langle R_{\bar bb}|+\text{h.c.},\qquad
 \alpha=\tfrac d{2D}+\tfrac1{4d}.
$$
Put $c'=\|J'\|$. Then $c'=\alpha\sqrt D\ge\sqrt D/2$ and $\|F\|\le\frac14$. On a wall only $-q\otimes q$ acts. $J'$ and $q\otimes q$ preserve all $n_i$, and $F_{i,i+1}$ reverses both $n_i$ and $n_{i+1}$.

**Proof.** The inverse turn of $P_b\otimes P_{b'}$ on $V^2$ is $|R_{b'\bar b'}\rangle\langle R_{\bar bb}|$. Use $D_0=\frac d{2D}(P_0\otimes P_1+P_1\otimes P_0)$. By step 1, $J_1$ is the turn of the identity on $V^2$ and its dual, with norm $d$. The cups have squared norms $1$ and $D$. The signs follow as in X0 step 1.

**⟨1⟩3.** Let $L^0=\sum_i(J'-q\otimes q)_{i,i+1}$ with unit top $\Lambda^0$. On the part of the unit puncture with exactly $w$ walls,
$$
 L^0\le\Lambda^0-\kappa w,\qquad \kappa=\frac{\Lambda^0}M-\frac{c'}2-\frac14\ \ge\ \frac{c'}{30}-\frac12 .
$$

> **⟨2⟩1.** Let $\mathcal W$ be a set of links and let $L^{\mathcal W}$ omit $J'$ on $\mathcal W$. Its unit top is at most $\frac1M\sum_i\Lambda_{t_it_{i+1}}$. Here $t_i$ records whether $i\in\mathcal W$, and $\Lambda_{st}$ is the joint top when the types $s,t$ alternate around the ring.
>
> **Proof.** The turns of $J'$ and $-q\otimes q$ are positive, so all column layers of the checkerboard are positive. Split each layer into square roots. The turned unit trace is the trace of $M$ factors $(\text{column }i)^{1/2}(\text{column }i{+}1)^{1/2}$. Apply Hölder with exponent $M$ as in PR61.3 step 3. Undo the turn with the positive weights $d_z/\mathcal D$, take the mesh limit, and let the time tend to infinity.
>
> **⟨2⟩2.** With no omitted links the joint top is $\Lambda^0$. If at least one of $s,t$ is omitted then $\Lambda_{st}\le N(c'+\frac12)$.
>
> **Proof.** The first claim is PR10 T-A for this bond. For the second, at most $N$ links have norm $c'+\frac14$ and the rest have norm at most $\frac14$.
>
> **⟨2⟩3.** $\Lambda^0/M\ge\frac{c'}4\lambda-\frac14$ with $\lambda^2=(5+\sqrt{17})/2$, for $N$ even.
>
> **Proof.** On four strands start from $\bar V_0V_0\bar V_0V_0$. Let $e_\emptyset$ be its unit cup vector. Let $e_{12},e_{23},e_{34},e_{12,34}$ be the unit vectors with $V_1$-pairs in the unit channel at the indicated places. They are orthogonal by type. Since $d_{V_0}=1$, every cup pairing of $\bar V_0V_0\bar V_0V_0$ gives $e_\emptyset$. So $J'$ has entries $c'$ from $e_\emptyset$ to each single pair and from $e_{12},e_{34}$ to $e_{12,34}$. With $(e_{12}+e_{34})/\sqrt2$ this is a path with weights $1,\sqrt2,\sqrt2$ and top $\lambda$. Take the product of the positive top vector over $N/2$ blocks. Mean values of $J'$ between blocks are sums of positive loop values. Each $-q\otimes q$ has mean at least $-\frac14$.
>
> **⟨2⟩QED.** In the sector with wall set $\mathcal W$, step 2 gives $L^0=L^{\mathcal W}$. At least $w$ of the cyclic pairs $(i,i+1)$ contain a wall. Insert ⟨2⟩2 in ⟨2⟩1. Then use ⟨2⟩3 and $\lambda/4-\frac12>\frac1{30}$.

Thus $\kappa\to\infty$ as $n\to\infty$. Assume $\kappa>0$ from now on. Testing the top vector of $L^0$ with definite $n$ gives $\Lambda\ge\Lambda^0$ for the unit top $\Lambda$ of $L=L^0+\sum_iF_{i,i+1}$.

**⟨1⟩4.** Assume the unit top of $L$ is simple, with vector $\Omega$. The time histories of $(n_i)$ in the ground state form a probability measure $P$. At one time its law is that of $\Omega$.

> **⟨2⟩1.** $\psi=(R/\sqrt{2d})^{\otimes N}$ has nonzero overlap with $\Omega$.
>
> **Proof.** Insert at one time on the pairs $2j,2j+1$ either the identity or $RR^*$. Their turns are $RR^*\le2d\,1$ and $1$. All turned layers are positive, and $\operatorname{Tr}A^N\le\operatorname{Tr}B^N$ for $0\le A\le B$. Sum over turned punctures with the weights $d_w/\mathcal D$ of A60.1. This gives $\operatorname{Tr}_{K_1}e^{tL}\le(2d)^{2N}\langle\psi,e^{tL}\psi\rangle$. Let $t\to\infty$.
>
> **⟨2⟩2.** The amplitude between copies of $\psi$ of any history of the $n_i$ is nonnegative.
>
> **Proof.** $L+M/4$ is a nonnegative combination of cups with caps and of projections on orientations and types. Each product closes on a sphere to a product of values $d_b$, or to zero if the labels disagree.
>
> **⟨2⟩QED.** Normalise, and send the times of the two copies of $\psi$ to $\pm\infty$ at fixed size.

**⟨1⟩5.** Fix $t_0=\kappa^{-1/2}$ and cut time into slabs of length $t_0$. Call the block (link $i$, slab $s$) **good** if $n_i$ and $n_{i+1}$ are equal and constant on the closed slab. Otherwise it is **bad**. For large $\kappa$ there is $\varepsilon(\kappa)\to0$, independent of $N$, such that every finite set $\mathcal B$ of blocks satisfies $P(\text{all of }\mathcal B\text{ bad})\le\varepsilon^{|\mathcal B|}$.

> **⟨2⟩1.** Suppose $\mathcal B$ uses only even links, with slab set $a_j$ at link $2j$. Then $P(\mathcal B\text{ bad})\le\prod_jQ(a_j)^{1/N}$, where $Q(a)$ is the probability that **all** even links are bad in the slabs $a$.
>
> **Proof.** In the turned reading, the history of one strand is a label on the turned word. The value $n$ is one fixed function of that label, with a sign alternating along the word. It is the same function on both sides of every column, because $n_i=(-1)^i\tau_i$ and dualising reverses $\tau$. The bad event multiplies the entries of the even column by a symmetric function with values $0,1$. The column stays self-adjoint. Put it between square roots of the positive odd layers and apply Hölder with even exponent $N$. The inserted $RR^*$ at the two boundary times turns to the identity. Divide by the normalisation and take the limits of step 4.
>
> **⟨2⟩2.** Let $X$ be the slab operator with all even links bad. Then $\|X\|\le e^{t_0\Lambda^0}\big(\rho e^{t_0/(2\rho^2)}\big)^N$ for every $\rho\in[e^{-\kappa t_0},1)$.
>
> **Proof.** Expand in $F$. An event of $F$ changes $n$ on two strands, so it touches at most two even links. With $k$ events, at least $N-2k$ even links are untouched. Such a link has constant $n$ and is bad, so it is a wall for the whole slab. By steps 2–3 a given sequence of events contributes norm at most $4^{-k}e^{t_0\Lambda^0}e^{-\kappa t_0(N-2k)_+}$. Here $e^{-\kappa t_0(N-2k)_+}\le\rho^{N-2k}$ in all cases. The events have total volume $(Mt_0)^k/k!$. Sum over $k$.
>
> **⟨2⟩QED.** Take $\rho=\kappa^{-1/8}$ and $\delta=\rho e^{t_0/(2\rho^2)}=\kappa^{-1/8}e^{\kappa^{-1/4}/2}\to0$. Since $\Lambda\ge\Lambda^0$, the remaining slabs cancel the normalisation and $Q(a)\le\delta^{N|a|}$. Odd links are the same with the two layers exchanged. A mixed set contains at least $|\mathcal B|/2$ blocks of one parity. Put $\varepsilon=\sqrt\delta$.

**⟨1⟩6.** Let $I$ be an arc of $\lfloor M/8\rfloor$ strands and $I'$ its half-turn. Let $A,A'$ be the word projections onto $\sum_{i\in I}n_i>0$ and $\sum_{i\in I'}n_i>0$. For $\varepsilon$ below an absolute constant, $\omega(A(1-A'))+\omega(A'(1-A))\to0$ as $N\to\infty$.

> **⟨2⟩1.** Good blocks that share a side have the same sign.
>
> **Proof.** Adjacent links share a strand, and adjacent slabs share their common time.
>
> **⟨2⟩2.** With probability tending to one, every cluster of bad blocks connected through sides or corners that meets the slabs $|s|\le M$ has fewer than $\sqrt M$ blocks.
>
> **Proof.** There are at most $(8e)^k$ connected sets of $k$ blocks containing a given block. Use step 5 with $k=\lceil\sqrt M\rceil$ and $O(M^2)$ starting blocks.
>
> **⟨2⟩3.** On that event all blocks of slab $0$ that are neither in nor enclosed by a bad cluster lie in one side-connected good set, so they have one common sign.
>
> **Proof.** Follow slab $0$ between two such blocks. Replace each passage through a filled cluster by a path in its outer corner-boundary. That boundary is side-connected for a connected cluster contained in a disk. Its blocks are good, since a bad one would belong to the cluster. The detours stay in $|s|\le M$.
>
> **⟨2⟩4.** With probability tending to one, at most a quarter of the blocks of slab $0$ over $I$ are in or enclosed by bad clusters. The same holds for $I'$.
>
> **Proof.** A cluster of $k$ blocks contains or encloses at most $k$ blocks of slab $0$. Let $X$ be the sum of the sizes of the relevant clusters. Expanding $e^X$ over families of distinct clusters and using step 5 on their union gives $\mathbb E\,e^X1\le\exp(\sum_\gamma(e\varepsilon)^{|\gamma|})$ on the event of ⟨2⟩2. A cluster that contains or encloses a block meets its vertical line within distance $k$. So the sum is at most $|I|\sum_k(2k+1)(8e^2\varepsilon)^k\le|I|/8$ for small $\varepsilon$. Apply Markov's inequality to $e^X$ at $|I|/4$.
>
> **⟨2⟩QED.** Both sums then have the common sign of ⟨2⟩3, and absolute value at least $|I|/3$ for large $M$.

**⟨1⟩7.** $\omega(A)\to\frac12$.

**Proof.** $\Omega$ is a shift eigenvector since the top is simple, and $Un_iU^*=-n_{i+1}$, also at the wrap because $M$ is even. So $\sum_In_i$ and $-\sum_{I+1}n_i$ have the same law. The sums over $I$ and $I+1$ differ by at most two, and by step 6 their absolute values are at least $|I|/3$ with probability tending to one.

**⟨1⟩QED.** Take $n$ so large that steps 5–6 apply. Suppose some sequence of even $N$ has a simple unit ground and a uniform gap $g>0$. The arcs $I,I'$ have a fixed positive separation, and $A,A'$ are effects in their word algebras. By steps 6–7 their covariance and both variances tend to $\frac14$. This contradicts the factor $e^{-gr/\pi}<1$ in PR67.4 (6).

**Scope of Theorem X.** The bound on $n_0$ is not useful numerically. The proof needs $V^2$ multiplicity-free, which makes the history weights positive, and one large type dimension. It says nothing about $SU(3)_6$ or $\mathcal H_3$, where $V^2$ has multiplicities.

## Diagnostic. The smallest input

For $\mathrm{Vec}_{\mathbb Z_2}$ the multiplicity-free rule forces $V=1\oplus g$. Use trivial associators and splitting maps equal to one. Then (1) is a chain with an orientation spin and a type spin on each strand,
$$
 T=(|{+}{-}\rangle\langle{-}{+}|+\text{h.c.})\otimes\big(\tfrac18+\tfrac58XX-\tfrac12YY\big)-q\otimes q .
$$
I rebuilt this matrix from the turn formula as a check. The unit puncture has even type parity and periodic signs. The table gives its two lowest levels, which have opposite one-strand shift, and the ground correlation of the bits $n_i$ at opposite strands.

| $M=2N$ | second unit level of $L$, unscaled | the same in $D_N$ | $\langle n_0n_{M/2}\rangle$ in the ground |
|---|---|---|---|
| 4 | 0.09008 | 0.1802 | 0.835 |
| 6 | 0.03514 | 0.1054 | 0.839 |
| 8 | 0.01716 | 0.0686 | 0.834 |
| 10 | 0.00925 | 0.0463 | 0.835 |
| 12 | 0.00526 | 0.0316 | 0.835 |
| 14 | 0.00309 | 0.0216 | 0.835 |
| 16 | 0.00185 | 0.0148 | 0.835 |

The scaled splitting falls at every step and the effective power of $1/M$ keeps growing, from 2.3 to 3.8. The order parameter does not decay. Sizes $M=6,10,14$ have odd $N$ and lie outside the stated schedule. At $M=8$ the first-harmonic variance is healthy, $s_1\approx1.10$. The lowest scaled energies in the three nonunit punctures are $1.39$, $3.36$ and $3.94$. So the repeated unit bit is the only failure visible there.

Other small checks agreed with the proofs. They covered (4)–(5) of PR61 in all punctures at $N=2$, the exact doubling of X0 at $M=8$, and the wall inequality of step 3 on a cup-only chain.

## Step findings on PR61

- **§1.** The turn is $S(T)_{ij,kl}=T_{j\bar l,\bar ik}$. This gives $S(q\otimes q)=-vv^*$, the block rule of ⟨2⟩2 and $J_i=J_i^*=J_i^\vee$. Equation (2) and condition (R) follow.
- **§2.** The dimer test gives $5/4$ per cell and no negative contribution from links between dimers. The pinched bound $1/2$ per strand is correct. The bounds (3) concern transfer between type labels. They do not locate that transfer at low energy.
- **§3, turned Gaussian domination.** I recomputed the first-order terms of $W(x)W(y)^*$. They give $(x-y)(vR^*-Rv^*)-\frac12(x-y)^2RR^*$, and $S(q\otimes1+1\otimes q)=vR^*-Rv^*$. The Hölder step uses $2N$ rectangular factors with exponent $2N$, and the comparison traces have zero field. The scalar $1/(2N)$ in (5) is right.
- **§3, uniformity in the punctures.** The positive weights $d_z/\mathcal D$ give one inequality for the weighted sum. The zero-temperature limit then gives (5) in every puncture with the same subtraction. No estimate on separate heat ratios follows.
- **§4.** The wrap contributes $e^{\pm2\pi iq_0}=-1$, and $Q\Omega=0$ removes the other phase. The mean energy is at most $\pi^2\|J\|$. The inverse moment, the double commutator and the halving by $U$ are correct.
- **§5.** The products in $\mathcal H_3$ and the trivalent entry from $r_1$ are correct.

## Step findings on PR62 and PR67.4

- **PR62.1.** The marked columns are skew-adjoint, which gives (2) with nonnegative coefficients. I rederived the geometric sum. Its concavity in $1-\cos k$ with value zero at zero also gives $s_m\le m^2s_1$ term by term.
- **PR62.2, ramp.** The smooth ramp is scalar off its support, $l$ strands wrap, and the remaining phase is controlled by $\sqrt{s_1}$ plus a rapidly small tail. The half-turn has sign $(-1)^N=1$.
- **PR62.2, repeated bit and spectral support.** The limiting joint law is diagonal and not a point mass, so (3) follows. Each signed measure retains mass $s_*/2$ in $[c,Cm^2]$. Distinct cell momenta make the states orthogonal.
- **PR62.3.** The seam factor $\chi_u$ on the first strand supplies the phase missing at the wrap. The two parts of (6) test different labels, as stated.
- **PR62.4, $SU(3)_6$.** The four strand labels are distinct, all labels of $V$ have triality one, and $\theta=4\pi/3$. I checked the fusion ring directly. The least dimension at nonzero triality is $2.532=1+2\cos(2\pi/9)$, and $\bar x$ occurs in both $x^2$ and $x(0,2)$.
- **Do the cited WZW data suffice?** Yes for PR62.4. The fusion rules give generation, the grading, the dimensions and noninvertibility. The bond also needs the supplied unitary associators and splitting maps, as the inputs say. No modular or continuum data enter.
- **PR62.5, spectator control.** Correct. The frozen factor keeps the charge mode and gives an exact zero in a nonunit puncture. So the harmonic test alone certifies nothing about the category.
- **PR67.4.** One operator is translated on both half-disks, the commutator is controlled by microscopic locality, and the mean of $|\sin\theta|$ gives $e^{-gr/\pi}$. The factor is uniform in the effects. Theorem X uses this.

## Loopholes in calling this a solution

- **Universality.** PR61.1 does give a bond for every input. Universal existence of the bond is different from universal success, and Theorem X separates the two.
- **Generation.** This is sound. It constrains the site and puts no lower bound on mixing in the vacuum.
- **Finite choices.** The sums $t_c$ depend on relative phases of splitting vectors when $V^2$ has multiplicities. A fixed presentation makes this a definite choice, not a canonical one.
- **Same bond and time.** The same $T$, the same ground subtraction and the same scale $N$ are used in every puncture. This is correct. Equality of the two propagation speeds is not addressed.
- **Noninvertible transport.** None is proved. Away from triality zero, (6) is a **lower** bound. Its upper bound covers only invertible fluxes. PR1 needs bounded energies on generators of the centre, which include noninvertible punctures here.

## What is missing for the goal

| PR1 input | Status for PR61 |
|---|---|
| simple unit ground with uniform gap | false on $\mathcal C_n$ for large $n$ if Theorem X is confirmed, open elsewhere |
| gap above zero in all nonunit punctures | open for every label that centralises the flux |
| heat bound | open |
| bounded energy on generators of the centre | open beyond the flux pair |
| (I), preparation | open |
| (II), compressed energies | proved |
| (III), one speed | open |

The missing idea is a rule that keeps the chain critical when the dimensions are large. The weight $d/(2d_0d_1)$ was fixed to favour transfer between types. For unequal types it gives $J_0$ norm $d/(2\sqrt{d_0d_1})$, while the only term that can remove the degeneracy of X0 stays at norm $1/4$.

## One decisive test

**Decide the bit $n$ for $\mathrm{Vec}_{\mathbb Z_2}$.** Prove or refute $\omega(A(1-A'))\to0$ for the projections $A,A'$ of step 6. The history weights are again nonnegative, because the bond above has nonnegative off-diagonal entries. Steps 4, 6 and 7 should carry over. What is missing is a quantitative form of steps 3 and 5 at fixed coefficients, where walls also allow a hop of weight $\frac18$. A positive answer would remove PR61 at the first nontrivial input, with $V$ forced and no large parameter.

If the bit is confirmed, the natural next trial removes it by projecting each strand to $n_i=+1$. The strands then alternate between $V_0\oplus\bar V_1$ and its dual, which drops a doubled degree of freedom. For $\mathrm{Vec}_{\mathbb Z_2}$ this projected chain is the XXZ chain at anisotropy $4/9$, in its gapless range. The one-strand shift argument of PR61.4 would have to be redone there. I have not tested it at larger dimensions, where a gap is plausible.

## Signature

Signed **Claude Opus 5.5** (`claude-opus-5-5`), 19 December 2026, at the three hashes above. The pass covers the numbered outputs of PR61, PR62 and PR67.4. Lemma X0 and Theorem X are new, proposed and unreviewed. The diagonalisation is evidence only. The scripts are private scratch and are not committed.
