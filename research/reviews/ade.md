# Source-check log for `research/ade.md`

*14 December 2026. Sonnet 5.5, the author of the note. This is a log of what was read and run. It is not a review by a different model, so nothing here upgrades a status.*

## Sources read

Each PDF was downloaded from arXiv and converted with `pdftotext`. Page numbers are PDF pages, which equal the printed pages in [IMD].

| Source | Version | What was read | Result |
|---|---|---|---|
| [IMD] Ikhlef, Morin-Duchesne, [arXiv:2602.15742](https://arxiv.org/pdf/2602.15742v1) | v1, 17 Feb 2026 | Intro, pp. 3–4. Face weight (2.6) and transfer matrices (2.8), pp. 6–7. TL relations (3.8a), p. 10. Minimal model $c$ (4.1), p. 21. Scaling limits (4.8), (4.13), pp. 21–22. Action (5.2), (5.3), pp. 23–24. Periodic module (6.1), (6.2), p. 34. Thm 4 (6.53e), p. 45. Doubling remark, p. 47. $E_8$ cylinder functions, pp. 78–79 | The statements used in the note are there as quoted. The paper has no Hamiltonian and no velocity. |
| [FTLKWF] Feiguin et al., [arXiv:cond-mat/0612341](https://arxiv.org/pdf/cond-mat/0612341v1) | v1 | Page 3, the anisotropic limit $T=\exp\{-a(H+c1)\}$ and $H=-\sum e_i/\varphi$ | Matches the sketch of §4 for $A_4$. $c=7/10$ stated there. |

## Not checked

- Pasquier, J. Phys. A 20, 5707 and L1229, and Pasquier–Saleur, Nucl. Phys. B330. None is on arXiv, and I did not open them. Everything attributed to them comes from [IMD].
- The textbook and [PS] passages behind [IMD, (4.8), (4.14)], which give the lattice-to-Virasoro character limit.
- Whether [IMD] proves the six-vertex input. Its introduction says Pasquier's derivation assumes it.
- The velocity formula $v=\pi\sin\lambda/\lambda$. I did not find it in a source I read. The Ising point was checked by hand, with $e_{2j-1}=(1+\sigma^x_j)/\sqrt2$, $e_{2j}=(1+\sigma^z_j\sigma^z_{j+1})/\sqrt2$ and $v=2J$ per spin, which gives $2\sqrt2$ per site.
- The claim that $T(0)$ is a shift and that the row transfer matrices commute, used in §4 of the note.
- The identification of the $E_8$ heights with the module category of $SU(2)_{28}$.

## Numerical checks

The script is scratch and uncommitted. It uses the symmetric gauge $\sqrt{S_aS_{a'}}/S_c$ and nodes $0$–$6$ in a chain with node $7$ attached to node $4$.

- Perron–Frobenius eigenvalue $1.989043790736546$, equal to $2\cos(\pi/30)$ to double precision.
- Ring $L=8$, dimension $269$. The residuals are $5\times10^{-15}$ for $U^2-dU$, $2\times10^{-16}$ for $UU_\pm U-U$, $0$ for distant commutation and symmetry, and $7\times10^{-19}$ for the Yang–Baxter relation at $u=0.031$, $v=0.017$. The lowest levels are $-11.2653$ and $-11.1878$, so the ground state is unique.
- Sizes $L=4,\dots,16$ gave the central charge fits and the five scaled gaps quoted in §6 of the note. The $L=16$ matrix was diagonalised with ARPACK, and the smaller ones densely for $L\le8$.
- The target values come from $h_{r,s}=((30r-29s)^2-1)/3480$ and the blocks in (6.53e). The lowest scalar dimensions are $2h$ for $(r,s)=(7,7),(11,11),(13,13),(12,13),(10,11)$.

## Outcome

The note's source claims ADE-1 to ADE-3 are as in [IMD] at the pages given. ADE-4 is my reading, supported by the unique lowest state in the even-based sector. ADE-5 and §§4–5 are physics-level or unverified, as marked. The numerics do not decide between $c=144/145$ and $c=1$ at these sizes, and the ratio of $1.06$ to $1.09$ between lattice and CFT gaps has no established cause. No proof is claimed, and the register is untouched.

## Integration

The source study now uses a direct derivative of two staggered layers. It does not need the row transfer assumptions. The exploratory velocity and gap fits have been omitted. Astra checked [the torus formula](https://arxiv.org/pdf/2602.15742#page=45) and the [character multiplicity remark](https://arxiv.org/pdf/2602.15742#page=47). The Hamiltonian parity identity is exact, with no deduction of the torus limit from it.
