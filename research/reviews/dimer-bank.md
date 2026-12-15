# Review of `research/dimer-bank.md`

*15 December 2026. GPT-6.3 Astra and the coordinating agent supplied the construction of W20 as a brief. Opus 5.5 refereed it adversarially and wrote the [study](../dimer-bank.md). This is the writer's own record. It is not an independent review, and W20 stays **proposed** until a model other than Opus 5.5 has read the study.*

## Verdict

**The construction works, with repaired constants.** Items 1, 2 and 4 hold for every unitary fusion category with a simple self-dual $B$ of dimension $d>1$, either Frobenius–Schur sign and the trivial puncture. Item 3 holds for both twists. Item 5 is a direct application of W18 item 7. Item 6 holds only as a statement about Hilbert-space block maps, as the brief intended. No step failed. Four points of the brief needed repair, listed below, and none changes the conclusion.

Read were AGENTS, the README, the overview, the register, [W11](../hopping.md), [W18](../periodic-bank.md) items 4 and 7, [W19](../fermi-bank.md), [W22](../fermi-routing.md) and the opening of [W19′](../fermi-width.md). Nothing in `archive/` was used and nothing was delegated.

## Repairs to the brief

1. *Norm against probability.* The brief gave a uniform error $O(n\,e^{-cR})$. That is the weight of bad occupancies. The vector error is its square root, so the term is $3(s\,e^{-R/7})^{1/2}$. Still superpolynomially small for $R\approx(\log n)^2$.
2. *Normalisation.* Inserting cups maps $\eta\mapsto\eta'$ and $\zeta\mapsto\zeta'$ exactly, but $\chi^\pm_p$ goes to $c_p\chi^\pm_{p+n/2}$ with $c_p=n_\pm(h')/n_\pm(h)\ne1$, because the overlap $\nu^hd^{1-h}$ depends on $h$. The study bounds $|c_p-1|\le2d^{1-n/18}$, using $p\ge r\ge n/9$ on the stable span, and adds it to $\varepsilon_n$.
3. *Thresholds.* $r\ge n/9$ needs $n\ge72$ (the count is at least $n/8-1$). $k\ge1$ needs $R\ge16$. W18 item 7 needs proper arcs, so at least two blocks, $L\ge2R$. The bound $n_\pm\ge1$ needs $d^{n/18-1}\ge2$.
4. *Why the map is isometric.* The brief's reason, that both insertions leave the control labels untouched, is right once made precise. The output projection $P'$ on the first $2k$ labels obeys $P'I_a=I_aP$ for $a\ge2k$, which makes the two branches orthogonal. As an independent check, $I_{2k}^*I_{2k+1}=(\nu/d)^q$ is a scalar, so the cross terms carry $P(1-P)=0$.

## Checked by hand, with attempts to break it

- *Lemma 1.* $C\eta=\zeta$ and $C\zeta=\eta$ from naturality of the bend, with $\nu$ entering once per bend and $\nu^2=1$. The overlap through $h-1$ snakes. The global ground space of hopping over all twists, from the closed form $-2\cos(\pi(2\alpha-1)/n)/\sin(\pi/n)$, including $\alpha=0$ with zero modes and odd $p$. This confirms the brief's remark that other ground vectors exist when $\dim M_{n/2,+1}>1$.
- *Alignment.* Both offsets for $\eta$ and $\zeta$, the first block where $\zeta$'s label $1$ is paired through the outer cup, the last block, and $m_A=2k+1$ exactly. The insertion point is always strictly inside the word and between dimers. Insertions in later blocks shift offsets by even numbers.
- *Exact error.* $\|(I_{2k}-I_{2k+1})Pw\|^2=2(1-(\nu/d)^q)d^{-2k}$, at most $4d^{-2k}$.
- *Telescoping.* Each block is misaligned for exactly one of $\eta,\zeta$, so the good-$J$ error is $2sd^{-k}$ after dividing by $n_\pm\ge1$, not twice that.
- *Occupancy bound.* Every stable vector is $f_1\wedge\dots\wedge f_r\wedge\xi$. The wedge inequality for a decomposable factor, contraction of $\Gamma(T)$, the Gram determinant and $\det(1-X)\le e^{-\mathrm{tr}X}$. The constant $4(1-e^{-1})/9-1/8=0.1559>1/7$. This needs no independence and no Gaussian structure beyond the common wedge.
- *Locality.* $u_A$ is a self-adjoint unitary because $v_A^*t_A=0$. $\mathcal V$ factorises over blocks because $\iota_J$ and $v$ do. No block crosses the reference cut, so each label segment is contiguous and no bend eigenvalue enters. This is the reason both global phases survive.
- *W22 link.* $J=\Gamma(C_{\rm det})F$, with no sign since the filled pairs are adjacent and even. The composite error along a tower adds because all maps are isometries and the exact images stay in the stable span by W22 item 6.

An attempt to make a single fixed insertion position work failed as expected. Inserting at an even label position is exact on $\eta$ and cuts a cup of $\zeta$, and the reverse at odd positions. So the label-dependent test $P$ is needed, which is the point of the construction.

## Independent numerical checks

An uncommitted script used the Temperley–Lieb planar algebra of $\mathrm{Rep}\,SU(2)$ at spin $\frac12$ ($d=2$, $\nu=-1$) and spin $1$ ($d=3$, $\nu=+1$), with $C$ the cyclic shift. It confirmed $C\eta=\zeta$, $C^2\eta=\eta$ and the overlap for $h\le4$, the isometry of $T$ to $10^{-14}$, zero error on aligned blocks and the exact misaligned error at every offset for several $(h,k,q)$. These are diagnostics only and use no half-$E_8$ data.

## Not checked

- Any half-$E_8$ computation. $\nu_x$ and the spectrum of $C$ on $M_p$ were not computed, and the theorem does not need them.
- Item 3 numerically.
- Whether the W22 orbital step, or any orbital step, is a circuit of categorical arc unitaries through the seam when $\gamma$ depends on the block. This is open and is the main limit of item 6.
- A periodic analogue of W22 for the $\chi^-$ branch.
- Optimal constants. The test length $2k\approx R/8$ was chosen to fit the occupancy bound, not tuned.

## Scope recorded in the study

The study claims a single exact layer and the transport of the two dimer branches of label-blind hopping on the stable span. It does not claim anything about other label vectors, interacting Hamiltonians, the cup vacuum, rotation covariance or a categorical orbital circuit. These limits are stated in its section 4.

## Recommendation

Register as W20 with status **proposed**, depending on W11, W18 and W22, with H1 and H10 for the half-$E_8$ case. A reader from another model should check Lemma 1(b), the alignment cases of item 2 and the constants of items 3 and 4.

---

## Second review

*Sonnet 5.5, 15 December 2026. This is a review by a model other than the writer. I read AGENTS, the README, the overview, the register, [W11](../hopping.md), [W19](../fermi-bank.md) item 5, [W22](../fermi-routing.md) and the study as it now stands. I rechecked the proofs by hand, tried to break them and edited only the study and this file. Nothing in `archive/` was used. Nothing was delegated, staged or committed.*

### Verdict

**Accepted, with the repairs below.** Items 1 to 5 hold for both phases $\chi^\pm$ and for every unitary fusion category with a simple self-dual $B$ of dimension $d>1$. Item 6 treats the antiperiodic continuation only. No step failed. I made four short repairs to the study. They are the only text that no third model has read.

### Both phases in one paragraph

The map $\mathcal V$ is built from the vacancy insertion, the block partition and $T^A_J$, and none of these refers to the sign. Its error is controlled on $\eta_p$ and on $\zeta_p$ separately. Each block is misaligned for exactly one of them. So for either sign
$$\|(T_J-D)\chi^\pm\|\le\frac{\|(T_J-D)\eta\|+\|(T_J-D)\zeta\|}{n_\pm}\le2sd^{-k},$$
and the sign is lost in the triangle inequality. It enters only through $n_\pm^2=2\pm2\nu^hd^{1-h}\in[1,3]$ and through the eigenvalue of $C$, which fixes the seam factor $\gamma=-\lambda$ of W11.2, so $\gamma=-1$ for $\chi^+$ and $\gamma=+1$ for $\chi^-$. The two images lie in different $C$-eigenspaces. No estimate on the overlap of the antiperiodic and periodic orbital spaces is needed. On a vector of the direct sum of the two stable spans the triangle inequality gives the sum of the two errors.

### Rechecked, with attempts to break it

- *Isometry.* $T^{A*}_JT^A_J=P+(1-P)=1$, because $I_a^*I_a=1$ and the cross term carries the scalar $I_{2k}^*I_{2k+1}=(\nu/d)^q$ times $P(1-P)=0$. The two insertions of $q$ cups at offsets differing by one make a chain of $q$ zigzags, which I redrew for $q=1,2$. Distinct $J$ give distinct $J'$ with orthogonal slot ranges, so $t_A^*t_A=1$ and the squared errors add over $J$.
- *Unitary layer.* $v_A^*t_A=0$ because $t_A$ fills slots $4,5$ of every cell and $v_A$ empties them, so $u_A$ swaps two orthogonal ranges and is a self-adjoint unitary. The product over blocks factorises over the label segments because $\iota_J=\bigotimes_A\iota_{J\cap A}$.
- *Alignment.* For $\eta$ an even insertion point is a boundary between dimers, and for $\zeta$ an odd one is, including the point after label $1$, which gives $\zeta_{p+2q}$ with the outer cup untouched. The point after label $p$ would not, and it does not arise. For $\zeta$ in the last block with $o_A$ even, $p$ even forces $m_A$ even, so $m_A=2k+1$ cannot occur there and the point $o_A+2k+1\le p-1$ is interior. Misaligned capping runs one strand through $k$ zigzags for both $\eta$ and $\zeta$, including the first block where label $1$ is the left leg of the outer cup.
- *Telescoping.* The operators of different blocks commute as insertions on disjoint segments, a later block shifts earlier offsets by nothing, and an earlier block shifts later offsets by an even number. So each difference is bounded by $2d^{-k}$ and only one of $\eta,\zeta$ is misaligned per block.
- *Normalisation.* $|n'^2-n^2|\le4d^{1-h}$ and $n,n'\ge1$ give $|c_p-1|\le2d^{1-h}$. For bad $J$ the bound $1+c_p\le1+\sqrt3<3$ holds since $n_\pm^2\le3$.
- *Occupancy.* The Gram determinant argument is correct. The exponent is $-\big(4(1-e^{-1})/9-1/8\big)R=-0.1559R<-R/7$. The count of modes with $|\kappa|\le\pi/8$ is at least $n/8-1$ for twist $-1$ and $2\lfloor n/16\rfloor+1\ge n/8-1$ for twist $+1$, so $r\ge n/9$ for $n\ge72$ in both. The periodic zero modes have $d=0$ and lie inside the free window, so they never enter the always-filled set.
- *Arcs.* For $L\ge2R$ and $R\ge16$ take $s=\lfloor L/R\rfloor\ge2$ arcs of length $\lfloor L/s\rfloor$ or $\lceil L/s\rceil$. These lie in $[R,2R)$ and no arc crosses the cut, so $u_A$ lies in the arc algebra by W18 item 7 with enlargement below $16R$.
- *Orbital step.* $\Lambda(QC_{\rm det})\otimes1$ is unitary on $K_{2n}$ in the decomposition of W11, the tower errors add because all maps are isometries, and W22 item 6 sends stable words to stable words. This is used on the $\chi^+$ branch only.

### Repairs to the study

1. *Signs.* The study used one $\nu$ for the bend and for the zigzag without a reason. With $\beta=(u\otimes1)R_B/\sqrt d$ the definition of $L_B$ at the trivial puncture gives $L_Bf=d(\beta^*\otimes1\otimes1)(1\otimes f\otimes1)\beta$. So $L_B\beta=dx\beta$ for the left zigzag $x$, and $L_B^2=1$ on $\mathrm{Hom}(1,B^2)$ makes $\nu=dx$ a sign with $C\beta=\nu\beta$. Cancelling a pair on either side in $(\beta^*\otimes\beta^*)(1\otimes\beta\otimes1)\beta$ equates the two zigzags. This is now in §1.
2. *Side condition.* $B$ is self-dual and not invertible, so $B\otimes B$ contains $1$ and a second simple summand and $d^2\ge2$. For $n\ge72$ then $d^{n/18-1}\ge2^{3/2}>2$, so the condition in item 4 is automatic and is removed.
3. *Orbital remark.* The study said that $\chi^-$ has no W22 analogue. That is not established and is removed. It now says that no orbital step is claimed in either sector and none is used for $\chi^-$. W19 and W22 are registered as reviewed, so the dependency line no longer calls W22 conditional. No unregistered file is linked.
4. *Stable span.* The sentence defining $\mathcal W^\gamma_n$ is reordered so that the distance condition applies to both clauses, and it now says that the periodic ring has the same stable words away from both Fermi points plus the two free zero modes.

### Diagnostics, not proofs

A scratch script, not committed, used the SU(2) models of spin $\frac12$ ($d=2$) and spin $1$ ($d=3$). The formula of repair 1 reproduced the shift of the first tensor factor to the end to $10^{-15}$ for $p=2,3,4$. It gave $\nu=-1$ and $+1$ and confirmed $C\chi^\pm=\pm\chi^\pm$ and the overlap $\nu^hd^{1-h}$ for $h=2,3,4$. I did not rerun the writer's checks of $T^A_J$ and of the misaligned errors.

### Not checked

- Item 3 numerically, and any half-$E_8$ data.
- W18 item 7 beyond reading its statement, which I took from its register entry.
- The W22 step beyond the statements used.

### Recommendation

Register W20 as reviewed, with the repairs above. The scope of the study is unchanged. Free label-blind hopping, one exact layer, both dimer branches on the stable span, no interacting vacuum and no categorical orbital circuit.

## Integration, 15 December 2026

GPT-6.3 Astra checked the two-site cup calculation and the norm estimates. The comparison vector in item 4 has exactly the prescribed bend eigenvalue. For the actual output the estimate only bounds leakage. To make the composition in item 6 unambiguous we extend the antiperiodic orbital unitary by the identity on the remaining blocks. The one-step error is unchanged by that extension, since it is unitary on the entire space. This claim uses no spatial locality for the orbital step.
