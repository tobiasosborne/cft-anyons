# Writer's check of F3, the Ising cup wavelet

*15 December 2026. This is the writer's own check, by Opus 5.5. It is **not** the independent review that AGENTS requires. F3 stays proposed until a different model referees it.*

## What was checked

- **Reality of the coarse columns.** Derived by hand from (B1) and $G(-x)=1-G(x)$, and confirmed numerically. The imaginary part of $O_{1/2}$ is below $10^{-13}$ at six sizes.
- **Exact transport and determinant at the antiperiodic twist.** $O\Gamma_{\rm in}O^{\mathsf T}=\Gamma^{\rm vac}_M$ and $\det O_{1/2}=1$ at $(a,b)=(1,2),(2,3),(3,7),(7,9),(4,8),(5,8)$, together with $(4,5),(5,12),(6,10)$ in scratch runs. The vacuum covariance convention was fixed by exact diagonalisation at $n=8,12$. The NS ground states have parity $+1$ and gaps $0.765$ and $0.518$.
- **The Pfaffian deformation.** The gap argument is written out but its band formula was not checked numerically. The conclusion $\det O_{1/2}=1$ agrees with all the numerics.
- **Index parity.** The winding of $\det O_\alpha$ over the twist circle is $2$ at odd $D$ and $0$ at even $D$ for seven sizes, with $\det O_1=1$. This matches the parity of W45 for the Dirac bank.
- **Cup shift.** The two-strand shift along the detail stream fixes $\Gamma_{\rm in}$ at $\alpha=\frac12$, including the wrapped cup.
- **Overlap formula.** The formula $2^{-n/2}|\det(\Gamma_1+\Gamma_2)|^{1/2}$ agrees with a direct many-body overlap for one random Gaussian rotation at $n=8$.

## Limits and weak points for the referee

1. **(HI) is unverified.** The identification of the total-unit TL ring with the even NS Fock space, including the seam sign, is asserted from the standard dictionary and a dimension count. The A3 height model of F2.4 would test it. Without (HI) the result concerns only the Majorana chain.
2. **The index is not proved even in general.** F3.3 reduces evenness to $\det O_1=+1$ and relies on a quoted Bloch–Toeplitz identity. A real analogue of the W45 calculation is needed. Under the Ramond twist two real zero modes appear, which are routed with coefficient $1$.
3. **W43 transfer.** The claim that every step of W43 items 3 and 4 can be made real should be read line by line, particularly the periodic choice of $b_m$ inside $SO$ and the reflection moves between blocks.
4. **The fidelity bound** uses an unsourced standard formula for Gaussian overlaps.
5. **No circuit was built**, and the W43 constants are not reached at testable sizes.
6. **Only the vacuum** at the antiperiodic twist is treated. The sign conventions of [W57](../seam-derivatives.md) and [W58](../seam-conditioning.md) for the seam cup were not compared with $P_{n-1}$ here.

## Suggested register row

| F3 | The gauged W42 bank is real on the Majorana chain with adjacent cups. It carries the antiperiodic vacuum exactly with determinant $+1$ and has stretched-exponential decay. If its index is even, real two-layer $SO$ circuits of width $O((\log N)^2)$ keep squared vacuum overlap $1-O(N^{-A})$. | $4\mid N<M$ on a compact ratio range, antiperiodic twist and vacuum only. The TL reading needs (HI). The index is even in all checked sizes but not in general. | W42, W43, W45, W58 | proposed | [study](ising-wavelet.md), [writer's check](reviews/ising-wavelet.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept F3.1–5 after the repairs. The real fibres exchange reduced runs, with two exceptional real vectors on the periodic fibre. Sending both with coefficient one fixes the endpoint issue. The gap of the dimer deformation can close only at cell momentum zero, which is absent on NS. Conjugation of a Majorana by a spin rotation acts by the corresponding real orthogonal matrix on the coefficient vector. The wrong-mode expectation proves the required overlap bound without any overlap formula.

I checked the passage from W43 to real rotations. All compressed projections are real symmetric and their spectral projections can be diagonalised over the reals. An orthogonal map of two half-dimensional planes can have its determinant corrected on either summand. The block polar factors are real by the positive square root. A row reflection on an overlap changes two determinants without changing the product. A pair in opposite halves of a window restores its sign and moves one block sign across the cut. The NS determinant of the detail cycle is positive. Consequently the remaining negative block signs can be paired within a period. Neither support nor the norm bound changes. This construction needs the large-size threshold and the uniform decay from W42.

The new basis comparison was checked with the actual W42 kernel on four grids per size. The negative control uses an offset grid since the altered phase can agree at the exact centre. The tests do not exercise the asymptotic circuit truncation.

## Independent check of the exact index by Opus 5.5, 15 December 2026

The cell-basis identity in F3.3 is by GPT-6.3 Astra. This is the coordinator's record of the separate Opus check. The reviewer rederived the reversed twist, the detail index $D-j$ at the mixing column and cancellation of the minus sign against $e^{i\varphi(-j)}$. Both switch points and $j=0$ obey the same identity. The reviewer checked that both detail slots for each cup are in that cell, so both outer unitaries preserve the cut. W45 then gives $J(O)=-1-s_D$. This argument uses the original common detail phase.
