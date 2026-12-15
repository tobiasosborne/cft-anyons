# Review of `research/dimer-range.md`

*Referee Sonnet 5.5, 15 December 2026. The coordinating agent supplied the Astra proof as a brief. The referee rederived every step, tried to break it numerically and symbolically, repaired the points below and wrote the study. This is a referee pass on the argument and not an independent review of the written proof. Consulted were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W27](../dimer-local.md) with its review, the coordinator's notation sheet for W28 to W31, and for the form of the ordered input only the statement of the W29 draft in the working tree. No proof of W28, W29, W30 or W31 was read. Nothing in `archive/` was used. Since the referee also wrote the study, W28′ stays proposed until a different model has read it.*

## Verdict

| Label | Verdict |
|---|---|
| W28′.1 | **Proposed, sound.** Nesting for $l\ge5$ holds for every $d>1$. The case $l=4$ holds if and only if $d>\sqrt2$. |
| W28′.2 | **Proposed, sound.** $S_3\cong B\oplus B$ and $\dim q_3=d(d^2-2)$. |
| W28′.3 | **Proposed, sound.** The common kernel of all translates of $q_r$ in $B^l$ is $S_l$ for $l\ge r$, with $r=4$ always and $r=3$ exactly for $d>\sqrt2$. |
| W28′.4 | **Proposed, sound.** Two-sided comparison $\gamma q_l\le Q_l\le(l-r+1)q_l$. |
| W28′.5 | **Proposed, sound,** with two additions to the brief. The upper comparison $F\le(2b+3-r)G$ makes the two gap statements equivalent. The comparison needs $r\le b+1$. |
| W28′.6 | **Proposed, sound.** Half-$E_8$ has $d_x\approx2.96$. |
| Interface | **Conditional.** Only the ordered statement is proved. |

## What was checked

- *Overlap.* The snake lemma of W27 gives $u_0^*u_1=\omega^h1_B$ for $L=2h+1$ and $\omega^{h-1}\beta^*$ for $L=2h$, so the norm is exactly $d^{-\lfloor(L-1)/2\rfloor}$. It is at most $1/d$ for $L\ge3$ and equals $1$ at $L=2$. The Gram operator of $[T_0\ T_1]$ is then at least $1-1/d$. This is the precise form of the brief's "linearly independent since $l-2\ge3$".
- *Coordinates.* With $f=T_0g_0+T_1g_1$ unique, a subobject that is a sum of a piece of each summand intersects another such subobject summand by summand. No orthogonality of $T_0,T_1$ is used, so the change of coordinates need not be unitary.
- *Parities.* All twelve identities of Step 2 were expanded cup by cup. For $l=5$ and $l=6$ they were also read off as pictures and confirmed numerically. In the odd case the two constraints pin different summands, the left cup pins the $T_1$ coordinate and the right cup the $T_0$ coordinate, so the intersection is the product of two pinned pieces. In the even case both constraints pin the same $T_1$ coordinate, on the two different pairs of legs $(1,2)$ and $(l-1,l)$, while $T_0$ is free on both sides.
- *Even case, the missing step.* The brief says the intersection is the corresponding orientation of $S_l$. In the even case this needs $\lambda_2\wedge\rho_2=\mathrm{ran}(\beta\otimes\beta)$. It holds because the two projections act on disjoint tensor factors and so commute by the interchange law. This was added.
- *The case $l=4$.* $V^*(1-P_1)(1-P_3)V=(1-2/d^2)1+d^{-2}\beta\beta^*$ was rederived from the two zigzags and $(\beta^*\otimes\beta^*)V=\bar\omega\beta^*$. Its nonzero spectrum on the path model is $\{1-d^{-2},1-2d^{-2}\}$ as predicted. The deduction of $(U_1+U_2)\cap(U_2+U_3)=U_2+(U_1\cap U_3)$ from $U_2\cap(U_1+U_3)=0$ is two lines and was checked.
- *Sharpness at $d=\sqrt2$.* $S_3$ is a direct sum $B\oplus B$ of dimension $2d$ since $|\omega|<1$. So $\dim q_3=d(d^2-2)$ and $q_3=0$ at $d=\sqrt2$. Then $(S_3\otimes B)\wedge(B\otimes S_3)=B^4$ while $\dim S_4\le d^2+1=3<4$. So the case $l=4$ fails there, and so does width $3$. Numerics agree. This also yields $d\ge\sqrt2$ without the elementary count in the brief, which is also correct.
- *Induction.* $K_{l+1}=(K_l\otimes B)\wedge(B\otimes K_l)$ uses that $T\mapsto T\otimes1_B$ and $T\mapsto1_B\otimes T$ preserve meets, which follows from $P\wedge Q=\lim(PQ)^n$ in finite dimensions.
- *Comparison.* A translate of width $r\le b+1$ meets at most two consecutive blocks and lies in one or two windows, never three. So $\sum_iQ_i\le2F\le2\sum_iQ_i$. The brief's lower bound $F\ge\frac c2G$ follows, and the upper bound $F\le(2b+3-r)G$ follows from $Q_l\le(l-r+1)q_l$.
- *Kernel.* $\ker F^{(r)}_p=K_p=\ker G_p$ for $p\ge2b$ was derived from Step 5 alone, without H28. The two dimerisations are $\eta_p$ and $\nu_C\zeta_p=v_1^{(p)}\beta$, independent since $d^{1-h}<1$.
- *No hidden tensor-product assumption.* Subobjects, meets and joins were taken in $\mathrm{End}(Z)$ and read on the multiplicity spaces $\mathrm{Hom}(X,Z)$. The only tensor operations are the unital $*$-homomorphisms $T\mapsto1\otimes T\otimes1$ and the interchange law. Simplicity of $B$ is used only for $\mathrm{Hom}(1,B)=0$. Self-duality gives the cup $\beta$ and the zigzag.

