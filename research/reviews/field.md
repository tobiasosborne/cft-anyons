# Review of `research/field.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of H19 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [disk.md](../disk.md), [probe.md](../probe.md), [two-edges.md](../two-edges.md), [parity.md](../parity.md) and [virasoro.md §5](../virasoro.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| H19 | **Accepted with corrections**, for proper arcs of $k<N$ cells, the negative uniform ring in the even sector and the categorical trace. Positivity is for $k=3$ and $N\ge6$. |

## What was checked

- **Cut.** The arc maps of virasoro §5 are defined cyclically, so the ring can be cut at the left end of any arc. Iterating $\Phi$ makes $T_q$ and all caps off the cut into postcomposition. No translation argument is needed.
- **Reference vector.** $v_{P_0}$ is fixed by all odd caps by H16 Step 3, and the joint range of the vacancies is $\mathbb C(1_b\otimes\eta^{\otimes N})$ in each charge. Only $|c_b|^2$ enters.
- **Words.** A minimal chord is adjacent and avoids the cut. The cup moves left by reconnections only, so $v_P=w_Pv_{P_0}$ holds exactly with no scalar. The case where $m$ is paired past the cup was checked. All indices avoid the seam.
- **Pairing.** $(1_b\otimes\alpha)^*(1_b\otimes\beta)=(\alpha^*\beta)1_b$ makes the matrix element $b$-independent up to $\sum_b|c_b|^2$. Cyclicity of the trace and the right partial trace reduce it to $\mathrm{Tr}(TW)$ with $W$ internal. Frobenius–Schur signs only rescale $\mathrm{ptr}(U_{n-1})$ and do not leave the algebra.
- **Probe identity.** $t$ has multiplicity one in $Y^{\otimes3}$ and sits at distance six from $1$, so $p_t\le f_6$ and $Z^2=(1-2\lambda)Z+\lambda(1-\lambda)f_6$.
- **Walk.** The geodesic from $1$ to $t$ has length six. No internal cap acts on it, so $f_6e_\gamma=e_\gamma$, and positivity of $\Omega$ in the Pasquier basis gives $\langle f_6\rangle>0$.

## Corrections to the brief

1. *Cut.* "Choose the even-based cut" is made precise by iterating $\Phi$ from the arc's left end. Covering all arcs by cell translations is then unnecessary.
2. *Range of $k$.* Item 1 needs $k<N$, because the arc maps are defined only for proper arcs. So the compression holds from $N\ge4$ for three cells, and positivity from $N\ge6$.
3. *Partial trace.* The brief appealed to planar isotopy. The study uses the normal form $\mathrm{TL}_{n-1}+\mathrm{TL}_{n-1}U_{n-1}\mathrm{TL}_{n-1}$ and naturality of the partial trace, which avoids any sign bookkeeping.
4. *Corollary.* Item 2, that every arc expectation of $\Omega$ equals that of its $\mathrm{Tr}$-orthogonal projection onto the internal algebra, follows in one line and is added.
5. *Walk.* "Long chain" is replaced by the geodesic from $1$ to $t$, which runs along the long arm and then the medium arm.

## Attempts to break it

- *Bases and gauge.* The disk vectors live in the Pasquier walk basis and the pairing is computed in the cut picture. The two are related by the unitary of H12 item 1, and $\Omega$ is positive in the former. No phase enters the final formula.
- *Seam.* Step 3 never uses $U_{2N}$, and the cut is placed where no cell straddles it.
- *Small rings.* For $N<6$ the walk does not close, and $\langle f_6\rangle>0$ is not claimed there.
- *Size.* At $2N=12,14$ the value $\langle f_6\rangle$ is about $10^{-9}$. It is positive, but the fluctuation is tiny at these sizes, and nothing is claimed about its growth.

## Diagnostics, not proofs

$E_8$ and $A_{29}$ at $2N=12,14$. Ground energies agree, $f_6$ is idempotent to $10^{-15}$, $f_6e_\gamma=e_\gamma$, and $\langle f_6\rangle$ agrees across graphs to seven digits. $Z$ and item 1 were not computed.

## Not checked

- H12, H16 and H18 themselves, inherited.
- Continuum survival, primarity, scaling of $\|Z_q\Omega\|$ and the sector of $Z_q\Omega$.
- Novelty and literature on link patterns.

## Integration check

Astra verified the cup insertion algorithm with the cut immediately before the test arc. The normal-form reduction uses commutation with the smaller algebra and $U_{n-1}U_{n-2}U_{n-1}=U_{n-1}$. Partial closure of the final cap gives a scalar on $u$, as required. H16 Step 4 already shows that the product of all vacancy projections maps the Perron sum to a strictly positive multiple of its reference vector. Together the two reviewed inclusions identify the disk span with the cyclic span. Invariance and the nonzero perpendicular vector then exclude membership in the global cap algebra. H19 is accepted for the stated sizes.
