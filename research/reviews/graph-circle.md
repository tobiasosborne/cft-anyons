# Review of `research/graph-circle.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of G4 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [disk.md](../disk.md), [height.md](../height.md), [field.md](../field.md) and their reviews. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| G4 | **Accepted with corrections**, for finite connected bipartite multigraphs with at least one edge, the sign $-L$ and words in the $U_i$. Item 3 is strict at each $N$ with no uniform gap. The corrections below are in the study. |

## What was checked

- **Edge labels.** A walk records one edge per point. $U_i$ is $\delta$ times a rank-one projection on each local backtrack, since $\sum_{f\colon a\to b'}d_{b'}/d_a=\delta$ counts multiplicities. At a reconnection the merged chord inherits the cancelled edge, so the H16 bijection survives. With $2N=2$ the two outer gaps coincide and every step still holds.
- **Null walks.** Deleting or inserting a backtrack preserves the reduced cyclic word, and a freely reduced closed word is empty exactly when its cyclic reduction is. Consistent labellings of a matching are exactly the null walks with that cancellation pattern.
- **Connectivity.** Nonnegativity of $v_P=w_Pv_{P_0}$ means every walk in its support descends from the support of $v_{P_0}$ by single flips. Within that support, the even labels move along two-step paths once the odd gaps share one edge. Odd and even flips were checked to stay backtracks at each stage.
- **Torus weights.** The entry of $U_i$ factors as cap times cup, each $\sqrt{d_{\rm in}/d_{\rm out}}$. Smoothing the strands, half the signed count of horizontal tangencies along a boundary component is its rotation number in the parallel frame of the flat torus. Gauss–Bonnet with zero curvature then gives $\chi(R)$ per region, so no knowledge of rotation numbers of essential curves is needed separately. Innermost contractible loops give $\delta$. Disjoint essential simple curves are parallel and give $\mathrm{Tr}A^e\le|V|\delta^e$, which vanishes for odd $e$ and for a single loop.
- **Loop comparison.** Torus loops not internal to the cylinder each meet the glued circle, so there are at most $2N$ of them. Internal loops survive the sphere closure. The matching action of H16 is the diagrammatic gluing, so $\langle P_0,\hat wP_0\rangle=\delta^{\ell_S(w)}$.
- **Separation.** $\Pi$ kills every non-null walk. $B$ and $\hat B$ are images of one formal sum of sequences, so the trace bound applies termwise. $M$ is primitive because every circular matching has an adjacent pair. Strict monotonicity of the Perron root needs irreducibility of the larger matrix, which $M^N$ has.

## Corrections to the brief

1. *Winding sectors.* The brief separated winding sectors. The argument needs only the complement of the null block, which is invariant. Free homotopy classes play no role.
2. *Torus exponent.* The brief offered turning angles or combinatorics. The study uses Gauss–Bonnet on each region in the flat metric, which handles every topology at once.
3. *Constant.* The step $\delta^{\ell_T}\le\delta^{2N}\delta^{\ell_S}$ needs $\delta\ge1$. This holds for any graph with an edge and is now stated.
4. *Positivity.* Strict positivity of $\Omega$ on null walks follows from irreducibility of the null block. The surjectivity of H19 Step 3 is used for connectivity, not for positivity.
5. *Fallback.* The proposed norm bound by cap–cup cancellation is not needed and is omitted.

## Attempts to break it

- *Double edges.* Two parallel edges make a non-null walk of length two. It is annihilated by both caps and sits at eigenvalue zero, below $\rho=2\delta$.
- *Long cycles.* On $C_{2m}$ with $2N<2m$ there are no non-null walks and the claim reduces to Step 2.
- *Odd essential loops.* A word closing to one essential loop would need an edge from a vertex to itself. Bipartiteness excludes it and the term is zero.
- *Positive sign.* Step 4 compares spectral radii, which for $+L$ is the wrong end of the spectrum. Nothing is claimed.

## Diagnostics, not proofs

Floating point, dense matrices. Double edge, $C_4$, $C_6$, $K_{2,3}$ and a theta graph at $2N=2,4,6$. The null block was flip-connected in both sectors, its top equalled $\rho(M)$ and the top of the complement was strictly smaller. At $2N=6$ these tops were $5+\sqrt5$ for the double edge and $4$ for $C_4$, against $5+\sqrt{13}$. The bound of Step 3 held on at least 100 random words, with worst ratio below $0.3$. At $2N=6$ the double edge, $C_4$, $K_{1,4}$, $K_{2,3}$, $K_{1,6}$ and a triple edge with a pendant were also diagonalised in each sector. $\Omega$ vanished off null walks to $10^{-16}$, and word expectations agreed to $10^{-10}$ between the double edge, $C_4$ and $K_{1,4}$ and between $K_{2,3}$ and $K_{1,6}$. A run at $2N=8$ was abandoned for time.

## Not checked or not claimed

- Any literature on height models on graphs with cycles. Novelty is not assessed.
- A uniform gap between the null block and its complement.
- Non-bipartite graphs, the positive sign and observables that are not words.

## Integration check

The proof uses the negative sign only through Perron–Frobenius. It reuses H16 Steps 3–5 and H19 Step 3 and adds Steps 2–4. G4 is accepted.

## Integration check

Astra checked the two-loop conventions, including the empty complement of the null block. For the Gauss–Bonnet step one can choose semicircular turns and straight vertical segments before gluing. A cup or cap then contributes signed turning $\pm\pi$ on either incident side. Every loop already closed in the open cylinder persists in both closures. The gluing metric on multigraph paths needs one edge choice per loop, checked explicitly in [the finite tests](../../tests/test_general.py). G4 is accepted.
