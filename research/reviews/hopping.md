# Review of `research/hopping.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [A1–A2](../annulus-lattice.md) and its review, [A7](../annulus-vacuum.md), [W3](../four-tap.md) and [W7](../lift.md). The parallel study W10 was not available to the referee and is used only for the inert word $\mathrm{Hom}(a,B^{\otimes p})$, which is rederived here. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| W11.1–3 | **Accepted with corrections**, for a unitary fusion category with (S), simple $z=(a,e)$ in the centre, $Y=1\oplus B$ with any nonzero $B$, and $n\ge2$ for item 3 (the first pass wrote $n\ge3$, corrected in the second review). Conditional on A1. |
| W11.4 | **Accepted.** The norm bound is an upper bound, sharp at $p=1$. |
| W11.5 | **Accepted with corrections.** The rate holds on low modes only. Ground spaces map onto ground spaces for $p<N$ and only into them at $p=N$. |
| W11.6 | **Accepted** for bands of equal rank at both sizes. No locality is claimed. |

## What was checked

- *Naturality for inclusions.* A1.2 is stated for endomorphisms. Step 2 of A1 uses (T), which already holds for any $S\colon X'\to X$, so $L_X((S\otimes T)f)=(T\otimes S)L_{X'}f$. With $S=i_0,i_B$ this is the whole content of item 1. $L_1=1$ because $R_1$, $\mathrm{ev}_1$ and $e_1$ are identities after strictification.
- *Orientation.* $L_Y$ sends the first slot to the end, so $U=L_Y^{-1}$ shifts positions to the right and brings the last slot to the front. The bend on the word is then $L_B^{-1}$, and $C^p=\theta_z$ follows from A1.3–4 with the nested $R_{B^{\otimes p}}$.
- *Sign.* Moving $\gamma e_1$ past $p-1$ factors gives $(-1)^{p-1}$. Full occupation gives $\det s_\gamma=(-1)^{n-1}\gamma=\lambda$. Single site $n=1$ gives $\gamma=\lambda$. The consistency $\gamma^p=\omega_z$ reproduces the spin labels $s_z+\mathbb Z$ of A2.3.
- *Seam.* $s_\gamma^{n-1}e_2=\gamma e_1$ and $s_\gamma^{n-1}e_1=e_n$, so the transported bond carries $\gamma$ on the hop $n\to1$. Pairs are killed on both sides because $e_2\wedge e_2=0$.
- *Size independence.* $M_p$ and $C_{z,p}$ do not depend on $n$. This is what makes the blocks of $K_{z,N}$ and $K_{z,M}$ match and $V$ compose.
- *Fourier window.* $W_n$ has $n$ points, distinct mod $n$, and consists of the $n$ labels of least $|q|$ with the tie at $\pm n/2$ broken towards $+n/2$. Nesting $W_N\subset W_M$ is immediate.
- *Rate.* $x^2-x^4/3\le\sin^2x\le x^2$ for real $x$ gives $0\le4\pi^2q^2-\varepsilon_n(q)\le\frac{4\pi^4}{3}q^4/n^2$.

## Corrections to the brief

