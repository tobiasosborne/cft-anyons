# Review of `research/vacuum.md`

*Referee Opus 5.5, 14 December 2026. The study refereed the coordinator's arguments V1 and V2 and wrote them up. Every step was rederived from [fock.md](../fock.md), [four-tap.md](../four-tap.md), [collisions.md](../collisions.md), [lift.md](../lift.md) and [half-e8-lifts.md](../half-e8-lifts.md). Nothing in `archive/` was used. Astra 6.3 supplied the arguments, so this is a different-model review.*

## Verdicts

- **V1 (Proposition V1, items 1–5). Correct, with two hypotheses made explicit.** The coordinator's sketch holds as stated, given two conditions.
  - The gates must be occupancy-preserving. All gates in K7, W3–W7 and the collision gates are.
  - The half-braiding must be **unitary**. Centrality of $i_0$ alone gives $e(i_0\otimes1)=1\otimes i_0$. Sliding $p_0$, and hence $D_\lambda$, also needs $i_0^*$ central. That follows from $e^*=e^{-1}$ (Lemma 1). K7 and W7 assume unitarity, so nothing changes.
- **Corollary V1′ (no Reeh–Schlieder vacuum). Correct.** It is strengthened in two ways.
  - Factorisation holds at every finite level, for disjoint cell intervals, including adjacent ones. "Strictly separated" is needed only to put continuum patches on disjoint intervals at a common level.
  - The conclusion holds in every representation in which $\omega_\lambda$ is a vector state, because cyclicity for a local algebra forces that representation to be the GNS one. Nontriviality there comes from simplicity of $\mathfrak A_\infty$.
- **Theorem V2. Correct.** The constants are settled: support size at most $K2^m$, site distance at least $\delta2^m-1$, and $|c_m|\ge|c|/2$ eventually. The bound holds for all large $m$ in the subsequence, not only along a further subsequence. The physical correlation length may shrink at most like $1/m$.
- **Corollary V2′ (finite depth). Correct.** Exact light cones make the prefactor unnecessary. The result is $D_m\ge(\delta2^m-1)/(2\rho)$.
- **Remark V2″ (exact fixed points). Added in review, proposed.** It is a one-line consequence of the proof of V2 and is not unrelated: the V1 states are its simplest instances.

## Hypotheses checked

- *Positivity.* $\mathrm{Tr}_{\mathcal C}$ is a positive combination of matrix traces on multiplicity spaces, and $D^{1/2}\in\mathrm{End}(X^{\otimes N})$. So $\omega(T^*T)\ge0$. The state is faithful only for $0<\lambda<\infty$.
- *Infinite volume.* Compatibility under padding follows from multiplicativity and $\mathrm{Tr}\,D=Z$, and gives a state on the AF union. No infinite trace is taken.
- *Invariance under each embedding.*
  - Four-tap, braided: $\beta$ slides $D^{\otimes}$ by naturality in both variables.
  - Collisions: any unitary $U$ on $H\otimes H$ commutes with $\lambda^2\,1_{HH}$, and label mixing is harmless because $D$ is scalar on $H$.
  - K7 Haar with a half-braiding: the detail strand crosses $Y$ by $e_Y$, which uses naturality in $Y$ and Lemma 1.
  - W7: the shuffle crossings $e^{(m)}_X$ and $e_{E_Z}$ are composites of $e_Y$. The block lifts $T_u$ and the shift preserve $\hat N$.
  - Collars on the fine supports are removed by padding compatibility.
- *$\lambda=\infty$.* $\omega_\lambda(T)$ is a polynomial of degree $N$ in $\lambda$ divided by $(1+\lambda d_H)^N$. Its limit is $\mathrm{Tr}(q^{\otimes N}T)/d_H^N$, which needs $d_H>0$, that is, a nontrivial $\mathcal C$.
- *Convergence if and only if.* This uses only that the one-cell occupancy $\lambda d_H/(1+\lambda d_H)$ is a homeomorphism from $[0,\infty]$ onto $[0,1]$.
- *Lemma R.* It uses density of $\pi(\mathfrak B_1)\Omega$, commutation and the $*$-closure of $\mathfrak B_1$, and nothing else. For a von Neumann algebra form of (H3), strong density of the unital $*$-algebra $\pi(\mathfrak A_{\rm loc}(O_1))$ in its bicommutant gives the dense set. The union $\mathfrak A_{\rm loc}(O)$ is an algebra by the hull identity.
- *Simplicity.* Under padding every block reaches every block because $X$ has full support. The argument of K7′, Steps 2–3, applies, and injective limits of simple algebras are simple.
- *Half-$E_8$.* $d_x+d_y+d_t=\dim(12,1)=[13]$ is consistent with the H3 table, and agrees numerically at $9.3577$. Since $(12,1)$ is simple in the centre, $\mathrm{End}_{Z(\mathcal C)}(X)$ is $2$-dimensional, so the central weights are exactly the $D_\lambda$.

## Corrections to the coordinator's statement

- "Naturality plus central vacancy" also needs unitarity of $e$, as above.
- "Never nonzero connected correlations on strictly separated patches" holds already at every level, not only in the limit.
- V2's "$\ge\delta'2^m/(\dots)$" is stated with the explicit numerator $\delta2^m-1$, which covers hull conventions without a collar, such as Haar.
- The draft said "no fixed-site-only estimate is enough". A $\mathbb Z_2$ parity example of the obstruction is added and labelled as a diagnostic.

## Limitations

- V1 is about one family. It does not show that every $\alpha$-invariant state is a product. V2″ covers only exponentially clustering states.
- Lemma 1 is sufficient, not necessary. Weights that are not central, for instance on $t$ alone in half-$E_8$, are not shown to fail.
- No lattice model is shown to meet (H2)–(H5). Nothing about an actual CFT is used or inferred.
- The spherical-trace facts and the simplicity of inductive limits are standard and not page-checked.
- `local-net.md` (W8), cited in §5 for motivation only, is untracked and has no register row. No proof here depends on it.

**Integration check.** V2″ follows from the uniform estimate by applying it to the same pair on successive images. Exact invariance makes the covariance constant, while the separation grows exponentially in the refinement index. This checks the statement for positive hull distance. The final proposed diagnostic now distinguishes a single pair from the existential condition in V2.
