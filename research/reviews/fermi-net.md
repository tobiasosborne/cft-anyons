# Review of the proof idea in `research/fermi-net.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra supplied the idea as a brief. The referee derived each step, repaired the hypotheses where noted and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), [the overview](../../notes/overview.md), [the register](../README.md), [W18](../periodic-bank.md), [W11](../hopping.md) and §§1, 3 and 5 of the W19 draft, which is a scratch file outside the repository. The parallel W22 study was not read. Nothing in `archive/` was used.*

*The written text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim | Verdict |
|---|---|
| Limit one-particle space is $L^2(\mathbb T;\mathbb C^2)$ with the two Hardy signs | **Correct** under H1–H4, with a uniform window in H1. |
| Arc subspace is exactly $L^2(I;\mathbb C^2)$ | **Correct.** |
| Vacua define the polarised Fock state | **Correct.** It needs only $\sum\delta_n<\infty$. |
| Arc net of the even representation is even local CAR | **Correct.** |
| $\mathrm{End}((1\oplus g)^{\otimes m})$ is even CAR on the arc in the neutral sector | **Correct** for proper arcs, seam included. |
| Embedding is W18 with $\chi(g)=-1$ followed by local gates | **Correct.** |

## What was checked

- *Flat windows.* H1 makes the window maps $\Phi_n$ compatible. H2 puts every finite-stage vector into a window after a number of steps depending only on $w$. Every basis vector $e_{\varepsilon,j}$ is attained.
- *Perturbation.* The telescoping bound uses only $\|(G_n-U^0_n)P\|\le\delta_n$. Surjectivity survives because $\Delta_t\to0$.
- *Occupancy signs.* $\cos(\pi/2+q)=-\sin q$ and $\cos(-\pi/2+q)=\sin q$. So the filled modes are $j<0$ near $+\pi/2$ and $j>0$ near $-\pi/2$.
- *Carrier.* $f(x+1)=-f(x)$ and $4\mid n$ make $n^{-1/2}f(y/n)i^{\varepsilon y}$ antiperiodic, with Fourier coefficients on the modes $\varepsilon\pi/2+2\pi j/n$ and unit phases.
- *Collar.* Coarse site $4X+r$ goes to $8X+r$, a shift of $r/(2n)$ on the circle. A fine distance $r_n$ is $r_n/(2n)$. The sum defining $\tau_s$ is finite and $E_s(I)$ is increasing.
- *Both inclusions of Theorem 2.* The pairing with a disjoint test function vanishes exactly at every large finite stage, not only in the limit.
- *Even GNS space.* The even vacuum orbit is dense in even Fock space by the parity projection. No Reeh–Schlieder property is used.
- *Signs.* The half-braiding sign of $f$ reproduces the reordering sign of the exterior algebra. Rotation gives $\gamma=(-1)^{a-1}\chi$, so $1$ and $f$ are antiperiodic.
- *Gates.* $F_X$ is even, on two adjacent sites, so it is an endomorphism of $Y^{\otimes2}$. Its generator squares to $-1$ on the span of the empty and filled pair, and the angle $\pi/2$ exchanges them.

## Repairs and additions to the brief

1. *Uniform windows.* "The same $(\varepsilon,j)$ eventually" is not enough. The argument needs exactness on $|q|<w$ with $w$ independent of $n$.
2. *Occupancy.* H3 does not follow from H1 and H2 and is stated on its own.
3. *No alias estimate.* The window identification is an isometry on the whole finite space, so absolute summability of $\hat f$ is all the control needed.
4. *States and vectors differ.* Convergence of states needs $\sum\delta_n<\infty$. Norm closeness of the reference vectors needs the stronger hypothesis on filled pairs and $\sqrt n\,\delta_n$.
5. *Details and states.* The pulled-back state depends on $S_n$ only. The filling of the details affects vectors, not observables.
6. *Parity quotient.* The warning is right and sharp. $(-1)^N$ is trivial on $K_{1,n}$ while its image is not on $K_{1,2n}$. The full finite even algebra is the sum over the punctures $1$ and $f$.
7. *W18.* For the fermion lift, $\iota$ agrees with $\alpha_P$ on the whole sum over $1$ and $f$, not only on proper arcs.
8. *Non-vacuity.* §5 gives an explicit isometry obeying H1–H3. It is a referee addition with no second reader.