1. *Inclusions.* Naturality was invoked for inclusions without noting that A1.2 covers only endomorphisms. The extension is Step 1 of the study.
2. *Empty sector.* For $p=0$ the rotation is the identity, and A1.4 with $X=1$ forces $\omega_z=1$ whenever $\mathrm{Hom}(a,1)\ne0$. The brief left this case open.
3. *Small rings.* At $n=2$ the seam bond and the bond $(1,2)$ act on the same pair and their entries add. The first pass stated item 3 for $n\ge3$. The second review and the study state it for $n\ge2$.
4. *Where the rate holds.* For the Fourier injection $\|D_\gamma\|$ is of order $N^2$, since a mode at $|q|=N/2$ has $\varepsilon_N=4N^2$ but $\varepsilon_M\approx\pi^2N^2$. The $n^{-2}$ rate is stated on wedges of modes with $|q|\le Q$.
5. *Ground space at full filling.* For $\alpha\in\{0,\tfrac12\}+\mathbb Z$ a tie at $|q|=N/2$ is one mode at size $N$ and two at size $M$. This needs $p=N$, where $V$ maps into but not onto the ground space.
6. *Units.* The brief asked to match the velocity of "Kubo hopping". No such convention occurs in the repository, and the referee read it as plain tight-binding $-\tau(s+s^*)$. At the band bottom the dispersion is quadratic, so there is no velocity, and A2's linear normaliser sends the low levels to zero. A velocity $v_F=2\tau\sin k_F$ needs density $p\propto n$, outside item 5.
7. *Cup ground.* The brief asked to separate the free ground state from the true interacting one. $V$ preserves the count, so [A7](../annulus-vacuum.md) item 2 applies and excludes carrying the cup ground state of G3 or G5 near itself on doubling.
8. *Band transfer.* Exactness needs equal rank $r$ of the band at both sizes. For a band whose rank grows with size, $\Lambda^rS$ lands in a non-ground subspace.

## Attempts to break it

- *Trivial puncture.* For $a=1$ one might expect periodic hopping in every sector. Even $p$ with $\lambda=1$ gives $\gamma=-1$, the familiar ordering sign. This is a feature of ordered positions and not a braiding.
- *Mixing words.* $C_{z,p}$ need not be diagonal in any fusion basis. The block decomposition uses only its eigenspaces, so non-diagonal $C$ costs nothing.
- *Global twist.* A single $S$ for all twists does not intertwine the seam terms, since $h^\gamma$ depends on $\gamma$. Choosing $S_\gamma$ per block makes the image of a local operator depend on the global label $\lambda$. This is recorded as a limitation, not a theorem.
- *Locality of $V$.* The Fourier kernel $\sum_{q\in W_N}\varphi^{(M)}_q(j)\overline{\varphi^{(N)}_q(k)}$ decays like a Dirichlet kernel. No bounded-spread unital refinement is claimed.

## Diagnostics, not proofs

A scratch script, not committed, built $K=\bigoplus_p\ell^2(\Delta_p^n)\otimes\mathbb C^3$ with a random unitary $C$ of prescribed $C^p=\omega$, the combinatorial rotation of item 1 and $H$ from transported bonds with random complex $t_j$ and real $v_j$. For $n=3,\dots,6$ and every $p$ from $0$ to $n$ it confirmed $U^n=\omega$, invariance of each $(p,\lambda)$ block, $U=\Lambda^p(s_\gamma)\otimes1$ and $H=d\Gamma_p(h^\gamma)\otimes1$ to $10^{-8}$, limited by rounding of the prescribed eigenvalues. For $\alpha\in\{0,\tfrac12,0.3\}$ and $(N,M)\in\{(5,9),(6,6),(7,20),(8,13)\}$ it confirmed the window size and nesting, isometry of $S_\gamma$, the eigen-equation, the low-mode bound for $Q=1,2$ and the bound $p\|D\|$ for $p=2,3$. This checks the combinatorics of items 1–5 and the arithmetic. The categorical input is the proof via A1.

## Not checked

- The spectrum of $C_{z,p}$ for half-$E_8$ and hence which twists occur.
- Any local unital refinement, any finite-density statement and any scaling limit.

## Second review

*Opus 5.5, 14 December 2026, independent of the referee's pass. Read AGENTS, the study, this review, A1 §1 and [W13](../crossing.md). Nothing in `archive/` was used.*

**Verdict.** W11.1–6 stand under the stated hypotheses. Repairs below were made in the study.

