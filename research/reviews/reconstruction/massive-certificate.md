# Independent referee report on PR66

19 December 2026. Signed **Opus 5.5** (`claude-opus-5-5`). Reviewed [massive-certificate.md](../../reconstruction/massive-certificate.md), written by Sol, at SHA-256 `8e780f4649d88e0b5040f6d2247b28b796a8a297dcd2227b6b6007aa19a4b3fe` against repository revision `1f56f0f5b414c93091aa8d893d4bf22475660495`.

**Verdict.** PR66.1 to PR66.5 pass as stated. No step needs repair. One certified pair of sizes and times gives, on every sufficiently large even size, a band of exactly $m_z$ levels in each puncture, exponentially narrow, and a positive unscaled gap above the whole band. The constants in one doubling depend only on $(C,m)$. The final band constants also depend on the seed. Nothing in PR66 asserts criticality at an uncertified parameter.

**Provenance.** The study credits the two-moment idea, used in §1 ⟨1⟩2–3, to a private note by Opus 5.5, the model signing here. I did not consult that note and checked the argument from the text and its imports. The proof reviewed is Sol's, so the different-model rule is met for the text. The coordinator may still want a reader from a third model on ⟨1⟩2–3.

## PR66.1, the doubling

- **⟨1⟩1.** The absolute eigenvalues cause no loss because every circumference is even. PR10 T-A step 4 bounds all labels by the unit norm $y_M$ on a mesh that does not depend on the circumference. With $a=G_1(N,T)^{1/N}$ and $b=G_1(N',T)^{1/N'}$, the two endpoints have ratio $(a/b)^{N/(N'-N)}$. Here $b\le a$ and $b$ is bounded below, so $y_M$ converges to a positive limit. Formula (3) then follows at fixed size from the largest power in the unit label. [PR10 T-A](../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer)
- **⟨1⟩2 / ⟨2⟩1.** The spatial ratio and (3) at $N=n$ give $1\le G_1(n,T)/y(T)^n\le(1-\delta)^{-1}$, and the value at $2n$ lies between one and that number. All four comparisons of ranks in (2) are used.
- **⟨1⟩2 / ⟨2⟩2, intermediate sizes.** For $\theta\ge2$, $1-s^{\theta-1}\le(\theta-1)(1-s)$ gives the stated bound with $\max(1,L-1)$. The same list $s_i$ serves every even $N=\theta n$, so the estimate is uniform between dyadic sizes. The order is mesh limit first at each fixed size and time.
- **⟨1⟩2 / ⟨2⟩3.** An entry equal to one is present in the unit list at every mesh by the definition of $y_M$. The other unit entries and all entries off $J$ have first moment $O(\delta)$, so their higher moments are $O(\delta^2)$. This step is where squaring the error becomes possible with a doubling of size.
- **⟨1⟩3.** The unit label bounds $\kappa$ on both sides. The first sum is at least one because the joint top lies in the unit puncture, and the second sum is at most the first. The count of entries above $1/2$ is within $O_L(\delta)$ of an integer and is therefore exact. The times $t$ and $2t$ are related through $y(2t)^N/y(t)^{2N}$, with a real exponent $N/n$ in $[1,L]$.
- **⟨1⟩4.** This is the decisive step and it is correct. The band deficit $a$ is a priori only $O(\delta)$. Off $J$ the turned trace at time $2t$ is already quadratic at $N/n=2,4$, which forces $(Ca)_{J^c}=O(\delta^2)$. Condition (1) and compactness on the cone then make $a$ quadratic. The entries of $C$ may be complex, which is harmless in this norm. Passing to $4t$ costs the factor two in $1-q^4\le2(1-q^2)$. Time powers 2 and 4 of $q$ suffice, so no fourfold change of size or time is needed.
- **⟨1⟩5.** The ratio at $2t$ normalised by $y(2t)$ and the same ratio normalised by the actual tops are both $1+O(\delta^2)$. Their comparison gives (7). Its sign comes from the limit $T\to\infty$ at fixed sizes. Together with (6) at $4t$ this supplies all three comparisons of (2) at $(2n,2t)$. Since $K\delta_0<1$, the new error is below the old threshold and the step iterates.
- **⟨1⟩6.** The iteration gives $K\delta_j=r^{2^j}$. On $n_j\le N<2n_j$ the band deficit is $O(\delta_j/t_j)$, and the complement has deficit at least $|\log(C_2\delta_j)|/t_j$. The second tends to $|\log r|/t$, so $|\log r|/(2t)$ is a legitimate uniform gap in the unscaled generator. Applying (7) at the preceding seed gives the stated rate $\delta_{j-1}^2/t_{j-1}=2\delta_j/(Kt_j)$. The last relation of (5), at $n_j$ and $N$ with one common time, gives the bulk estimate on every even $N$. The lower bound $\Lambda_N\ge Nf$ follows along doublings of $N$.
- **⟨1⟩7.** The choice of $n_j$ gives $t_j\le T$, a bounded ratio $T/t_j$ and a bounded $N/n_j$. The threshold for that larger $L$ holds for all large $j$. The band is the same as in step 6, since both consist of the $m_z$ largest entries.
- **⟨1⟩8.** The unit row gives $\sum_zd_zm_z=\mathcal D$. Both ratios in PR10 T-C (4) tend to $1/\mathcal D\le1/2$, so those strict tests fail for a nontrivial input. A nonunit label with $m_z>0$ contradicts the joint scaled gap in [PR1 §2, input 1](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input).

## PR66.2 and PR66.3

- **§2.** The relation gives $S\Theta S=\Theta^{-1}S\Theta^{-1}$, hence $S^2v=Sv$ for $v,Sv$ supported on twist-one labels. A78.1 identifies $C$ with $S_{\mathrm{mod}}$ or its inverse, and both cases are covered. The positive unit row finishes the cone statement. The proof applies to any set $J$ of twist-one labels, which is how §§4–5 use it with $J$ the support of $m$. [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings)
- **Haagerup.** [HJ29 §4](../../haagerup-extensions.md#4-relative-classification-for-the-haagerup-input) lists the twist-one labels as $0,b,a,c_0$ and the three Lagrangian objects as $\mathbf1+b+2c_0$, $\mathbf1+b+2a$ and $\mathbf1+b+a+c_0$. The support and arithmetic-mean statements follow.
- **§3.** The slack below $\delta_0(m)$ and positive denominators give openness at one finite seed. Disjointness uses the limit of $\operatorname{Tr}e^{-D_{z,N}}$ with the common top. Connectedness then supplies a fixed parameter outside all the sets. This excludes certified massive cells only. The scope paragraph says so correctly and §5 shows that the exclusion can be a coexistence point.

## The two controls

- **PR66.4.** A24.1 gives $S(A)=1-P$. The empty torus gives $Cm=m$, and A1 item 4 at the empty word gives twist one on the support. The tops are exactly linear in $N$ with gap at least $d$, so every error in (2) tends to zero as $t\to\infty$ at the two fixed sizes. [A24.1](../../turned-strip.md#1-the-cut) · [A1 item 4](../../annulus-lattice.md#2-results)
- **PR66.5 ⟨1⟩1.** On real matrices $S(M\otimes N)=|(1\otimes M)R\rangle\langle(1\otimes N)R|$. The scalar $-J_0/2$ removes exactly $2J_0$ on the cup line. The field and bias enter only $B$, where PR10 asks just for a Hermitian turn.
- **PR66.5 ⟨1⟩2–3, seams.** The seam multiplies only the flipped leg of a wrapped $X_b\otimes X_b$ by $\chi(g)$. In the all-$b$ block the product of bond signs is $\chi(g)$, so the top occurs only for $\chi=+$, once in each grade. In the all-$a$ block it occurs in grade zero for either character. Mixed strings lose at least $2J_0$ by (10). The disjoint $B$ pairs give each $a$ strand at most one field term.
- **PR66.5 ⟨1⟩4 and QED.** The competing block is lower by $2N|\lambda|$ at each nonzero bias. At zero bias two unit levels coincide and the temporal ratio is at most $1/2<1-\delta_0$ at every seed. The uncertified set is therefore exactly $\{0\}$ and the slope of the top energy jumps there.

## External statements checked

- [Bakalov–Kirillov (3.1.17), p. 51](https://ncatlab.org/nlab/files/BakalovKirillov-Ch3-ModularTensorCategories.pdf#page=5) states $(st)^3=\sqrt{p^+/p^-}\,s^2$ for the normalised $s$. The page link is right.
- [Davydov–Müger–Nikshych–Ostrik, Lemma 5.27, p. 28](https://arxiv.org/pdf/1009.2117#page=28) states equality of central charges for Witt-equivalent pseudo-unitary categories. Multiplicative central charge one for the centre is in its **proof**, quoting a theorem of Müger. The study cites the proof as well, so the attribution is accurate.

## Optional wording

None of these affects the verdict.

1. PR10 T-A says "sufficiently large even $n$" and names no $n_*$. As I read its proof, the restriction is only the room to recut away from two bonds, independent of bond values, time and mesh. One clause saying this would make the finiteness of the test and the common schedule in §3 explicit.
2. In §2, "Let $J$ be any set of labels with twist one" would match the use in §§4–5.
3. $K$ and $\delta_0$ are proved to exist and are not given numerically. Certifying a concrete seed by (2) first requires evaluating them. The applications in §§4–5 avoid this by sending $t\to\infty$.

## Diagnostics

These small checks are not part of the proof or the verdict.

- Exact matrices for §5 at $N=2$, with the seam, in all four punctures for $J_0=0.3,1,2.5$ and $\lambda=-0.6,0,0.6$. The hypothesis (R), the top $N(3J_0/2+2+|\lambda|)$, the rank vectors including $m^a+m^b$ at zero, and the gap bound all agree.
- The choice $u=1\oplus g$, $A=X\otimes X$, $B=X\otimes X+h(Z\otimes1+1\otimes Z)$ satisfies (R) and has exact free-fermion traces, which matched direct diagonalisation at six strands. From $(n,t)=(4,1)$, five doublings gave errors $0.816, 0.392, 0.0492, 5.5\cdot10^{-4}, 5.2\cdot10^{-8}, 3.3\cdot10^{-16}$ at $h=1.6$ against $m^a$. At $h=0.5$ against $m^b$ they ended at $3.3\cdot10^{-13}$. The ratio of each error to the square of the previous one stayed below one. At $h=1$ both errors stayed near $0.996$.

No other study, test or register entry was changed.