## Attempts to break it

- *Pure dilation about $0$.* Modes there never reach $\pm\pi/2$. This violates H2 and would enlarge the limit space. The contraction hypothesis is essential.
- *Phases in the windows.* A phase linear in $j$ would translate envelopes and move supports. H1 fixes unit phases, and H1 with H4 then keeps positions.
- *Spread of order $n/\log n$.* The collar sum diverges and Theorem 2 gives nothing. H4 is needed as stated.
- *Arcs through the seam.* Antiperiodic signs change basis vectors by $-1$ but not the subspace of an arc, so neither $E_s(I)$ nor $L^2(I)$ sees the cut.
- *The whole ring as one arc.* $\mathrm{End}(Y^{\otimes n})$ is not faithful on the neutral sector. The theorem uses proper arcs and the separate algebra of item 6.
- *Very long arcs.* $\tau_s\ge3/(2n_s)$, so no finite-stage arc used here is the whole ring.

## Limitations

The result is conditional on H1–H4. No bank satisfying H4 was verified. It concerns free fermions only, with no dynamics, covariance, positivity, duality, central charge or sectors. The periodic punctures are untouched. Sizes run along one doubling sequence.

## Diagnostics, not proofs

A private script (not a repository test) used numpy. For the two-branch map with a smooth mixing angle at $n=8,16,32,64,128$, isometry, occupancy and translation by four coarse against eight fine sites held to $2\times10^{-14}$. The largest observed contraction ratio was $0.78$, below $5/6$. For $n=4,6$ and all four punctures, word rotation equalled $\Lambda(s_\gamma)$ with $\gamma=(-1)^{a-1}\chi$. On the words `ccccdddd`, `cdcddc` and `dccdc`, gathering with $\chi=-1$ equalled $\alpha_P$ on all tested bilinears. With $\chi=+1$ it failed on the last two, and the first has no detail before a retained cell. On one cell the filled pair gate after empty insertion intertwined the annihilators exactly. The repository test suite, 138 tests, passed. It contains no test of this study. Nothing was committed.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W23 | A doubling bank with flat windows, momentum contraction, preserved occupancy and summably local approximants has limit one-particle space $L^2(\mathbb T;\mathbb C^2)$. The arc algebra of the even limit is $\mathrm{CAR}_+(L^2(I;\mathbb C^2))$ in the two-chirality Hardy Fock representation. | Free half-filled hopping, $4\mid n$, antiperiodic punctures $1$ and $f$ of $\mathrm{Vec}_{\mathbb Z_2}$. H1–H4 assumed. No dynamics or CFT axioms. | A1, W11, W18 | proposed | [study](../fermi-net.md), this review |

## Second reading, Opus 5.5, 15 December 2026

*Read afresh after a reset, from committed text only. Read were AGENTS, the README, the overview, the register, [W18](../periodic-bank.md) items 1 to 7, [W11](../hopping.md) items 1 to 3, [W19](../fermi-bank.md), [W22](../fermi-routing.md) with [its review](fermi-routing.md), and this study. No scratch file, no `archive/` and no delegation were used. The reading was not blind. This reader is a different model from Sonnet, the writer of Theorems 1 to 3, §4 and §5. It is the same model that added Proposition 4 and §7 in an earlier pass, so for those parts this is a self-check and not a second reading.*

### Verdict

| Claim | Verdict |
|---|---|
| Theorem 1, two branches with Hardy signs | **Accepted** under H1–H4. |
| Theorem 2, $W\mathfrak K(I)=L^2(I;\mathbb C^2)$ | **Accepted.** |
| Theorem 3 items 1 to 4 | **Accepted.** Item 3 is a statement in the abstract inductive limit, item 4 its weak closure in the even Fock space. |
| §4, arc algebras, seam signs and W18 with the fermion lift | **Accepted** on the summand of the punctures $1$ and $f$, given W11 item 2 and the strict skeletal model. |
| §5, two-branch example of H1–H3 | **Accepted.** It says nothing about H4. |
| Proposition 4 items 1 to 3 and §7 | **Proposed.** Self-checked with no error found. They need a reader of another model. |
| Proposition 4 item 4 | **New in this pass**, proposed, no second reader. |