## Corrections and additions to the brief

1. *Interchange for $l=4$.* The brief states $(U_1+U_2)\cap(U_2+U_3)=U_2+(U_1\cap U_3)$ as needed and proves $U_2\cap(U_1+U_3)=0$. The deduction between them is now written out.
2. *Even parity.* See above, the meet of the two pinning subobjects.
3. *Width $3$ is exactly $d>\sqrt2$.* The brief says width $3$ for $d>\sqrt2$. It fails at $d=\sqrt2$ since $q_3=0$ there. Width $4$ works at $d=\sqrt2$ because Step 2 uses only $d>1$.
4. *Windows.* $r\le b+1$ is needed so that every translate lies in some window. The brief left this implicit.
5. *Two-sided comparison.* The brief gives only the lower bound. The upper bound shows the gap statements for $F$ and $G$ are equivalent up to $b$-dependent constants.
6. *Constants.* $c=\min_l\gamma_l$ depends on $b$ and the category. Numerically it decreases slowly in $l$. For the Fibonacci category and $r=3$ the values $\gamma_l$ at $l=6,7,8,9$ were $0.188$, $0.116$, $0.128$, $0.089$. No uniformity in $b$ is claimed.
7. *Convention on $S_l$.* The comparison uses the convention $S_l=\mathrm{ran}\,v_0\vee\mathrm{ran}\,v_1$ in $B^{\otimes l}$ and assumes W28 means the same. This is stated as part of H28.

## Attempts to break it