- *Twist sign.* Rederived $\gamma=(-1)^{p-1}\lambda$ from $\Lambda^ps_\gamma(e_{j_1}\wedge\dots\wedge e_n)$, and $\gamma^p=\omega_z$. The Fourier convention $\varphi_q(j)\propto e^{-2\pi iqj/n}$ gives $s_\gamma\varphi_q=e^{2\pi iq/n}\varphi_q$ with $e^{2\pi iq}=\gamma$. $U^n=\Lambda^p(s_\gamma^n)=\gamma^p=\omega_z$ agrees with $U^N=\theta_z$ of A1.
- *$p=n$.* Item 1 with $J=[n]$ gives $U=C$, so $U=\lambda$ on $M_{p,\lambda}$, equal to $\det s_\gamma=(-1)^{n-1}\gamma$.
- *$n=2$.* The identity of item 3 holds verbatim at $n=2$, with the two bond entries adding, since $d\Gamma_p$ is linear. Item 3 is now stated for $n\ge2$.
- *Cut degeneracies.* Item 5(c) rechecked: a tie needs $2\alpha\in\mathbb Z$; $\pm n/2$ are one mode at size $n$; for $p<n$ the top shell has $|q^*|<n/2$, so the two-fold case occurs for every $n>p$ and $V$ is onto for $p<N$. The ground space carries the full multiplicity $M_{p,\lambda}$, now said.
- *Locality.* The Fourier injection is global. The answer no longer calls the maps wavelets, and the unproved remark on local $S_\gamma$ is marked as an expectation.
- *W13.* The scope now separates the periodic seam (half-braiding of the puncture), the ordered isometries (no crossing) and local detail crossings, which by W13 need a half-braiding on the detail and no braiding of $\mathcal C$. W13 does not supply a local refinement compatible with hopping, which stays open.

*Diagnostic.* A scratch script, not committed, built the combinatorial rotation of item 1 with a random unitary $C$ of prescribed $C^p=\omega$, $\omega=e^{0.8\pi i}$, and transported bonds with random complex $t_j$. For $n=1,\dots,6$ and every $p\le n$ it confirmed $U=\Lambda^p(s_\gamma)\otimes1$ and, for $n\ge2$, $H=d\Gamma_p(h_n^\gamma)\otimes1$ on each $(p,\lambda)$ block to $2\times10^{-11}$.

*Not checked.* A1 itself, the half-$E_8$ value of $\omega_z$ beyond quoting A1 and H6, and the spectrum of $C_{z,p}$.

## Third review

*Sonnet 5.5, 14 December 2026, independent of both earlier passes and of GPT-6.3 Astra. Read AGENTS, the study, this review, [W13](../crossing.md) and [W10](../anyon-bank.md). Nothing in `archive/` was used.*

**Verdict.** W11.1–6 stand under the stated hypotheses. No change to a claim. Repairs: the stale $n\ge3$ in the verdict and corrections above, the W10 pointer, a diagnostics section in the study.

- *Rederived.* $\gamma=(-1)^{p-1}\lambda$ and $\gamma^p=\omega_z$ from the wedge computation; the seam entry $\gamma t_n$; the bounds $x^2-x^4/3\le\sin^2x\le x^2$ and the low-mode energy gap $\le\frac{4\pi^4}3pQ^4/N^2$ on a diagonal wedge; the Duhamel integral for the time bound.
- *Diagnostic.* A scratch script, not committed, built $\Lambda^p s_\gamma$ for $n=5$, every $p\le5$ and $\lambda\in\{1,-1,e^{0.3i}\}$ with $\gamma=(-1)^{p-1}\lambda$ and compared it with the combinatorial rotation of item 1 (wrap weight $\lambda$): equal to $10^{-12}$. The same check, for $\lambda=\pm1$ in exact arithmetic, is now `tests/test_rectangular.py::Seam`.
- *Scope kept.* No braiding of $\mathcal C$, a Hilbert-space map and not a local refinement, no cup ground, no velocity. The study does not claim a local vacuum.
- *Not checked.* A1, the half-$E_8$ value of $\omega_z$ and the spectrum of $C_{z,p}$.