### Checked step by step

- *Windows.* Since $4\mid n$, $\pm\pi/2$ is a whole multiple of $2\pi/n$ and of $\pi/n$, so $q$ and $q/2$ stay on the mode lattices and $\Phi_{2n}S^0_n=\Phi_n$ keeps the label $j$. The Hardy sign follows from $\cos(\varepsilon\pi/2+q)=-\varepsilon\sin q$.
- *Perturbation.* The Cauchy step $\|W^0_{t+1}S_{t+1\leftarrow s}v-W^0_tS_{t\leftarrow s}v\|\le\delta_{n_t}\|v\|$, surjectivity by $\Delta_t\to0$, and $\|W_t^*\Pi W_t-p_{n_t}\|\le2\Delta_t$ compressed by an isometry.
- *Interval observables.* The collar step $S_{n_s}E_s(I)\subset E_{s+1}(I)$ uses $\tau_s-\tau_{s+1}=(3+r_{n_s})/(2n_s)$. The inclusion in $L^2(I)$ uses a compact $C\subset I$ that holds every later support, and test functions vanishing near $C$ pair to zero at every finite stage. Density uses sampled vectors, which enter $E_t(I)$ once $\tau_t$ is below the distance from the support to $\partial I$. **Equality with $L^2(I)$ holds for the closed union over $s$.** A single stage gives only $L^2(C)$ for a compact $C\subset I$, and without collars a finite arc lands only in a slightly larger arc. Arcs through the seam change neither side.
- *C\* versus von Neumann.* Theorem 3 item 3 is the norm closure in the abstract inductive limit C\*-algebra. Its image under $\pi|_{\mathcal H_+}$ is norm closed, being a $*$-homomorphic image of a C\*-algebra, so the represented C\*-algebra needs no further closure. Faithfulness of $\pi|_{\mathcal H_+}$ on $\mathrm{CAR}_+(\mathcal E)$ is not needed and is not claimed. Item 4 is the weak closure, and the reduction $x\mapsto xe$ by the parity projection $e\in\mathcal A'$ gives $(\mathcal A'')e$.
- *Weak limit state.* Pullback of a gauge-invariant quasi-free state is quasi-free with covariance $S^*pS$, and the normal-ordered monomials span each finite algebra. The convergence is pointwise on each finite algebra, and no limit state at a finite stage of the limit algebra is asserted.
- *Signs at the punctures.* For $z=(g^a,\chi)$ and a word of $p\equiv a$ letters, W11 item 2 gives $\gamma=(-1)^{p-1}\lambda$ with $\lambda=\chi$ in the strict skeletal model with $R_g=\bar R_g=1$. So $\gamma=-1$ at $1=(1,+)$ and at $f=(g,-)$, and $\gamma=+1$ at $e$ and $m$. Because $\chi=\pm1$, the half-braiding and its inverse agree and the mirror convention that W18 leaves open does not matter here.
- *Graded signs.* An even arc element commutes past letters outside the arc with no sign, by moving the right-hand letters through an even number of exchanges. Gathering a detail $g$ past a retained $g$ with $\chi=-1$ is the exterior reordering sign, so $\iota=\alpha_P$ on $\mathrm{CAR}_+(\mathfrak h_n)$. This uses W18 item 2 in the form that fine sector $z$ sees exactly the coarse $w$ with $z\subset w\otimes E$, and $1\otimes E$, $f\otimes E$ contain only $1$ and $f$. So the summand at $1$ and $f$ is mapped into itself and the restriction is well defined.
- *Gates and seam.* $F_X$ has anti-Hermitian generator squaring to $-1$ on the span of the empty and filled pair and sends $\Omega$ to $c^*_{8X+4}c^*_{8X+5}\Omega$. An even unitary $\Gamma(u)$ of an arc unitary $u$ commutes with all $a^\#$ outside the arc and so lies in $\mathrm{CAR}_+$ of the arc. Seam arcs follow by conjugation with $U=\Lambda(s_{-1})$ on both $K_1$ and $K_f$.
- *Two-branch example.* $h_\pm$ land in $F_{2n}$ because $\pi/4$ is a multiple of $\pi/n$, the images are disjoint, both branches keep the sign of $\cos$, and on $c\ne0$ the ratio $d(h_+k)/d(k)$ is at most $(5\pi/8)/(2\cdot3\pi/8)=5/6$.
- *Vector limit and GNS.* Phases chosen one step at a time, consistency of $\pi_\infty$ in $u$ from $\alpha_n(A)V_n=V_nA$, the vector state equal to the limit state with phases cancelling, and uniqueness of GNS triples.