- *Non-Temperley–Lieb categories.* The path model has Temperley–Lieb commutants only. The meets and translate kernels were therefore also computed as ordinary subspaces in the representation categories of $O(n)$ and $\mathrm{Sp}(n)$, $B=\mathbb C^n$, with $\beta$ symmetric ($\nu_z=+1$) or symplectic ($\nu_z=-1$), for $n=2,3,4$ and $l$ up to $8,6,5$. All agree with the claims, so no braiding or bigger commutant breaks them, and the sign of $\omega$ is immaterial.
- *Boundary of the range.* The overlap bound fails exactly at $L=2$ and the case $l=4$ fails exactly at $d=\sqrt2$. Both were located numerically.
- *Intersections that are not coordinatewise.* If $T_0$ and $T_1$ were not jointly injective the box rule would fail. At $L=2$ this happens, and the same code shows $(S_3\otimes B)\wedge(B\otimes S_3)$ strictly larger than $S_4$ at $d=\sqrt2$ only.
- *Odd $p$.* $\mathrm{Hom}(1,B)=0$ since $B$ is simple and not the unit, which is why the kernel on odd chains is zero in every category with these hypotheses.
- *Chain comparison.* For $b=3$ and $p\in\{10,12,14\}$ in the Fibonacci, $d=2$ and $d=\sqrt2$ path models, every split into blocks of $3$ and $4$ tried, the matrix $F-\frac c2G$ was positive semidefinite to $1.5\times10^{-15}$ and $\ker F=\ker G$ with dimension $2$.

## Diagnostics, not proofs

Scratch scripts, not committed. In path representations for $d=\sqrt2$, $2\cos(\pi/5)$, $2\cos(\pi/7)$, $2$ and $2.5$ the following were confirmed. The overlap norm, Step 2 for $5\le l\le8$, the failure of $l=4$ at $d=\sqrt2$, the Gram spectrum, the kernel of $Q^{(4)}_l$ for $4\le l\le8$, and the kernel of $Q^{(3)}_l$ for $d>\sqrt2$ and its failure at $d=\sqrt2$. The finite-size least eigenvalue of $F^{(4)}_p$ for $d=2$ was $0.792$, $0.649$, $0.567$, $0.517$, $0.483$ at $p=10,\dots,18$. This is a decreasing sequence with no extrapolation and it does not test H28, which is about large $b$.

## Implication for W31, conditional

If W28 delivers its ordered gap for some $b\ge3$, then the same kernel and a gap at least $\frac c2$ times it hold for the sum of all translates of the single projector $q_4$, or $q_3$ when $d>\sqrt2$, in particular for half-$E_8$. The W29 draft states its input as a fixed finite list of positive contractions of width at most $k_*$ with an ordered gap above projections $P_p$ of the word. The pair $(F^{(r)}_p,\Pi_p)$ has that form with one contraction and $k_*=r$. If W29 keeps its draft exponent $D=k_*^2+11k_*+1$ this would read $61$ for $r=4$ and $43$ for $r=3$, and the dependence on $b$ and $d$ would enter only through the gap constant. This was not checked and nothing here proves W29. W29 also asks that $P_p$ commute with the penalties through the seam. Here only the ordered translates are shown to annihilate $K_p$, and $K_p$ is $C$-invariant by W27. The identification of seam windows with $C$-conjugates of ordered translates is not checked. W30 and W31 were not read.

## Not checked

- H28 itself, and any uniformity of $a$ or $c$ in $b$.
- Seam windows, any physical transfer, any hopping gap, any CAR or conformal consequence.
- Categories with $B$ not self-dual, and non-unitary or non-semisimple settings.
- That W28 defines $S_l$ and $q_l$ as in §1 of the study.
- Any independent second-model reading of the proof.

## Independent review

*Opus 5.5, 15 December 2026. This model did not write the original proof or text. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, the referee pass above, [W27](../dimer-local.md), [W28](../dimer-gap.md) and [W11](../hopping.md) §1 to §3. W29 and W31 were not read or assumed. Nothing in `archive/` was used.*

### Verdict

| Label | Verdict |
|---|---|
| W28′.1 to W28′.6 | **Sound.** Every step was rederived. One gap in the setting was repaired, namely that $T\mapsto T\otimes1$ preserves joins as well as meets. |
| W28′.7 | **Added in this pass, proposed.** It needs a reader other than Opus 5.5. |
| Passage to W30 | **Added in this pass, proposed,** and conditional on W28, which is itself proposed. |

