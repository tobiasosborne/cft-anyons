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