### W22 to W23

The corollary of §7 is valid as stated. From W22 it uses items 1, 2(a), 2(b) and 4, and the cell unitaries $C_X$ named in the proof of item 5. The Bloch prefactors $L^{-1/2}$ and the phases agree, so a coarse plane wave $\psi^n_k$ becomes the fibre $\hat\varphi_a$ and a fine one $\hat\psi_b$ with no extra phase. H1 with $w=3\pi/8$ is item 2(a), H2 is item 2(b), (R) is item 1 with $C_n$, H3 follows from (R) and unitarity, and H4 holds with $2m+1$ layers, $\delta_n=C_k\lceil n^\beta\rceil^{-k}$ and $r_n<32m\lceil n^\beta\rceil+4$. With $k\beta>1/2$ Proposition 4 applies, and $V_n$ is $\Gamma(G_n)J$ of W22 item 7(d). W22 is registered as reviewed, with W19 items 1, 2 and Lemma F as inputs. The arc-algebra reading of $G_n$ through the seam uses §4 here, not W19 item 5(b), which still lacks a second reader.

### Repairs and additions in this pass

1. *Stale status.* §6 and §7 called W22 proposed. They now record its reviewed status and its inputs.
2. *C\* statement.* The summary and Theorem 3 now say that item 3 lives in the abstract limit and that its image in the even Fock space is already norm closed.
3. *H3 from (R).* §4 asserted it. A one-line reason is now given.
4. *Cyclicity.* The open question whether the cyclic subspace of $\Omega_\infty$ is the whole even part is closed by Proposition 4 item 4. Rank-one operators $|\xi\rangle\langle c_t\Omega_{n_t}|$ lie in the finite algebras with norm $\|\xi\|$, so the vector estimate of item 1 approximates every $V_{\infty\leftarrow t}\xi$ to within $\|\xi\|\varepsilon'_t$. Hence $\pi_\infty$ is the Fock representation of $\omega_\Pi$ and $\mathcal H_\infty^+\cong\mathcal H_+$. The proof uses only H1–H4, (R) and the summability of $\sqrt n\,\delta_n$, not W22 items 6 or 7.
5. *Header and open list* now say which parts have which readers.

### Limits

Everything is conditional on H1–H4, and for vectors on (R) and $\sum\sqrt{n}\,\delta_n<\infty$. Free hopping only, the punctures $1$ and $f$ only, one doubling sequence. No dynamics, rotation, Möbius covariance, duality, factor type or central charge. The bend $\lambda=\chi$ for $f$ rests on W11 and the strict skeletal model and was not recomputed from A1. No numerics were run in this reading.

### Recommendation

Theorems 1 to 3, §4 and §5 may be registered as reviewed under H1–H4. Proposition 4 and §7 should stay proposed until a model other than Opus reads them. The register row should list W22 among the dependencies of §7.

## Third reading, Sonnet 5.5, 15 December 2026

*Scope was Proposition 4 (items 1 to 4) and §7 of [the study](../fermi-net.md), the two parts that had only Opus readers. This reader is a different model from the author of both. It is the model that wrote Theorems 1 to 3, §4 and §5, and it read those only as far as Proposition 4 uses them. The reading was not blind, since it followed the second reading above. Read were AGENTS, the README, the overview, the register, [W22](../fermi-routing.md) with [its review](fermi-routing.md), [W25](../fermi-limit.md) and [W24](../dirac-net.md) for cross-references, and this study. Nothing in `archive/` was used, nothing was staged or committed and nothing was delegated.*

### Verdict

