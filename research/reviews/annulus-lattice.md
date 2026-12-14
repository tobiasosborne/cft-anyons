# Review of `research/annulus-lattice.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee rederived each step, checked the orientation against a primary source and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [G3](../vacuum-circle.md), [G5](../alternating.md), [H4](../half-e8-lifts.md) and [H6](../half-e8-channel.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| A1 | **Accepted with corrections**, for a unitary fusion category with standard nested solutions, any $z=(a,e)$ in the centre with unitary half-braiding and reducible $a$ allowed. Conditional on (S). The full turn is a source result [NS, Lemmas 2.5 and 2.7]. |
| A2 | **Accepted with corrections**, at fixed $N>2k$. Positivity of $D_{z,N}$ and any uniform bound are hypotheses, not results. No limit is claimed. |

## What was checked

- **Typing.** $g\colon\bar Xa\to V$, $g\,e_{\bar X}\colon a\bar X\to V$ and $(g\,e_{\bar X}\otimes1_X)(1_a\otimes R_X)\colon a\to VX$. The brief's $\tau_z=(\mathrm{ev}_a e_{\bar a}\otimes1_a)(1_a\otimes R_a)$ types as $a\to a\bar aa\to a$ and is correct as written.
- **Orientation.** With $e_B\colon aB\to Ba$ and $c_{z,w}=e_{F(w)}$, our $L_Y$ is exactly $E^{(N,1)}_{z,Y}$ of Ng–Schauenburg. Their $D_{X,1}$ inserts $\mathrm{db}_{-1}\colon1\to V^\vee V$, applies $\sigma_X(V^\vee)$, then $f$, then $J_{N,1}=\mathrm{ev}_1\otimes\mathrm{id}$ pairing $V^\vee$ with the first $V$ (PDF p. 10). For a unitary dual functor $\mathrm{db}_{-1}=\mathrm{ev}_V^*=R_V$. Their Lemma 2.7 (PDF p. 12) gives $f\theta_z^{-1}$, so the expectation $\theta_z^{-1}$ in the usual convention holds, and $U=L^{-1}$ is the positive rotation with $U^N=\theta_z$ on the right.
- **Independent ribbon check.** Naturality of $e$ on $R_a$, a morphism of $\mathcal C$, and multiplicativity turn $\tau_z$ into the left partial trace of $c_{z,z}^{-1}$. No dual in the centre is needed. In $\mathrm{Vec}_{\mathbb Z_n}$ with $z=(g,\chi)$ each strand $h$ picks up $\chi(h)^{-1}$, and a full turn gives $\chi(g)^{-1}=\theta_z^{-1}$.
- **Unitarity.** $L_X$ factors as three bijections, each isometric by cyclicity and (P). Standardness enters twice, in (P) and in the second identity of (T).
- **Reducible $a$.** Nothing uses $\mathrm{End}(a)=\mathbb C$. The trace $\mathrm{Tr}_a$ is faithful on $\mathrm{End}(a)$, and $U^N$ is right multiplication by $\theta_z\in\mathrm{End}_{Z(\mathcal C)}(z)$, which commutes with all postcompositions whether or not $z$ is simple.
- **Seam transport.** Well defined because $U^N$ is central for postcomposition, so $B_{j+N}=B_j$ and $\mathcal A_z(I)$ is independent of the starting index mod $N$.
- **Semigroup and reflection.** Immediate from $[D,U]=0$. The angle $l$ runs over $\mathbb Z$, and $l\mapsto l+N$ costs the phase $\omega_z$.
- **Fourier.** $\Pi_s^*=\Pi_s$ uses $U^{-l}=\omega_z^{-1}U^{N-l}$ and $e^{2\pi is}=\omega_z$.

## Corrections to the brief

1. *Standard solutions.* Unitarity and covariance under $S\in\mathrm{End}(X)$ need the spherical standard solutions and the nested choice for products. With $\mathrm{ev}_g$ rescaled by $\lambda$ in $\mathrm{Vec}_G$, $L_g$ is $|\lambda|^2$ times a unitary. The study states (S) as input.
2. *Composition.* $L_Y^N=L_{Y^{\otimes N}}$ holds for the nested $R_{Y^{\otimes N}}$ and multiplicativity of $e$. The brief used it without the nesting.
3. *Covariance across the seam.* The brief asked for covariance off the seam. It holds on the moving block too, $\mathrm{Ad}L_X(S\otimes T)=T\otimes S$. The only nonlocal datum is then the right action $U^N=\theta_z$.
4. *Unit modulus.* $|\omega_z|=1$ is derived from unitarity of $U^N$ whenever $K_{z,N}\ne0$, rather than assumed.
5. *Positivity.* With one common shift $E_{{\rm vac},N}$ the operator $D_{z,N}$ need not be non-negative for $z\ne1$. The heat is always defined at fixed $N$. Contraction and uniformity are stated as hypotheses.
6. *Factorisation.* Grouping into $p\le2k-1$ layers of disjoint arcs makes each layer an exact product. Only the passage between layers needs the Lie product formula.

## Attempts to break it

- *Small rings.* For $N\le2k$ two arcs of length $k$ always meet, and A2.1 says nothing about the $B_j$. The definitions still make sense for $k\le N$.
- *Trivial sector.* For $z=1$ the rotation is the plain bend and $U^N=1$. Momenta are integers, as for [G3](../vacuum-circle.md).
- *Empty sector.* If $K_{z,N}=0$ every statement is vacuous. With a vacancy and a generating site this happens only for small $N$.
- *Charge-dependent shifts.* Subtracting $\min\operatorname{spec}H_{z,N}$ sector by sector would make every heat a contraction, but it changes the relative energies between sectors. The study forbids it.

## Diagnostics, not proofs

No numerics were run. The abelian check in $\mathrm{Vec}_{\mathbb Z_n}$ above was done by hand. The half-$E_8$ phase $s_z=2/5$ for $z=(12,1)$ is read from H6 and inherits its orientation convention.

## Not checked

- Input (S) in detail. It is standard [Penneys, §3] and is the same input as (D) of G5.
- The ribbon identity $\mathrm{ptr}_L(c^{-1}_{z,z})=\theta_z^{-1}$ independently of NS. It was taken from NS Lemma 2.7 and their picture of $\theta$ on PDF p. 5.
- That $K_{z,N}$ are the summands of the full cyclic space under the tube algebra.
- Novelty. NS already contain A1 item 4.

## Integration check

The orchestrator may add rows A1 and A2, with A2 depending on A1 and neither depending on earlier rows. The scope of A1 is (S), a unitary half-braiding and the nested solutions. The scope of A2 is fixed $N>2k$, one self-adjoint $B$, the common vacuum shift and the positivity hypotheses. The repairs listed above were written by the referee and have not been read by a third model. If the register's rule requires that, A1 and A2 should stay **proposed** until such a reading.

## References

- [NS] Ng and Schauenburg, [arXiv:0806.2493v3](https://arxiv.org/pdf/0806.2493#page=10), PDF pp. 5–6, 10, 11 and 12.
- [Penneys] [arXiv:1808.00323](https://arxiv.org/pdf/1808.00323#page=12), PDF pp. 2, 12 and 15.

## Integration check

Astra independently checked the typed bend and nested cups, including the reduction of a full left turn to precomposition by the inverse twist. [Ng–Schauenburg, Lemma 2.7](https://arxiv.org/pdf/0806.2493#page=12) fixes the sign. Right rotation gives the positive twist. The factorisation is exact only as a Trotter limit at each fixed lattice size. The common scalar shift does not make positivity uniform over sectors. A1 and A2 are accepted.