### What was rederived

- *Overlap.* $u_0^*u_1=\omega^h1_B$ for $L=2h+1$ and $\omega^{h-1}\beta^*$ for $L=2h$, so $\lVert T_0^*T_1\rVert\le d^{-1}$ for $L\ge3$. The Gram operator of $[T_0\ T_1]$ is at least $1-d^{-1}$, and the box rule follows from uniqueness of coordinates in each $\mathrm{Hom}(X,\cdot)$.
- *Exposed ends.* All twelve identities of Step 2 were redrawn leg by leg. For even $l=2m$ the free legs of $T_0$ are $(1,l)$ and those of $T_1$ are $(1,2,l-1,l)$. For odd $l=2m+1$ they are $(1,l-1,l)$ and $(1,2,l)$. In the odd case the left constraint pins the $T_1$ coordinate and the right one the $T_0$ coordinate. In the even case both pin $T_1$, on commuting projections, whose meet is $\mathrm{ran}(\beta\otimes\beta)$. The identification $S_{l-1}\otimes B=\langle\cdot,\cdot\rangle$ uses $\mathrm{ran}(w)\otimes B=\mathrm{ran}(w\otimes1_B)$ and that $\otimes1$ preserves joins. Both are now stated in §1.
- *Width $3$ and $d=\sqrt2$.* $V^*(1-P_1)(1-P_3)V=(1-2d^{-2})+d^{-2}\beta\beta^*$ was recomputed from the two zigzags. $S_3\cong B\oplus B$ gives $\dim q_3=d^3-2d\ge0$, hence $d\ge\sqrt2$ in every unitary fusion category with such $B$, and $q_3=0$ exactly at $d=\sqrt2$. There $\dim S_4\le3<4$, so the case $l=4$ and width $3$ fail together. Width $4$ uses Step 2 alone, which needs only $d>1$.
- *Local to large.* The induction $N_{l+1}=(N_l\otimes B)\wedge(B\otimes N_l)$ starts at $N_r=S_r$ and uses Step 3 only at $l+1=4$. The meet symbol of Step 5 was renamed $N_l$, since $K_p$ already denotes a Hom space in §1. In Step 7 a window of width $r\le b+1$ cannot contain a whole block plus a leg on each side, so it meets at most two blocks, lies in one or two pair windows and never in three. This gives $F\le\sum_iQ_i\le2F$, and with $\gamma q_l\le Q_l\le(l-r+1)q_l$ it gives both comparisons.
- *Conditions of W28.* W28 defines $v^l_\sigma$, $\Pi_l=R_0\vee R_1$ and $q_l$ exactly as §1 does, with $\beta$ the same up to a phase on a line. Its blocks have lengths $b$ and $b+1$, at least $b-1\ge2$ of them for $p\ge b^2-b$, and its penalties sit on consecutive pairs, as in §1. W28 items 2 and 4 give $\ker G_p=\mathrm{span}\{\eta_p,\zeta_p\}=K_p$ and a gap $1-2\varepsilon$ for $b\ge3$ and $d^{\lfloor(b-1)/2\rfloor}>21.98$. So H28 holds with $a=1-2\varepsilon$ and $p_0=b^2-b$. W28′ asks $b\ge r-1$, which $b\ge3$ meets for $r\le4$. At $d=\sqrt2$ the least $b$ is $19$, and for half-$E_8$ it is $7$.

### Cyclic translates and the passage to W30

