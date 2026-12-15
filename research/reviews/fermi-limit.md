# Review of the proof idea in `research/fermi-limit.md`

*Referee Sonnet 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee rederived each step and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W22](../fermi-routing.md), [W23](../fermi-net.md) and [W24](../dirac-net.md) as they stand, and W11 item 2 through its use in W23 and W22. Other readers are auditing W22 to W24, so every dependence on them is stated as a hypothesis (H). Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim | Verdict |
|---|---|
| The tower lemma, so the even vector limit is irreducible and $\Omega_\infty$ cyclic | **Correct**, in the general form stated. |
| One-particle strong convergence of real time and rotation | **Correct**, with the contraction $W_mu_mW_m^*$ and not a unitary conjugation. |
| Norm convergence of evolved finite-level observables in the inductive limit | **Correct** for each fixed level, odd and even. |
| Strong convergence of real time on one even space to the Fock implementer | **Correct** under (H), by a direct argument that avoids W22 items 6 and 7. |
| Hypotheses of W24 supplied | **Correct** after the dictionary of §3. |
| Equal-sided double cones recovered | **Correct.** |
| Unequal-sided double cones recovered | **Not claimed.** |

## What was rederived

- *Lemma A.* The commutant element is compressed by each stage isometry. The intertwining relation passes to $V^*\pi_\infty(\iota a)=\pi_s(a)V^*$ by taking adjoints and using $a^*$. So each compression is a scalar, the scalars agree by $T_s=V_s^*T_{s+1}V_s$, and density of the ranges gives $T=\lambda$. Nothing but irreducibility of each stage, injectivity of the embeddings and the intertwining is used. The stage representation of $\mathrm{CAR}_+(\mathfrak h_m)$ on $\Lambda^{\rm even}$ is irreducible although it has a kernel. That suffices.
- *Closing W23 Proposition 4.* $\Omega_\infty$ is nonzero and even, so its cyclic subspace is nonzero and invariant, hence the whole $\mathcal H^+$. No use of W22 item 6.
- *Eigenphases.* $-2\cos(\varepsilon\pi/2+q)=2\varepsilon\sin q$. With $q=2\pi j/n$ the eigenvalue of $\frac n{4\pi}h_n$ is $\varepsilon\frac n{2\pi}\sin\frac{2\pi j}n\to\varepsilon j$. Occupied means $\cos\kappa>0$, which is $\varepsilon j<0$, as W23 states.
- *Conjugated carriers.* $\|W_m^*e-\psi_m\|\le\|e-W_m\psi_m\|$, because $W_m^*W_m=1$. The density step needs only that $\mathfrak u_m$ and $\mathfrak r_m$ are contractions. They are not unitary, since $W_m$ has a proper range.
- *No formal passage.* The finite dynamics $\theta^m_t$ does not commute with $\alpha_{m+1\leftarrow m}$. The estimate takes $W_sf$ fixed and $m\to\infty$, using $W_mS_{m\leftarrow s}=W_s$. The generator bound $\|a^\#(g)\|=\|g\|$ and telescoping give monomials, and $\mathfrak A_s$ is finite dimensional, so no density in $a$ is needed at fixed $s$.
- *Direct strong convergence.* For $\zeta'$ in the range of $V_{\infty\leftarrow m}$ one has $\pi_\infty(\Theta_{m,t}a)\zeta'=R_m(t)\pi_\infty(A)R_m(-t)\zeta'$. At $\zeta_m$ the factors $R_m(\pm t)$ drop out since $K_m\Omega_{n_m}=0$ and the vector is fixed. Cyclicity then extends the limit. This is the alternative route the brief asked for. It does not use W22 item 7 or the identification of item 7(d), and so also checks 7(c) in the even sector.
- *Rotation.* $4\mid r$ makes $e^{-i\varepsilon\pi r/2}=1$. The grid error is $<8\pi/n$. The sea is invariant and the occupied $k$ and $-k$ cancel, so the vacuum phase is $1$. A scratch script confirmed $\det T_r|_{\rm sea}=1$ for $(n,r)=(16,4),(32,8),(64,12),(64,64)$. The identification of $T_r$ with the categorical rotation $\Lambda(s_{-1})^r$ rests on W11 item 2 with $\lambda=1$ from W19 item 5(a). It was not rederived.
- *Orientation.* Group velocity $2\sin\kappa>0$ at $\pi/2$ gives $\varepsilon=+1$ right-moving. $e^{itD}$ on $\varepsilon=+1$ is $f(\theta+t)$, which is W24's $s_R=-1$. A packet $a^*(f)\Omega$ evolves to $f(\cdot-t)$, consistent with right motion. A spatial shift by $x$ is $e^{-ixL_0^R}\otimes e^{ixL_0^L}$ via $u_{NS}(e^{\mp ix/2},r_{\pm x})$, which is W24's momentum $1\otimes L_0-L_0\otimes1$. The creation projection is $1-\Pi$ because $a^*(f)\Omega=0$ exactly on occupied $f$.
- *Fixed-point algebra.* $\tfrac12(1+\gamma)$ is a normal conditional expectation, so $\pi(\mathrm{CAR}_+)''$ equals the $\gamma$-fixed algebra of the generated algebra. This identifies $B(I)$ of W24 with $\mathcal M(I)$ of W23.
- *Diamonds.* For equal lengths the centre equations $t_0=(c_L+c_R)/2$, $c_I=(c_L-c_R)/2$ solve for every pair of arcs, and the translate by $\delta$ changes $c_I$ by $2\pi$ only.

