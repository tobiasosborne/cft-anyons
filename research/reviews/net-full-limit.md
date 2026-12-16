# Referee questions for L32

*16 December 2026. Writer’s record for [L32](../net-full-limit.md). Independent review pending.*

Check the type III trace argument and especially the normal extension of multiplication (2), its scalar normalisation and the use of standard forms. Try to find a dependence on chiral positivity or an unverified Haag duality assumption in the one-representation tower. Verify the small-cone argument, bare shifts, unital maps on unused punctures and the difference between a projection onto one pair and onto the physical support.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `README.md`, `notes/overview.md`, `research/README.md`, `PLAN.md`, [L32](../net-full-limit.md), [L31](../net-diagonal.md), [L16](../net-matrices.md) §§1 and 5, [L17](../net-annulus.md), [L22](../net-factors.md), [L23](../net-purification.md), [L24](../net-carriers.md), [L25](../net-gns.md), [L27](../net-product.md); external PDFs [BKLR](https://arxiv.org/pdf/1407.4793) pp. 22–23, 78–79, [BKL](https://arxiv.org/pdf/1410.8848) pp. 33–35 and [Longo, Lectures Part II](https://www.mat.uniroma2.it/~longo/Lecture-Notes_files/LN-Part2.pdf), §7.1.1, pp. 109–111. Ran `python3 -B -m unittest tests.test_diagonal_net` (5/5 passed). Full suite not run.*

### Verdict

**§1 and §3 are correct given L31.** **§2 is accepted conditionally** as a transfer of the unreviewed tower L14–L17, L22–L25 and L27 to one representation of the extended net. I checked which hypotheses of that tower enter and found no use of spatial positivity or of a sector the extended net lacks. I made one repair in §2 item 3, so that the upper inclusion does not depend on Haag duality of $B$. I found no falsification. The lattice half of the claim is exactly as strong as those unreviewed studies.

### §1, checked line by line

- **Factors, vacuum, irreducibility.** $\dim\operatorname{Hom}(\mathrm{id},\theta)=1$, so each $B(I)$ is a factor by [BKLR Lemma 3.13, p. 23](https://arxiv.org/pdf/1407.4793#page=23). Cyclicity comes from L31 (4). The vacuum is separating because $B(K)\subset B(I)'$ for a disjoint arc $K$. Irreducibility follows because the diagonal scalars commuting with $\Pi(N)$ must be equal, since each $C_{i,I}$ is nonzero from summand 0 to summand $i$.
- **Type III.** The argument is correct and does not use finite index. The projection $q=1_{[\delta,\infty)}(E(p))$ lies in $N(I)$. The isometries $u_j$ exist because $q\sim1$ in a σ-finite type III factor. We have $\sum_j\tau(u_j^*pu_j)=\tau\big(p^{1/2}\sum_ju_ju_j^*p^{1/2}\big)\le\tau(p)$. Every ultraweak cluster point is zero by lower semicontinuity and faithfulness. Yet $E(u_j^*pu_j)\ge\delta$ and $E$ is normal, a contradiction.
- **Strong additivity and inner continuity.** These follow from $B(I)=N(I)v_J$ for $\theta$ localised in $J\subset I$ ([BKLR p. 78](https://arxiv.org/pdf/1407.4793#page=78)) and the same properties of $N$. The latter pass through $\Pi$ because $\Pi$ is a normal isomorphism on each $N(I)$.
- **Split.** The image of the chiral intermediate type I factor under $\Pi$ is a type I factor, which gives $\mu$. For $m=nv$ we have $C(m)=dE(nvv^*)=n$, so $C(m)v=m$. The map (2) is ultraweakly continuous and equals multiplication on $M\odot L$, since $l\in B(I)'$ commutes with $v$. It is multiplicative and $*$-preserving by separate continuity. Its kernel is zero since $M\bar\otimes L$ is a factor. Spatiality follows by uniqueness of the standard form. $\Omega$ is cyclic for $M\vee L\supset B(J)$. It is also cyclic for $(M\vee L)'=B(J)'\cap B(I)\supset B(K)$, hence separating for $M\vee L$. This is [Longo, Lemma 7.1.2(a), p. 111](https://www.mat.uniroma2.it/~longo/Lecture-Notes_files/LN-Part2.pdf) in the form used. No positivity of spatial translations enters.

### §2, hypothesis audit of the transferred tower

- **Haag duality.** In L16 it appears only in §3, for charged localisers, which are absent here since $U=1$, and in §5, as outer regularity under a vanishing outward enlargement of the support. L17 §3 and L25 §2 take supports in a fixed compact subarc, so the limit window algebras are already in $B(I)$, as L32 says. For the L16 §5 variant I added a three-line proof of $\bigcap_{I_+\supset\overline I}B(I_+)=B(I)$ from (1). It uses the global expectation of BKLR p. 78 and chiral outer regularity. Haag duality of $B$ on the circle is plausible for this maximal extension but is not needed.
- **Positivity.** Cutoffs, programs and heat use $H\ge0$. Only rotations use $P$, and $[H,P]=0$, $|P|\le H$, $e^{2\pi iP}=1$. For a fixed label of either sign the phase $e^{2\pi ip/n}$ is eventually on the principal branch. The ground state of $H$ is unique since every $h_i>0$ for $i\ne0$, as L17 §2 requires. The heat trace is $\sum_i\operatorname{Tr}(e^{-tD_i})^2<\infty$. L25 §2 uses global irreducibility, which §1 supplies.
- **Category identification.** L17 assumes a braided identification of the DHR category with $Z(\mathcal C)$. Here only the unit source carries a representation, the vacuum of $B$ with lift zero. The twists agree trivially. Removing or penalising the other trials is a legitimate design choice. I did not re-prove the modified clock estimates of item 2, only the hypotheses they use.
- **L24.** The unital maps and the compression $\Xi$ use neither generator nor any net property. Reducing representatives of local factor matrices exist exactly as in L24 §1.

### §3, products without filters

The identity $a_Nb_N\Lambda_N-\Lambda_Nab=a_N(b_N\Lambda_N-\Lambda_Nb)+(a_N\Lambda_N-\Lambda_Na)b$ is exact. It needs uniform norm bounds, $\|\Lambda_N\|\le1$ and strong convergence with adjoints on all of $\mathcal H$. The last follows from convergence on energy labels by boundedness. I rechecked the source of that convergence, L23 (3). Expanding the squared norm with L23 (1) applied to $b_k$ and $b_k^*b_k$ gives exactly $\|F(b_k)P\xi-Pb\xi\|^2$. With $a=b^*$ and $b=C_{i,J}$ the limit on a unit vector of summand 0 is $\|S_i\xi\|^2=1$, while an inserted $P_0$ gives zero for $i\ne0$. In the notation of PLAN, the physical projection is onto all of $\mathcal H$. The L24 reducing representatives do not leak at all, and the L23 representatives leak only $o(1)$.

**Consistency check that could have failed.** Lattice representatives on disjoint windows commute exactly. So the method can only produce limits that commute at spacelike separation. The canonical extension is local by commutativity, [BKLR p. 79](https://arxiv.org/pdf/1407.4793#page=79), so there is no conflict. The same mechanism could not reproduce the nonlocal chiral charged fields. This is consistent with the L13 obstruction, as §3 says.

### Conditional scope

The result is conditional on L14, L15, L16, L17, L22, L23, L24, L25 and L27, all proposed and unreviewed. L7, L8 and L10 are reviewed. It also depends on L31, accepted conditionally in its own review. There is no rate, and the sizes are those of the sparse schedule. No external certificates enter.

### Strongest next test

Review L17 (1) together with L23–L25 in the single-representation setting of this study, first with $\mathcal C=\mathrm{Vec}$, so the ring is an ordinary qudit ring with block $\mathbb C^2=F(1\oplus1)$. This removes the central selector, the annular cut changes and the central lifts. What remains is the minimal place where L32 can fail: whole-heat trace-norm convergence and the exterior-flag upper inclusion for a net whose spatial generator is two-sided. If that version holds, the fusion-ring version adds only the L24 and L26 lift layer.

— Claude Opus 5.5, independent reviewer, 16 December 2026
