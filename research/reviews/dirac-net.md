# Source-check log and reading brief for `research/dirac-net.md`

*14 December 2026. Opus 5.5, the author of the note. This is a log of what was read and a brief for the independent reader. It is not a review by a different model, so nothing here upgrades the status of W24, which stays proposed.*

## Verdict

| Label | Status |
|---|---|
| W24 | **Proposed.** Awaiting a reader from a different model. |

## Sources read

Each PDF was downloaded from arXiv and converted with `pdftotext -layout`. The decorations lost in conversion on Kawahigashi–Longo p. 6 were read from a rendered image of the page. In every source below the PDF page equals the printed page.

| Source | Version | What was read | Result |
|---|---|---|---|
| [Ten] Tener, *Geometric realization of algebraic conformal field theories*, [arXiv:1611.01176](https://arxiv.org/pdf/1611.01176v2) | v2, 2 Apr 2019 | p. 8, Hardy projection, $\mathrm{Diff}^{NS}_+$, $u_{NS}$, eq. (2.4), the $L_0$ eigenbasis. p. 17, Example 2.22 and Prop. 2.23, $c=1$. p. 19, Prop. 2.26, Virasoro integrates to $U_{NS}$. pp. 20–21, Def. 2.27, Thm 2.28, Thm 2.29, the graded tensor product and Example 2.31 | As quoted in S1–S3. Example 2.31 asserts the net axioms for $M(I)=\{a(f),a(f)^*\mid\mathrm{supp}\,f\subset I\}''$ and calls the check straightforward. |
| [CGH] Carpi, Gaudio, Hillier, [arXiv:2304.14263](https://arxiv.org/pdf/2304.14263v3) | v3, 18 Oct 2026 | p. 33–34, the test space $C^\infty_\chi(S^1)$ with $\chi(e^{ix})=e^{ix/2}$. p. 36, eq. (53) and Def. 4.15. pp. 66–67, Examples 7.1, 7.2 and Remark 7.4 | The complex free fermion net $F^2$ is an irreducible graded-local conformal net with $c=1$. Odd fields are smeared with antiperiodic test functions, which is the NS structure. The Segal and vertex-algebra nets coincide. |
| [CKL] Carpi, Kawahigashi, Longo, [arXiv:0705.3609](https://arxiv.org/pdf/0705.3609v2) | v2, 3 Mar 2008 | pp. 5–9, axioms of Möbius covariant and conformal Fermi nets, Reeh–Schlieder, twisted Haag duality, Prop. 8, Lemma 10. p. 13, graded tensor product | Graded locality, $U(2\pi)=\Gamma$, the Bose subnet is local, and the Bose part of $A_1\hat\otimes A_2$ is $A_{1b}\otimes A_{2b}+\Gamma_1A_{1f}\otimes A_{2f}$. |
| [KL] Kawahigashi, Longo, [arXiv:math-ph/0304022](https://arxiv.org/pdf/math-ph/0304022v1) | v1, 14 Apr 2003 | pp. 6–8, axioms on $M$ with $\widetilde{PSL}(2,\mathbb R)^{2}$, Prop. 2.1, Einstein cylinder, Prop. 2.2, definition of a local conformal net via $\mathrm{Conf}(E)$ | The group is the universal cover pair. Prop. 2.1 gives factoring through spatial $2\pi$ rotation. Haag duality on $E$ is Prop. 2.2(ii). |
| [Was] Wassermann, [arXiv:math/9806031](https://arxiv.org/pdf/math/9806031) | v1, 7 Jun 1998 | pp. 9–11, Fock representation $\pi_P$, Segal's criterion, the spin-$\frac12$ action of $SU(1,1)$ commuting with the Hardy projection. p. 13, rotation energies. p. 21, §15 theorem | Cross-check only. Wassermann's rotation $R_\theta$ on p. 13 has integer energies and a degenerate ground space $\Lambda(V)$. The NS weights come from the $SU(1,1)$ action of p. 11, as in Tener's eq. (2.4). His p. 10 and p. 13 creation conventions look opposite to each other. The note therefore takes all conventions from Tener. |

## Not checked

- Tener 2017, *Construction of the unitary free fermion Segal CFT*, [arXiv:1608.02095](https://arxiv.org/abs/1608.02095), §2.1, cited by Tener for $u_{NS}\in U_{\rm res}$ and the continuity of $U_{NS}$. Not opened.
- Brunetti–Guido–Longo, behind KL Prop. 2.2(ii). Not opened.
- A source stating that $\mathrm{Conf}(E)$ is $\mathrm{Diff}^{(\infty)}(S^1)^2$ modulo $\delta$. Not found.
- The conventions of W23. The note assumes them as listed in its §1.

## Brief for the reader

Please try to break the following.

1. **Signs in item 1.** The energy of $\psi_\sigma(e_k)\Omega_\sigma$ is $-s_\sigma k$ under $\mathrm{Ad}\,e^{itH}$ as Heisenberg evolution. Check $W_\sigma f^\sigma_t=u_{NS}(e^{-it/2},r_t)W_\sigma f$ against Tener's convention $u_{NS}(\psi,\gamma)f=\psi\cdot(f\circ\gamma^{-1})$ and eq. (2.4). Check that $a(z^n)\Omega\ne0$ iff $n<0$ in Tener's basis.
2. **Which branch is reflected.** The note reflects the right-movers, $\psi_R(t,x)=\psi_R(0,x-t)$, because their time-$s$ algebra over $I$ is the time-zero algebra over $I-s$.
3. **Graded product.** The note assumes the W23 branches anticommute. If W23 tensors them so that they commute, item 3 needs a separate Klein-transformation check, since the odd–odd generators change by $\Gamma$ on one summand of $H_0$ and no diagonal unitary repairs that.
4. **Locality on the cylinder.** The note proves commutation for chirally disjoint double cones. Check the lemma that spacelike separation on $E$ implies disjoint arcs, including deck translates.
5. **Descent.** Check that the image of $\tilde r_{2\pi}$ in $\mathrm{Diff}^{NS}_+$ is $(-1,\mathrm{id})$ and that $U(\rho_R)=\Gamma\otimes1$ is not scalar on $H_0$.
6. **Irreducibility.** Check the pairing of generators into single double cones in the proof.
7. **Positive translations.** Check the $\mathfrak{sl}(2,\mathbb R)$ identities in the Lemma and that the Gårding domain is a core for $P$.

---

# Independent review

*15 December 2026. Fable 5.2, a different model from the author. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), [the overview](../../notes/overview.md), the register rows, and the full text of [W22](../fermi-routing.md), [W23](../fermi-net.md) and W24. W22 and W23 were not edited. Nothing in `archive/` was used. Nothing was staged or committed.*

## Verdict

| Claim | Verdict |
|---|---|
| W24 items 1 to 5 | **Correct** as written. Signs, supports, covers and the descent were rederived. |
| W24 item 6, conformal net in the sense of Kawahigashi–Longo | **Correct after repair.** The identification of $\mathrm{Conf}(E)$ and the sign of the lift that fixes a double cone were missing. Lemma C supplies both. |
| Haag duality on $E$ | **Correct, with a new proof.** The draft cited Kawahigashi–Longo Prop. 2.2(ii) unread. Item 7 now proves it from the twisted duality theorem for the CAR algebra. |
| §1 as "output of W23" | **Wrong attribution, repaired.** W23 has no dynamics and W22 has no observables. The new §2 gives the dictionary and takes the bridge from W23 Proposition 4 item 4 and [W25](../fermi-limit.md), which appeared while this review was written and which I confirm below by another route. |
| Lattice-to-net | **Partly.** See the scope below. |

I regard items 1 to 6 as reviewed by a different model. Lemma C and items 7 and 8 are mine and have had no second reader, so they stay proposed. The register is not mine to change.

## Sources I read myself

| Source | Read | Finding |
|---|---|---|
| [Tener, arXiv:1611.01176v2](https://arxiv.org/pdf/1611.01176v2#page=7), pp. 7–8 | $\pi_p$, the vacuum conditions, Prop. 2.2 and eq. (2.2), $\mathrm{Diff}^{NS}_+$ with the complex derivative, eq. (2.4), the $L_0$ eigenbasis | $a(f)$ is linear, $a(f)\Omega=0$ for $f$ in the Hardy space, so $a(z^n)\Omega\ne0$ iff $n<0$. The draft's signs are right. |
| [same](https://arxiv.org/pdf/1611.01176v2#page=17), pp. 17, 19–21 | Example 2.22, Prop. 2.23, Prop. 2.26, Def. 2.27, Thm 2.28, the graded tensor product, Example 2.31 | $c=1$ and $U=U_{NS}$ as quoted. Localisation in Def. 2.27 requires $\psi\equiv1$, not only $\gamma=\mathrm{id}$. |
| [Tener, arXiv:1608.02095](https://arxiv.org/pdf/1608.02095#page=10), p. 10 | Prop. 2.16, Cor. 2.17 | $u_{NS}$ lands in $U_{\rm res}$ continuously, $U_{NS}$ is strongly continuous and even. The inclusion itself is cited from Segal 1981, Prop. 5.3. |
| [Kawahigashi–Longo, arXiv:math-ph/0304022](https://arxiv.org/pdf/math-ph/0304022v1#page=6), pp. 6–8 | Axioms, Prop. 2.1, Prop. 2.2, $\mathrm{Conf}(E)$, definition of a local conformal net | As quoted. P. 8 shows every element of $\mathrm{Conf}(E)$ is a product of an element of $\mathrm{Diff}(\mathbb R)^2$, a rotation and a time translation. The triviality condition is for $\mathrm{Diff}(\mathbb R)^2$ only. |
| [Carpi–Kawahigashi–Longo, arXiv:0705.3609v2](https://arxiv.org/pdf/0705.3609v2#page=13), pp. 8, 13 | Prop. 8, §2.6 | $U(2\pi)=\Gamma$ and the Bose part of the graded product as quoted. |
| [Baumgärtel–Jurke–Lledó, arXiv:math-ph/0204029](https://arxiv.org/pdf/math-ph/0204029#page=27), abstract, §2.2, Thm 5.8, Thm 7.1 | Statements only | Twisted duality holds for any basis projection and any closed invariant subspace. I did not check its proof. |

## Attempts to break it

- *Occupied Hardy signs.* W23's determinant formula makes $\Pi$ the filled projection with $a^*$ linear. Filled is $\varepsilon j<0$. The branch at $+\frac\pi2$ has positive velocity. So the right-mover creates on $k>0$, which is $Q_R=Q_+$, and $W_R$ sends $k>0$ to $z^n$ with $n\le-1$, where Tener's $a$ creates. The four conventions agree. The alternative $\psi(f)=a(\bar f)$ gives the same $Q_\sigma$.
- *Complex smearing.* $W_\sigma$ is linear, well defined on antiperiodic functions without a branch cut, and Tener's $a$ is linear. No conjugation enters. Algebras contain adjoints, so real and complex test functions give the same algebras.
- *Which arc at which time.* $\mathrm{Ad}\,e^{isH}$ of a right-mover in $I$ is the time-zero operator in $I-s$, and $W_R$ sends it to $e^{is}\exp(-iI)$, which is $a_R=s-x$. Consistent.
- *GNS space against the dynamical limit.* This was the real gap. W23 left open whether the cyclic subspace is the whole even limit space, and W22 and W23 use different towers. I closed both before seeing the concurrent texts, as set out under the bridge below. W23 Proposition 4 item 4 now has the same rank one argument, and W25 Lemma A gives irreducibility of the limit, which is stronger. I read W25 Lemma A, Proposition B and Theorem C items 1 to 3 line by line and found no error. Its dictionary in §3 equals mine.
- *Mixed odd–odd operators and the seam.* Each $\psi_\sigma(f)$ is defined for a whole antiperiodic $f$, so a product $\psi_R\psi_L$ through the seam carries no extra sign. On $A(O)$ the two lifts of a diffeomorphism fixing $O$ differ by $\mathrm{Ad}(\Gamma\otimes1)$, which is $-1$ on mixed operators. Lemma C shows the lift used by Kawahigashi–Longo has $\psi=+1$. Had it been the other, item 6 would fail on exactly the mixed part.
- *Cover.* $\rho_R^2=\rho_L\rho_R\delta^{-1}$, so the kernel generated by $\delta$ and the $2\pi$ time translation gives exactly $(\mathrm{M\ddot ob}^{(2)}\times\mathrm{M\ddot ob}^{(2)})/\langle(-1,-1)\rangle$. $U(\rho_R)=\Gamma\otimes1$ is not scalar. Correct.
- *Locality.* Chirally disjoint implies commuting, also at timelike separation. Spacelike implies chirally disjoint on $E$, deck translates included. Correct.
- *Duality.* I tried to refute $A(O)'=A(O')$ through the even restriction, where an extra commutant could appear. The compression by the even projection kills the odd part of $C(O')\vee\{Z\}''$ and nothing else.
- *General double cones.* A double cone with chiral intervals of different lengths is not a time translate of an arc cone. The draft was silent and W25 §3 leaves it open, for want of same-branch pairs with distant supports. Item 8 produces such a pair from two mixed pairs that share one short test function on the other branch, so these algebras are generated by time-slice cones inside them.
- *Central charge.* Tener's Prop. 2.26 identifies $U_{NS}$ with the integrated Virasoro representation of a $c=1$ vertex superalgebra with no further hypothesis. The value $1$ rests on Kac §5.1, unread.

## Tests

By hand, the mode table of item 1 for both branches, the support maps, the lift formula $\psi=\phi'^{1/2}e^{i(\phi-a)/2}$ on rotations, and the commutant reduction of item 7. A scratch script on four modes confirmed the commutant dimension $8$ on the even subspace, the pair identity of item 8 with zero error and the action of $\Gamma\otimes1$. It does not test any analytic input. The repository test suite, 181 tests, passed. It contains no test of this study.

## The bridge by another route

This is an independent derivation of what W23 Proposition 4 item 4 and W25 Theorem C items 1 and 3 state. Notation is that of W22 and W23, with $\hat W_j$ for the Fock isometries of W22 item 7(d) and $\Theta$ for the identification they define between the circuit and exact limit spaces.

- *Cyclicity.* For an even $\xi$ at stage $s$ and $t\ge s$ the operator $X_t=|V_{t\leftarrow s}\xi\rangle\langle c_t\Omega_{n_t}|$ is even of norm $\|\xi\|$, and $\pi_\infty(\alpha_{\infty\leftarrow t}X_t)\Omega_\infty$ differs from $V_{\infty\leftarrow s}\xi$ by at most $\|\xi\|\,\|\Omega_\infty-V_{\infty\leftarrow t}c_t\Omega_{n_t}\|\to0$.
- *Exact tower.* Define $u^0V^Q_{\infty\leftarrow j}A\Omega_{N_j}=\pi(\alpha^0_{\infty\leftarrow j}A)\Omega$ for even $A$, with $\alpha^0_{\infty\leftarrow j}(a(f))=a(W^0_jf)$. It is a unitary onto $\mathcal H_+$ because $p_n=W^{0*}_j\Pi W^0_j$ exactly and $V^Q_j\Omega_j=\Omega_{j+1}$. A stable word has its modes in the window, where $W^0_j$ sends the mode $\varepsilon\frac\pi2+\frac{2\pi m}n$ to $e_{\varepsilon,m}$. So $u^0e_\lambda$ is a Fock word of energy $\sum\mu=E(\lambda)$, and $u^0K_\infty u^{0*}=(H_R+H_L)|_{H_0}$ since the $e_\lambda$ form a basis.
- *Circuit tower.* For even $A$ one finds $u^0\Theta V_{\infty\leftarrow j}A\xi=\pi(\alpha_{\infty\leftarrow j}A)u^0\Theta V_{\infty\leftarrow j}\xi$, using $\|W^0_kS_{k\leftarrow j}-W_j\|\le\Delta_k$ in the limit over $k$. So $u^0\Theta$ and the unitary $u$ of W23 Proposition 4 both intertwine $\pi_\infty$ on the even algebra with its irreducible representation on $\mathcal H_+$. By Schur they differ by a phase, and $u\Theta^{-1}K_\infty\Theta u^*=(H_R+H_L)|_{H_0}$. A phase at each stage between W23's $V_n$ and $\Gamma(G_N)J$ of W22 changes nothing.

W25 reaches the same generator without W22 items 6 and 7. The two derivations agree.

## Synthesis of W22, W23 and W24

**What the chain proves, if W22, W23, W25 and the lemmas of W19, W18 and W11 they cite hold.** Take $\mathrm{Vec}_{\mathbb Z_2}$ with $Y=1\oplus g$, the fermion lift with sign half-braiding, the punctures $1$ and $f$, and rings $n_s=2^sn_0$ with $4\mid n_0$ and $n_0$ large enough for circuits of width $n^\beta$. The embeddings are the empty insertion of W18, a filled pair in each new cell and a circuit of boundedly many layers of arc unitaries. Then

1. the even algebras have inductive limit $\mathrm{CAR}_+(L^2(S^1;\mathbb C^2))$, the collared arc algebras close to $\mathrm{CAR}_+(L^2(I;\mathbb C^2))$, the hopping ground states converge weak\* and the ground vectors converge in the Hilbert limit, whose even part is the GNS space (W23 Theorems 1 to 3 and Proposition 4),
2. the rescaled hopping evolutions converge strongly, and the limit is $e^{i\tau(L_0\otimes1+1\otimes L_0)}$ under the same identification, and shifts by multiples of four sites converge to rotations (W22 item 7, W25 Theorem C),
3. the limit triple of time-zero arc net, vacuum and time evolution is unitarily equivalent to that of the even Dirac net $A$ (W24 items 1 and 3),
4. $A$ is a Haag dual local conformal net on $E$ in the sense of Kawahigashi–Longo with $c=(1,1)$, covariant under $(\mathrm{M\ddot ob}^{(2)}\times\mathrm{M\ddot ob}^{(2)})/\langle(-1,-1)\rangle$, and each $A(O)$ is generated by time translates of time-zero arc algebras (W24 items 2 and 5 to 8).

**Convergence against comparator.** Points 1 and 2 are convergence statements about the lattice. Point 3 is an identification. Point 4 is a property of a net built by hand from Tener's free fermion. The lattice produces time translations and, by W25, rotations through shifts by multiples of four sites. It does not produce boosts, Möbius or diffeomorphism symmetry or Virasoro generators. Double cones not based on a time slice are reached only by generation. So the accurate sentence is that the scaling limit of the time-zero net with its vacuum, dynamics and rotations is that of the even Dirac net, which is known to be conformal. It is not that conformal symmetry emerges from the lattice.

**Gaps and conditions.**

- W23 and W25 are proposed and W22 rests on W19 lemmas. I checked their conventions and the steps the bridge uses, namely W22 items 5 to 7, W23 Theorem 1, Theorem 3 and Proposition 4, and W25 as said above. I did not audit W22 items 1 to 4, Lemma E, the W19 lemmas, W23 Theorem 2, W25 Theorem C item 4 or the categorical reading in W23 §4 beyond reading them.
- "Every doubling of $4\mid N$" holds for the exact tower. The local circuit tower needs $n_0$ above a threshold that depends on $\beta$.
- State convergence has no rate. Dynamics converge strongly, not in norm.
- The periodic punctures $e$ and $m$, sectors, the split property and strong additivity are untouched.

## Not checked

Segal 1981, Prop. 5.3. Kac, §5.1. The proof of the twisted duality theorem. Brunetti–Guido–Longo, now unused. Carpi–Gaudio–Hillier, which the author read and I did not. Wassermann. The numerics recorded in W22 and W23.

---

# Third reading, Sonnet 5.5, 15 December 2026

*Scope was what Fable 5.2 added to [W24](../dirac-net.md), namely §2, Lemma C and items 7 and 8, with the parts of items 5 and 6 that depend on them. W24 contains no Proposition B. The statement of that name is W25 Proposition B, and I read it, with W25 Lemma A and Theorem C items 1 to 3, only as far as §2 uses them. W25 has its own [review](fermi-limit.md). This reader is a different model from the author of items 1 to 6 and from the second reader who added the new parts. The reading was not blind. Read were AGENTS, the README, the overview, the register, [W22](../fermi-routing.md), [W23](../fermi-net.md) with [its review](fermi-net.md), [W25](../fermi-limit.md) in its present form, W24 and the review above. Nothing in `archive/` was used, nothing was staged or committed and nothing was delegated.*

## Verdict

| Claim | Verdict |
|---|---|
| §2 dictionary and bridge, on the conventions of W22, W23 and W25 | **Accepted**, conditional on W22, W23 and W25 as they stand. |
| Lemma C, conformal maps of $E$ and the lift with $\psi=+1$ | **Accepted.** |
| Item 6, as modified by Lemma C | **Accepted.** One sentence was added to make the choice of lift explicit. |
| Item 7, Haag duality on $E$ | **Accepted**, with the twisted duality theorem S6 taken as stated. |
| Item 8, generation by time slices | **Accepted.** |
| Identity of $\mathrm{Conf}(E)$ with $\mathrm{Diff}^{(\infty)}(S^1)^2/\langle\delta\rangle$ | **Accepted** as the group of Lemma C. It agrees with the generation statement of S5. |

I find no error. By AGENTS, §2, Lemma C and items 7 and 8 have now been read by a model other than their writer. The register row is not mine to change. The chain from the lattice to a net on $E$ remains conditional on W22, W23 and W25 and on the sources S1 to S6, and the lattice supplies the time-zero algebras, the vacuum, real time and rotations by multiples of four sites only.

## Checked against the conventions of W22

- *Sign of the dynamics.* In W22 the rescaled energy is $K_n=\frac n{4\pi}(H_n-E_n)$ and a mode $\varepsilon\frac\pi2+q$ has $K$-value $\frac n{2\pi}\varepsilon\sin q$, since $-\cos(\varepsilon\frac\pi2+q)=\varepsilon\sin q$. The Heisenberg action of $e^{i\tau K_n}$ on $a^*(\psi)$ multiplies it by this phase, which tends to $e^{i\tau\varepsilon j}$ at $q=2\pi j/n$. W24 §1 gives $e^{-is_\sigma kt}$, so $s_R=-1$ for $\varepsilon=+1$ and $s_L=+1$ for $\varepsilon=-1$. They agree.
- *Which branch is right-moving.* The group velocity is $2\sin\kappa$, which is $+2$ at $+\frac\pi2$. The Schrödinger packet moves right on $\varepsilon=+1$. The Heisenberg field then satisfies $\psi_R(t,x)=\psi_R(0,x-t)$ and so shifts a test function to $f(\cdot+t)$, which is $f^R_t$ with $s_R=-1$.
- *Occupancy.* W22 item 6 puts particles at $\kappa=\sigma\frac\pi2+\sigma\frac{2\pi\mu}N$, so $\varepsilon j=\mu>0$. This is the vacant side of $\Pi$ in W23, and $Q_R=Q_+$, $Q_L=Q_-$ follow.
- *Arcs in time.* The right-moving test function in $I$ evolves to $I-t$ and $W_R$ sends it to $-I+t$. The left-moving one goes to $I+t$. These are the chiral arcs of $A(O_I+t)$ in W24 §4 and in W25 §3.
- *Rotation.* $T_r$ with $4\mid r$ acts as $e^{-2\pi ijr/n}$ on the same carriers with no chirality phase, so $R_\phi=e^{-i\phi L_0^R}\otimes e^{i\phi L_0^L}$ is W24's $e^{i\phi P}$ with $P=1\otimes L_0-L_0\otimes1$. The W25 section 3 table and the W24 §2 dictionary agree line by line, including after the change of W25 to angle coordinates.
- *Time scale.* §2 now says that $\tau$ is the time conjugate to $K_n$, the $t$ of W22 and W25, measured as the angle swept at unit speed.

## Sources opened by this reader

| Source | Pages | Finding |
|---|---|---|
| [Tener, arXiv:1611.01176v2](https://arxiv.org/pdf/1611.01176v2#page=7) | 7–8, 20–21 | $\pi_p(a(f))=a((pf)^*)^*+a((1-p)f)$, $a(f)\Omega=0$ for $f\in pH$ and $a(g)^*\Omega=0$ for $g\perp pH$. Prop. 2.2 and eq. (2.2), $\mathrm{Diff}^{NS}_+$ with the complex derivative, eq. (2.4) and the $L_0$ eigenbasis. Def. 2.27, with the triviality condition $\gamma|_{I'}=\mathrm{id}$ and $\psi|_{I'}\equiv1$, and Thm 2.28 items 1 to 5. All as quoted in S1 and S2. |
| [Baumgärtel–Jurke–Lledó, arXiv:math-ph/0204029](https://arxiv.org/pdf/math-ph/0204029#page=27) | 26–27 | Thm 7.1 is stated for any basis projection $P$ and any closed $\Gamma$-invariant subspace $q$ of a self-dual space, as item 7 needs. The proof was not checked. |
| [Kawahigashi–Longo, arXiv:math-ph/0304022v1](https://arxiv.org/pdf/math-ph/0304022v1#page=6) | 6–8 | Prop. 2.1, the cylinder and the map of eq. (3), $\mathrm{Diff}(\mathbb R)$ as diffeomorphisms of $S^1$ fixing $\infty$, extension by commutation with $(r_{2\pi},\mathrm{id})$, and $\mathrm{Conf}(E)$ generated by $\mathrm{Diff}(\mathbb R)^2$ and $G$. As quoted in S5, with the additions now in the text. |
| [Carpi–Kawahigashi–Longo, arXiv:0705.3609v2](https://arxiv.org/pdf/0705.3609v2#page=13) | 13 | The graded tensor product is generated by $a_1\otimes a_2$, $f_1\otimes1$ and $\Gamma_1\otimes f_2$, with Bose part $A_{1b}\otimes A_{2b}+\Gamma_1A_{1f}\otimes A_{2f}$. As quoted in S4. |

## What was rederived

- *Causal complement.* For $O=\tilde I_L\times\tilde I_R$ with $\tilde I_L=(0,\ell_L)$ and $\tilde I_R=(0,\ell_R)$, the points spacelike to every deck translate of every point of $O$ are exactly $(\ell_L,2\pi)\times(\ell_R-2\pi,0)$. This is one double cone with the complementary chiral arcs, as items 7 and the locality lemma use.
- *Lemma C.* A conformal diffeomorphism of the Lorentzian surface keeps or swaps the two null foliations. Orientation and time orientation together exclude the swap, so the lift is $(f_L,f_R)$ with both increasing. Commuting with the deck group gives $f_\sigma(a+2\pi)=f_\sigma(a)+2\pi$. The map $\phi\mapsto\phi'^{1/2}e^{i(\phi-a)/2}$ is well defined on the circle, squares to $(\gamma^{-1})'$, sends $\tilde r_t$ to $(e^{-it/2},r_t)$, and equals $-1$ on the shift by $2\pi$, which is the spin involution. So it covers $\mathrm{Diff}^{NS}_+$ with kernel the shifts by $4\pi$.
- *Item 6, choice of lift.* An element of $\mathrm{Diff}(\mathbb R)^2$ extends to $E$ by commuting with the $2\pi$ shifts. Its lift to $\mathbb R$ then fixes $\pm\pi$ and maps $(-\pi,\pi)$ onto itself. On a subarc where the circle map is the identity the lift is the identity, not a shift by $2\pi m$, so $\psi=+1$ there. The other lift in item 6 is a different element of $\mathrm{Conf}(E)$, namely the composition with the map $(t,x)\mapsto(t+\pi,x+\pi)$ of item 5.
- *Item 7.* The double commutant theorem gives $(C^\gamma)'=C'\vee\{Z\}''$ even though $Z$ need not lie in $C$. The unitary $\tilde Z$ lies in $\{Z\}''$, so conjugation by it preserves $C(O')\vee\{Z\}''$. The reduction theorem gives $(A(O))'=e\,(C(O)^\gamma)'e$ on $H_0$ because $e\in(C^\gamma)'$. The compression $T\mapsto eTe$ is weakly continuous, kills odd parts and sends $x+yZ$ to $e(x_0+y_0)e$, whose set is the weakly closed $C(O')^\gamma e$. So the image of the weak closure stays in it.
- *Item 8.* The identity $xx'\otimes1=-(x\Gamma\otimes y)(x'\Gamma\otimes y^*)-(x\Gamma\otimes y^*)(x'\Gamma\otimes y)$ follows from $\Gamma x'\Gamma=-x'$ and $yy^*+y^*y=1$. Each factor is a mixed pair with both supports short, so it lies in $A(O_I+s)$ for subintervals of equal length $\epsilon$. The solution $s=\frac{\alpha+\beta}2+\frac\epsilon2$, $c=\frac{\alpha-\beta}2$ places any two such subintervals as $\tilde I_L$ and $\tilde I_R$ of one time-slice cone. The two factors of one product may lie in different cones, which is harmless for a generated algebra. The left branch is the same with the roles exchanged.

## Changes made in this pass

1. *Header.* It records this reading, and says that items 1 to 8 use only §1 and the sources, that only §2 and the last sentence of item 8 use W22, W23 and W25, and that W25 does not use W24. It also notes that Lemma C is unrelated to Theorem C of W25.
2. *Cross-references.* The sentence of item 8 that said W25 §3 leaves unequal double cones open now says that W25 §3 points here, which matches the present W25.
3. *S5 and item 6.* The meaning of $\mathrm{Diff}(\mathbb R)$, the extension by commuting with $(r_{2\pi},\mathrm{id})$ and the choice of lift are stated, and S5 now records that $\mathrm{Conf}(E)$ is generated by $\mathrm{Diff}(\mathbb R)^2$ and $G$.
4. *§2.* The time $\tau$ is defined.
5. *Doubts.* The last bullet records what this reading did and did not check.

## Dependency order

W22 gives the bank and W23 the interval net and the vector limit from W22. W25 gives translation data, namely strong real time and rotations by multiples of four sites, from W22 and W23 only. W24 §2 uses W25 to identify its net, which is built from the sources S1 to S6 alone. The proofs of items 1 to 8 of W24 do not use §2, so W25 may cite them as pointers without a cycle.

## Limits

Conditional on W22, W23 and W25 as they stand, all proposed except W22. Not checked were S6's proof, Segal 1981 Prop. 5.3, Kac §5.1, Brunetti–Guido–Longo, the proof of Thm 2.28, and the alternative route to the bridge given above, which I read but did not redo. The central charge $1$ still rests on Kac through Tener's Prop. 2.23. Real time converges strongly and not in norm on the Hilbert space. Rotations are only by multiples of four sites. Unequal double cones are generated and not obtained as limits. Boosts, Möbius and diffeomorphism symmetry and Virasoro generators are those of the comparator. Split property, strong additivity, sectors, the periodic punctures and modular invariance are untouched. No new theorem is claimed. The repository test suite, 184 tests, passed after the edits. It contains no test of these studies.