## Changes to the brief

1. The brief stated the lemma for full even algebras. The tower of W23 has the neutral quotient $B(K_{1,m})$ as stage representation, which is irreducible but not faithful. The lemma is stated for irreducible representations, not faithful ones.
2. Strong convergence was stated for $W_s\exp(it\,nh_n/4\pi)W_s^*$. The conjugate is only a contraction, so the density argument uses contractivity explicitly.
3. The vector convergence is placed on $\mathcal H^+$ built from even Fock spaces, so odd monomials are handled in the norm statement and dropped from the vector statement.
4. Equal-sided double cones are claimed. For unequal sides only isotony into an equal-sided cone holds. Generating $A(O)$ from small diamonds inside $O$ would need even same-branch operators with distant supports, and no additivity of the even net is proved here.

## Open qualifications

- Everything depends on (H), which contains W22 items 1, 2(a), 2(b), 4 and 5 and W23 Theorems 1 to 3 and Proposition 4 items 1 and 2. None is accepted.
- The identification of the lattice rotation with W11 and of $H_n$ with $d\Gamma(h_n)$ is inherited from W22 §1 and W19 item 5(a).
- Rotations by $r\not\equiv0\pmod4$ carry a chirality-dependent phase and are excluded.
- The generator of the limit group is identified with the Fock implementer by uniqueness. Its identification with the diagonal $K_\infty$ of W22 uses W22 item 7(d) and is only a consistency check.
- No numerical test of Lemma A, of H4 or of any lattice bank. The scratch script is not committed.

## Second reader

*Opus 5.5, 15 December 2026, a different model from the proposer and the writer. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, the review above, [W22](../fermi-routing.md) §§1 and 2, [W23](../fermi-net.md) in full and [W24](../dirac-net.md) in full. Nothing in `archive/` was used. The reader tried to break each step, in particular orientation, the phase convention, the rounding of the lattice angle and the passage to real time.*

### Verdict