| Claim | Verdict |
|---|---|
| §7, W22 gives H1 to H4 and (R) | **Accepted.** Each hypothesis was matched to the stated W22 item and to W22's own conventions. |
| Proposition 4 item 1, the vector limit | **Accepted**, after the one-line estimate was written out. |
| Proposition 4 item 2, the representation and the limit state | **Accepted.** |
| Proposition 4 item 3, the GNS identification of arc algebras | **Accepted.** |
| Proposition 4 item 4, cyclicity and equivalence with the Fock representation | **Accepted.** |
| $V_n$ of §4 equals $\Gamma(G_N)J$ of W22 item 7(d) | **Accepted**, with the equality exact for the stated $C_X$ and otherwise up to a constant phase. |

I find no error. By AGENTS, Proposition 4 and §7 have now been read by a model other than their writer. The register row is not mine to change. I recommend that the coordinator regard the whole study as reviewed under the hypotheses stated, with §7 conditional on W22 items 1, 2(a), 2(b), 4 and 5 and their W19 inputs.

### Checked against W22

- *Plane waves and prefactors.* A coarse plane wave of $\mathfrak h_N$ is $L^{-1/2}\sum_Xe^{i\theta X}\otimes\hat\varphi_a$ with $\hat\varphi_a=\frac12(e^{ik_ar})$, and a fine one is the same with $\hat\psi_b=8^{-1/2}(e^{i\kappa_b\rho})$. The embedding $P$ puts $\hat\varphi_a$ on the slots $0$ to $3$. So $QP\psi^N_k$ is a combination of fine plane waves with coefficients $\langle\hat\psi_b,\hat Q\hat\varphi_a\rangle$, with no extra phase or norm, which is what the proof of the Corollary says.
- *H1.* Since $4\mid n$, both $\pi/2$ and $q=2\pi j/n$ lie on the mode lattices of $n$ and of $2n$, and $q/2$ lies on that of $2n$. So the image mode of item 2(a) carries the same $j$ and the labels of $\mathcal E$ agree. For $|q|<3\pi/8$ the nearest Fermi point of $\varepsilon\pi/2+q$ is $\varepsilon\pi/2$, so $d(k)<3\pi/8$ and $|q|<3\pi/8$ say the same thing.
- *H2.* Item 2(b) is stated for every $k$ and gives the factor $5/6$.
- *(R) and H3.* Item 1 and $C_X$ give (R). H3 then follows. $U^0_n$ is unitary, $P(1-p_n)\mathfrak h_n$ is orthogonal to $Pp_n\mathfrak h_n$ and to the detail sites, so its image is orthogonal to the fine sea. The dimensions match, $n/2+n/2=n$.
- *H4.* A layer of arcs of fewer than $2\ell$ cells moves a site by fewer than $16\ell$ fine sites. Then $2m$ layers and $C_n$ give $r_n<32m\ell+3$, and the stated bound $32m\ell+4$ is safe. Every arc is proper since $2\ell-1<L$. The sums $\sum n_s^{-k\beta}$, $\sum n_s^{\beta-1}$ and, for $k\beta>1/2$, $\sum n_s^{1/2-k\beta}$ converge along doublings.
- *The vector estimate.* $\|(G-U)\pi_0G^*\|_{\rm HS}\le\delta\sqrt n$ and likewise for the other term, so the projections differ by at most $2\sqrt n\,\delta$ in Hilbert–Schmidt norm. The Slater overlap is $\prod\cos\vartheta_i$. The inequality $2-2\prod\cos\vartheta_i\le\|\pi-\pi'\|_{\rm HS}^2$ follows from $1-\prod x_i\le\sum(1-x_i)$ and $1-\cos\vartheta\le\sin^2\vartheta$. The study had said only that principal angles give the bound. The chain is now written out in §4.
- *Gates.* $F_X=\exp\frac\pi2(c^*_{8X+4}c^*_{8X+5}-c_{8X+5}c_{8X+4})$ has generator $T$ with $T^2=-1$ on the span of the empty and filled pair, so $F_X$ sends $|0\rangle$ to $c^*c^*|0\rangle$ with no phase. It is even and acts on detail sites only, so it commutes with every $a^\#(Pu)$. This gives $\alpha_n(A)V_n=V_nA$ on the full algebra, odd elements included.
- *Item 2.* Consistency in $u$ follows from $\alpha_{u+1\leftarrow s}(B)V_u=V_u\alpha_{u\leftarrow s}(B)$, which is the intertwining applied once. The norm bound and the extension to the inductive limit are as stated.
- *Item 4.* $\Omega_n$ is even because $n/2$ is even. The rank-one operator $|\xi\rangle\langle c_t\Omega_{n_t}|$ is even for even $\xi$ and has norm $\|\xi\|$. The approximation error $\|\xi\|\varepsilon'_t$ tends to zero for fixed $\xi$ at a fixed early stage, since $V_{t\leftarrow t_0}$ is isometric. The even ranges have dense union in $\mathcal H_\infty^+$.