The old interface paragraph left open how a translate through the end of the word acts. It is now item 7 with Step 9. Naturality of the right bend, W11 Step 1, gives $C(X\otimes1_B)C^{-1}=1_B\otimes X$ on $M_p$. So $C^{j-1}q_r^{[1]}C^{1-j}=q_r^{[j]}$ for $j\le p-r+1$, and the cyclic sum is $F^{(r)}_p$ plus $r-1$ positive seam terms. W27 item 1 makes $K_p$ invariant under $C$, so the seam terms kill $K_p$, the kernel stays $K_p$ and the gap of $F^{(r)}_p$ passes to the cyclic sum. This is exactly (G) of W30 for the one-element list $\{q_r\}$, with $P_p=\Pi_p$, a single width $r=3$ for $d>\sqrt2$ and $r=4$ for $d=\sqrt2$. That a ring window at any position acts on the word as such a conjugate is W30 Lemma 2 and the seam remark after it. The stale remarks on W29 and W31 were removed from the study. The paragraph on W29 under "Implication for W31" above is superseded.

A diagnostic was added. For spin $\frac12$ of $SU(2)$, $q_3$ is the spin-$\frac32$ projection and $T^{(3)}_p$ is the Majumdar–Ghosh chain. Its kernel on singlets has dimension $2$ at $p=8,10,12$, as item 7 predicts. This tests nothing about H28.

### Remaining gaps

- W28 is proposed. Until it is accepted, item 5(c), item 7's bound and the passage are conditional.
- $c$ is not computed and no bound uniform in $b$ is known.
- Item 7 and the passage were written by the reviewing model and need a different model's reading.

## Second check of item 7 and the passage to W30

*Sonnet 5.5, 15 December 2026. This model did not write item 7, Step 9 or the passage, which Opus 5.5 added. It did write items 1 to 6, which Opus 5.5 reviewed, so for items 1 to 6 this is not a new independent reading and none is claimed. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, the passes above, [W28](../dimer-gap.md), [W30](../hopping-gap.md) with its review and W31. The proof of W28 was read for its statements and not re-derived. Nothing in `archive/` was used.*

### Verdict

| Claim | Verdict |
|---|---|
| Item 7, the cyclic sum $T^{(r)}_p$ has kernel $K_p$, commutes with $C$ and with $\Pi_p$, and obeys $T^{(r)}_p\ge\frac{ca}2(1-\Pi_p)$ for $p\ge\max(p_0,2b)$ | **Sound** given H28 and item 5(c). |
| Passage to W30, hypothesis (G) for $\{q_r\}$ with $\ell=r$, $p_0=b^2-b$ and gap $c(1-2\varepsilon_{28})/2$ | **Sound,** and conditional on W28, which is proposed. |
| The numerical values $b=19$ at $d=\sqrt2$ and $b=7$ for half-$E_8$ | **Correct.** |

### What was rederived

