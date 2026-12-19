# Independent cross-check of PR98

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Second, focused review of [PR98](../../reconstruction/ascending-fields.md). I did not consult the primary Astra review, so that this reading stays independent.*

| File | SHA-256 |
|---|---|
| `research/reconstruction/ascending-fields.md` | `24c7101662b690c5eac2532829e527b1d0e82860cb4e425ec9e4fe674ab0c2ba` |

**Question tested.** Can the leading scaling spaces of fixed-offset Ising Majorana bilinears be extracted from the actual ascent, and can positive Virasoro modes then tell a primary from its descendants?

**Verdict.** Pass PR98.1–4 as stated. I found no mathematical error and no step needs repair. The answer is yes for centred bilinears through order $n^{-2}$. The ascent gives the factors $1/2$ and $1/4$. It cannot separate derivatives from stresses inside the $1/4$ space. That separation comes from the label-space Virasoro modes, which are additional structure. Three wording repairs are listed at the end.

I take the register's reviewed F3–F5 as inputs. I read the cited statements and checked that they apply, and did not referee their proofs again.

## Steps checked

**PR98.1, the quotient.**

- *Inputs.* At doubling, $N=4a$, $b=2a$ and $h=a/8$ in F5's notation. So F5.2 routes offsets up to $7N/32$, which covers the window $3N/16$. F5.4 at exponent $5$ gives $O(n^{-4})$ on the whole coarse even space. The phases cancel in $V^*XV$.
- *⟨1⟩1–2.* Every Fock basis vector is a box label by F5.1, so nothing is missed outside $Q_n$. There $E_n\ge 3n/(8\pi)$. The left tail is paid for by half of the left heat and the right tail by the right heat. Both positive times are used.
- *⟨1⟩3.* The inequality needed is $s'E_{2n}\le(2s/\pi)E\le sE_n$, which F5.1 gives. The change from $s$ to $2s/\pi$ is harmless because (1) is required for every $s,t>0$.
- *QED.* The induced map is well defined for $d\le2$, since the circuit error $n^{-4}$ lies below the threshold. The quotient is linear only. I checked no product structure on it and PR98 claims none.

**PR98.2, the two coefficients and their rank.**

- *⟨1⟩1.* I inverted the F5 Fourier transform again. The creators carry $e^{-ih_nrx}$ on branch $0$ and $(-1)^xe^{ih_nrx}$ on branch $\pi$. The same formulas hold for negative $r$. This is (4).
- *⟨1⟩2.* I recomputed (5), including the signs from reordering and the vanishing of $:F_\beta F_\beta:$. In the order $(c;\mathsf D_0,\mathsf D_\pi,\mathsf S_0,\mathsf S_\pi)$ the six words are

| Word | $c$ | $\mathsf D_0$ | $\mathsf D_\pi$ | $\mathsf S_0$ | $\mathsf S_\pi$ |
|---|---|---|---|---|---|
| $Z_{01}$ | $-2$ | $1$ | $-1$ | $-1$ | $-1$ |
| $Z_{02}$ | $0$ | $2$ | $2$ | $-2$ | $2$ |
| $Z_{03}$ | $-2$ | $3$ | $-3$ | $-3$ | $-3$ |
| $Z_{12}$ | $2$ | $-3$ | $3$ | $-1$ | $-1$ |
| $Z_{13}$ | $0$ | $-2$ | $-2$ | $-2$ | $2$ |
| $Z_{23}$ | $-2$ | $5$ | $-5$ | $-1$ | $-1$ |