| Claim | Verdict |
|---|---|
| Lemma A, irreducibility of the tower limit | **Accepted.** Only irreducibility of each stage, the intertwining and density of the ranges are used. |
| Theorem C item 1 | **Accepted.** It duplicates W23 Proposition 4 item 4 by another route. The study said it closed an open step, which was stale and is corrected. |
| Proposition B | **Accepted.** Phases, the floor and the bound $0\le\phi-2\pi r_m(\phi)/n_m<8\pi/n_m$ were rederived. |
| Theorem C item 2 | **Accepted** for each fixed level, odd and even. |
| Theorem C item 3 | **Accepted** under (H). The identification of the limit with $\Gamma(e^{itD})$ is now by cyclicity alone. |
| Theorem C item 4 | **Accepted** in the revised form $\mathcal U(t)\mathcal M(I)\mathcal U(t)^*$. The old form leaned on W24 item 3, which made W25 and W24 §2 depend on each other. |
| Dictionary to W24 | **Correct** as a dictionary. It is not used by any proof. |

So W25 is accepted by this reader as revised, conditional on (H). The sentences changed below have had one reader, their author.

### Attempts to break it

- *Orientation.* With $h_nu(y)=-u(y+1)-u(y-1)$ the energy is $-2\cos\kappa$ and $-2\cos(\varepsilon\pi/2+q)=2\varepsilon\sin q$. So $e^{itD}e_{\varepsilon,j}=e^{it\varepsilon j}e_{\varepsilon,j}$ and $e^{itD}f(x)=f(x+\varepsilon t/2\pi)$ in the coordinate $x\in\mathbb T$ of W23. A Heisenberg field on $\varepsilon=+1$ smeared with $f$ becomes the field smeared with $f(\cdot+t)$, which is W24's $s_R=-1$. A Schrödinger packet moves right. On W24's light-cone coordinates the time-$t$ arcs are $a_R\in t-I$ and $a_L\in t+I$, which are the arcs of $O_I+t$. No sign was found wrong.
- *Phase convention.* $\Phi_n$ of W23 sends $\psi^n_{\varepsilon\pi/2+2\pi j/n}$ to $e_{\varepsilon,j}$ with no phase, and $\varepsilon\pi/2+2\pi j/n$ lies in $\frac{2\pi}n(\mathbb Z+\frac12)$ because $4\mid n$. $T_r\psi^n_\kappa=e^{-i\kappa r}\psi^n_\kappa$. The creation projection of $a^*$ is $1-\Pi$, which gives $Q_R=Q_+$, $Q_L=Q_-$ and positivity in W24 item 1.
- *Rounding.* $r_m(\phi)=4\lfloor n_m\phi/8\pi\rfloor$ for negative $\phi$ as well. The error is uniform in $\phi$, and $|j|$ times it tends to zero. The vacuum phase $\det T_r|_{\rm sea}=1$ holds for every $r$, since $\pm\kappa$ are paired. For $r\equiv2\pmod4$ the branch phase is $-1$ on both branches, so even observables would converge as well. The study had called this case chirality-dependent, which is corrected. For odd $r$ it is $\mp i$ by chirality.
- *Passage to real time.* The identity $\pi_\infty(\Theta_{m,t}a)\zeta'=R_m(t)\pi_\infty(A)R_m(-t)\zeta'$ on $\mathrm{ran}\,V_{\infty\leftarrow m}$ was rederived from $\alpha_m(A)V_m=V_mA$ and $V^*V=1$. The factors drop out on $\zeta_m$ because $K_m\Omega_{n_m}=0$ and $R_m(-t)=R_m(t)^*$. Limit contractions with contractive inverses on a dense set are unitary. $\Gamma(e^{itD})$ fixes $\Omega$ and implements $\tau_t$, so it agrees with $\mathcal U(t)$ on the cyclic set $\pi(A)\Omega$. No uniqueness theorem is needed.
- *The tower used.* $R_m$ is built on W23's $V_m$, the circuit tower. So the result reproves W22 item 7(c) for the tower of item 7(d), through W23 §7, and not item 7(c) for the exact tower as the study said. Corrected.
- *Notation.* The study used $x$ both for the coordinate of $\mathbb T$ and for the rotation angle, and in item 4 it wrote shifts by $t$ for arcs of $\mathbb R/\mathbb Z$. The angle is now $\phi$ and the shifts are $t/2\pi$ in $x$, unit speed in $\theta=2\pi x$.