### Numerical diagnostics, not proofs

A scratch script in the session directory, not in the repository, used the reference routines of `scripts/fermi_bank.py` read-only. For $L=2,4,8,16,32$, so $n=8$ to $128$, with the W22 symbol and $C_{\rm det}$, taking $U^0=QC_{\rm det}$ and $S^0=U^0P$.

| Check | Outcome |
|---|---|
| $U^0$ unitary | defect at most $10^{-13}$ |
| H1, $d(k)<3\pi/8$ gives one fine plane wave at $k_F+(k-k_F)/2$ with coefficient $1$ | held for every mode, to $10^{-8}$ |
| H2, largest ratio $d(\kappa)/d(k)$ | $0.50$, $0.64$, $0.73$, $0.78$, $0.81$, below $5/6$ |
| H3, weight moved between occupied and vacant | none above $10^{-9}$ |
| (R), $U^0(Pp_n\mathfrak h_n\oplus\mathfrak d_n)$ against the fine sea | in the sea to $10^{-13}$, rank $n$ |
| Slater estimate $\min_c\|\Omega-c\Omega'\|\le2\sqrt n\,\delta$ | 2000 random unitaries with $n\le5$ and $\delta$ from $10^{-3}$ to $1$, largest ratio of left to right side $0.50$ |

These test the stated hypotheses on one family of sizes. They do not test H4 for the circuit, which rests on W22 item 4, nor any category.

### Changes made in this pass

1. *Notation.* (R) now reads $Pp_n\mathfrak h_n\oplus\mathfrak d_n$, since $p_n\mathfrak h_n$ alone lives on the coarse ring.
2. *Vector estimate.* §4 now carries the Hilbert–Schmidt and principal-angle chain.
3. *Exactness of $V_n=\Gamma(G_N)J$.* §7 says when the equality is exact and that otherwise a unimodular constant appears, which the phases $c_s$ absorb.
4. *Status and cross-references.* The header and §7 record this reading. §6 and the open list now say that W25 treats real time and rotation from W22 and this study, and that W24 reads the result as a net. Nothing here uses either, and the references say the same. Proposition 4 notes that W25 Lemma A gives item 4 a second proof, without depending on it.

### Norm evolution and the dependency order

W23 covers the interval net and the vector limit from W22. [W25](../fermi-limit.md) takes the vector and net statements of W23 and W22 as input and proves the strong convergence of real time and rotation, with norm convergence of evolved finite-level observables inside the inductive limit. [W24](../dirac-net.md) §2 uses W25 to identify its net, and W25 now points to W24 only for the reading of its data. The chain W22, W23, W25, W24 has no back edge. The W25 summary says that its tower lemma gives a second proof of the irreducibility behind W23 Proposition 4 item 4, which agrees with this reading.

### Limits

Everything is conditional on H1 to H4, on (R) and on $\sum\sqrt{n_s}\,\delta_{n_s}<\infty$, and §7 on W22 items 1, 2(a), 2(b), 4 and 5 with their W19 inputs. W19 remains proposed. Free hopping only, the punctures $1$ and $f$ only and one doubling sequence. No dynamics, duality, factor type or central charge. The bend $\lambda=\chi$ and the strict skeletal model were not recomputed. W22 item 4 and Lemma F were taken from the W22 review and not rederived. The constant $m$ was not computed. No external source was needed, and none was consulted.