- *⟨1⟩4.* This matrix has rank five, so the six words have one relation in $\mathscr Q_2$. The representative $(Z_{03}-3Z_{01})/4$ has coefficients $(1;0,0,0,0)$. All four rows of the study's table are correct. Three consecutive strands give rank three.
- *⟨1⟩3.* The quadratic Taylor bound and the count of contributing terms give $n^{-3}(1+E+E')^3$. The count holds on the diagonal and off it. Normal ordering removes the infinite vacuum sum.
- *⟨1⟩5.* The three entries $i,-p,-q$ and the stress entry $-1$ are correct. They prove independence on physical even states. The zeros used there are also correct.
- *⟨1⟩6 and QED.* Each kernel claim holds in both directions. Summability needs both heats. The converse needs only fixed labels.

**PR98.3, the scaling map.** The fine word at the coarse labels has coefficients $\frac1n c$ and $\frac{h_n}{2n}\mathsf J$. These are $\frac12$ and $\frac14$ of the coarse ones. Because $\mathsf J(B^{\rm E})=0$, both cancel in (6) and there is no Jordan mixing. The remainder $n^{-3}$ dominates the circuit error $n^{-4}$ and the exponentially small tails, so the trace-norm exponent $3$ is justified as an upper bound. The eigenvalues in $\mathscr Q_2$ are exact because the difference is null there.

**PR98.4, the Virasoro identification.**

- *⟨1⟩1.* Formula (8) and the adjoint rule $m\mapsto-m$ follow from the CAR as stated.
- *⟨1⟩2.* The Jacobi identity in ⟨2⟩1 is correct. The norm in ⟨2⟩2 is $(m^3-m)/24$, hence charge $1/2$ on each branch. The sum and difference of zero modes are the F5 generators $K$ and $\mathsf P$.
- *⟨1⟩3.* Both lines of (9) are correct, including the inhomogeneous term $\frac{im^2}2\mathsf E$. They hold for all integers $m$ as identities of forms.
- *⟨1⟩4.* The Fourier coefficient is $2L_m^\beta$. It agrees with the direct entry, since $\langle L_{-2}^\beta\Omega,\mathsf S_\beta\Omega\rangle=\frac12=2\|L_{-2}^\beta\Omega\|^2$.
- *⟨1⟩5.* The state $\xi$ is killed by all positive modes. $L_1^\beta$ returns $L_{-1}^\beta\xi$ to $\xi$, and $L_2^\beta L_{-2}^\beta\Omega=\Omega/4$. The derivative coupling matrix is invertible.
- *Even subspace.* The branches are handled on the full Fock space, where single Majoranas exist. All forms, all modes and every test state used have even total parity, so the conclusions restrict to the physical space.

## Does any step assume the answer?

No. The thresholds $n^{-1}$ and $n^{-2}$ set the resolution of the quotient. The ranks and eigenvalues come from $\sqrt{2/n}$ per Majorana, from $h_{2n}=h_n/2$ and from the label routing proved in F5.2. The energy $K$ then gives an independent check. The state $\xi$ has $K=1$, and the relevant descendants have $K=2$. These match the factors $2^{-1}$ and $2^{-2}$.

The Virasoro modes are not derived from the ascent. They are built from the CAR on the F5 labels, and their zero modes match the limiting lattice energy and rotation. They act on the coefficient forms, which each eigenclass determines. PR98 does not claim that they act on $\mathscr Q_2$.

## Scope to keep when citing

- **Sequences and multiplicity.** The eigenvalues belong to the image of words with coefficients independent of $n$. On all of $\mathscr Q_2$ the spectrum carries no such information. For example the sequence $n^{-1}B^{\rm E}$ is nonzero in $\mathscr Q_2$ and also scales by $1/4$. Multiplicity four means four inside $\mathscr B$'s image.
- **Schedule.** The map compares the same marked word at $n$ and $2n$ for all large multiples of four. Every admissible circuit with this error gives the same quotient map. Other size ratios are not covered by (6).
- **No fixed channel.** $V_n$ depends on $n$ and its gates grow in width. $C_n(X_{2n})$ need not be a four-strand word. The map is linear on this grade and is not a fixed microscopic channel on a local algebra. Refined observables obey $C_n(\alpha_n(A))=A$ exactly, which is a different operation.
- **Heat on both sides.** The stable-label routing is exact only for the comparison map and only inside the window. Equation (6) is not an operator-norm estimate and says nothing at $s=0$ or $t=0$.
- **Positive modes.** The test by annihilation is made on states, in ⟨1⟩5. A point form on the cylinder does not commute with positive modes. For $\mathsf E$ the correct statement is the Ward identity (9). The derivative forms also couple to $\xi$, as the study's Scope says.
- **Not exhaustive.** Only centred bilinears through order $n^{-2}$ on the total-unit even NS ring are classified. There is no spin field, no Ramond sector, no higher grade and no claim about quartic words.

## Diagnostic

A small floating-point check used the raw strand wavefunctions, without (4). It compared pair and hopping entries of all six words with (3) and (5) at $n=64,128,256,512$. It tested seven pairs of low modes within and across branches. The largest error times $n^3$ converged for every word. This supports the signs and the exponent and is not part of the proof. I did not construct or simulate the circuit.

## Repairs requested

All three are wording only and change no statement.

1. **§5, last item.** PR96 is called a draft, but the register lists it as reviewed. Update the description.
2. **Result paragraph or §5.** Say that the five dimensions and the multiplicities refer to the image of fixed-coefficient words in $\mathscr Q_2$. PR98.2–3 already state this precisely.
3. **Header.** Name the model that wrote the study, since acceptance depends on it.

Signed, **Claude Opus 5.5**, 19 December 2026, on PR98 at the hash above.