### Dependencies

W25 now uses W22 and W23 only, through (H), W23 Theorems 1 to 3, §4, §7 and Proposition 4 items 1 to 3. W24 appears only in §3 as a pointer. W24 §2 reads its §1 data from W25, W24 item 3 gives the time-zero diamonds and W24 item 8 generates unequal double cones from time translates. So the earlier sentence that unequal double cones are not claimed is replaced by a pointer to W24 item 8. There is no cycle. The study's status line for W22 was stale. W22 is registered as reviewed, on inputs from W19, which is proposed. The sentence "None is accepted" in the qualifications above should be read with that in mind.

### Changes made to the study

1. Header, question and answer. W24 is a reader of the data, not an input.
2. Rotation angle renamed $\phi$, with $R_\phi$, $\rho_\phi$ and $r_m(\phi)$.
3. Theorem C item 4 states $\mathcal U(t)\mathcal M(I)\mathcal U(t)^*$ and its proof uses item 3, not W24.
4. Theorem C item 3 replaces uniqueness of implementers with agreement on a cyclic set.
5. The remark on W22 item 7 names the circuit tower.
6. §3 is a dictionary with a pointer to W24 §2 and items 3 and 8.
7. Scope. Status of W22 and W23, residues of $r$ and double cones.
8. Diagnostics point to the committed tests.

### Scripts

`scripts/fermi_bank.py` was checked against W19 §1 and W22 §§1 and 2 line by line. The symbols, frames, Bloch kernel and its Poisson form, the antiperiodic wrap signs, $E_n=-2/\sin(\pi/n)$, the rescaled time $\tau=nt/4\pi$, the label momenta and the Hermitian logarithm of W19 item 2 agree with the texts. One defect was found and fixed. The integer guard raised `ValueError`, `TypeError` or `OverflowError` instead of `BankError` for strings, `None`, NaN and infinity. The routine `ring_shift(n, r)` was added, with `cell_shift` as its case $r=8$, and the docstring records the shift convention. `tests/test_fermi_bank.py` gains `TestLimitConventions`. It checks the shift phase $i^{-\varepsilon r}e^{-2\pi ijr/n}$ for seven pairs $(n,r)$ including negative and odd $r$, the unit determinant on the sea, a full turn equal to $-1$, the $O(n^{-2})$ approach of the rescaled eigenvalues to $\varepsilon j$, the three values of §5, and a packet test of orientation that fails for the opposite sign. The suite passes with NumPy, 184 tests, and without it under `python3 -S`, with 70 skips.

### Limits of this reading

- Everything remains conditional on (H). W23 Proposition 4 and §7 have only Opus readers, and this reader is also Opus.
- The identification of $T_r$ with the categorical rotation $\Lambda(s_{-1})^r$ is inherited from W11 and W23 §4 and was not rederived.
- W24 §2 and items 3 and 8 were read for consistency of conventions, not reviewed.
- No test of Lemma A, of H4 or of a lattice bank of W23 §7 was run.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W25 | A tower of irreducible representations with intertwining isometries has an irreducible limit. Under W23 §7 the even vector limit is the even Fock space, evolved finite-level observables converge in norm, and real time and rotations by multiples of four sites converge strongly to the Fock implementers. The time-$t$ arc algebras are $\mathcal U(t)\mathcal M(I)\mathcal U(t)^*$. | Free hopping, even sector, $4\mid r_m$. Conditional on W22 items 1, 2(a), 2(b), 4, 5 and W23 §7. Double cones are read in W24. | W11, W22, W23 | reviewed | [study](../fermi-limit.md), this review |