- *Conjugation by the bend.* W11 Step 1 gives $C((X\otimes1_B)g)=(1_B\otimes X)Cg$ for $X\in\mathrm{End}(B^{p-1})$, so $C(X\otimes1_B)C^{-1}=1_B\otimes X$ on $M_p$. A term $q_r^{[i]}$ with $i+r-1\le p-1$ has the form $X\otimes1_B$, so $Cq_r^{[i]}C^{-1}=q_r^{[i+1]}$ for $i\le p-r$, and induction gives $C^{j-1}q_r^{[1]}C^{1-j}=q_r^{[j]}$ for $j\le p-r+1$. The index range in the text is right. The terms $j=p-r+2,\dots,p$ are the $r-1$ seam terms, positive, and $C^p=1$ makes the sum over $j\in\mathbb Z_p$ well defined.
- *Invariance of $K_p$.* For even $p$, $C\eta_p=\zeta_p$ and $C\zeta_p=\eta_p$ (W27 item 1, and W28 Step 6 where $C\zeta_p=\eta_p$ is derived from the naturality of $L_B$). So $CK_p=K_p$ and the orthogonal projection $\Pi_p$ commutes with the unitary $C$. For odd $p$ the space is $0$. Each term $C^{j-1}q_r^{[1]}C^{1-j}$ kills $K_p$ since $C^{1-j}K_p=K_p$ and $q_r^{[1]}K_p=0$ by item 5(a).
- *Kernel chain.* Every term is positive and $F^{(r)}_p$ is a subsum, so $K_p\subseteq\ker T^{(r)}_p\subseteq\ker F^{(r)}_p=K_p$, using $\ker F^{(r)}_p=K_p$ from item 5(a), which holds for $p\ge2b$ without H28.
- *Bound.* $T^{(r)}_p\ge F^{(r)}_p\ge\frac c2G_p\ge\frac{ca}2(1-\Pi_p)$ by item 5(b), the hypothesis H28 and $\Pi_p$ being the kernel projection of $G_p$.
- *Passage.* W28 items 2 and 4 give $\ker G_p=K_p$ and $G_p\ge(1-2\varepsilon_{28})(1-\Pi_p)$ for every admissible split of $p\ge b^2-b$ when $s<\frac17$. That is H28 with $a=1-2\varepsilon_{28}$. Then $b^2-b\ge2b\ge r$ for $b\ge3$, so item 7 applies for $p\ge b^2-b$. The definitions of $q_{s,r}$ and $T_p$ in W30 and the $C^{j-1}(q_r\otimes1)C^{1-j}$ here agree, with the same $C=L_B^{-1}$ at the trivial puncture. For the widths, item 2 gives $\dim S_3=2d\le d^3$, so $d\ge\sqrt2$ for every simple self-dual $B$ with $d>1$, and the two cases $d>\sqrt2$ and $d=\sqrt2$ exhaust the possibilities.
- *Numbers.* With threshold $d^{\lfloor(b-1)/2\rfloor}>21.98$, $d=\sqrt2$ needs $b-1\ge18$ since $\sqrt2^{\,8}=16$ and $\sqrt2^{\,9}=22.6$, so $b=19$. For $d=[3]=1+2\cos\frac\pi{15}\approx2.956$ one has $[3]^2=8.74$ and $[3]^3=25.8$, so $b=7$. Both agree with item 5 of W28 for the stronger threshold $25$, where $b=21$ and $b=7$.

### Numerical sanity

In the vector model $B=\mathbb C^2$ of $SU(2)$, so $d=2>\sqrt2$, with $C$ replaced by the cyclic shift as in the first pass, the cyclic sum $T^{(r)}_p$ on singlets was compared with the ordered sum $F^{(r)}_p$. For $r=3,4$ and $p=10,12$ both had kernel of dimension $2$, the eigenvalues of $T$ dominated those of $F$ in order, and the least non-zero eigenvalues were as follows.

| $r$ | $p$ | $T^{(r)}_p$ | $F^{(r)}_p$ |
|---|---|---|---|
| 3 | 10 | 0.816 | 0.325 |
| 3 | 12 | 0.617 | 0.269 |
| 4 | 10 | 1.748 | 0.792 |
| 4 | 12 | 1.379 | 0.649 |

The values for $r=4$ and $F$ agree with the finite-size list in the study. These sizes are far from the regime of H28 and say nothing about uniformity. In the same model the block operator for widths $\{4,5,6\}$ and the singlet kernel were used in the check of W37, with consistent results.

### Remarks

- W37 does not use item 7. It obtains (G) for the three widths $2b,2b+1,2b+2$ of W31 directly, because the block penalties of W28 are distinct terms of the cyclic sum. Item 7 matters for the variant with one short penalty, for half-$E_8$ the width $3$.
- Item 3 of the study is stated for $r=3$ with $d>\sqrt2$ and $r=4$. Its proof gives the same kernel for every width $r\ge4$, since it uses only $N_r=S_r$ and the nesting of item 1 at $l+1\ge5$. This is used in W37 and could be said in the study.

### Remaining

- Item 7 and the passage now have one reader other than their writer. The header of the study still says that no second model has read them, and the coordinator should decide whether to update it.
- Both remain conditional on W28, which is proposed, and on the uncomputed $c$.
