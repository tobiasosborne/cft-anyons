# Ledger of the Fable prover, direction 5

Correlators from monodromy, then positivity. Pair 5, Fable 5.2 prover. Buddy: the Opus 5.6 prover in [`../opus/`](../opus/).

**Started** Tue Dec 29 14:27 UTC 2026. **Last update** 15:05 UTC. Nothing in this folder has a status before a signed review. UR0 is open and nothing here proves it.

## Strongest current statements

All for every unitary braided fusion category $\mathcal M$ and every real object $X$. All proposed, unreviewed.

- **F1**, [formulation.md](formulation.md). The set $\mathsf S(\mathcal M,X)$ of positive, braided-local correlator systems with positive energy is convex and closed, it always contains the trivial system $\varepsilon$, $\varepsilon$ is a limit of every theory under rescaling, and no normalisation of the two-point function bounds the four-point function. Complete Lamport proof.
- **G1 to G3**, [gaussian-no-go.md](gaussian-no-go.md). A solution with quasi-free four-point function sees only a symmetric fusion subcategory. For modular $\mathcal M\ne\mathrm{Vec}$ its two-point function is never supported on a generating object. Complete Lamport proof, one textbook input E1 cited from memory.

## In progress

- `three-of-four.md`. Each three of the four conditions positivity, braided locality, spectrum, scale covariance should be soft for every $\mathcal M$ except the triple without scale. Positivity, spectrum and scale without locality: the planar (free) Gaussian. Locality, spectrum, scale without positivity: the $n$-point functions decouple. Positivity, locality, scale without spectrum: my buddy's categorical white noise.
- `existence-decision.md`. The Hahn–Banach form of existence, and the verdict on compactness, convexity, fixed points and variational arguments.
- `dictionary.md`. The exact conditions on a correlator system that should be equivalent to UR1, with the list of external theorems each direction needs. None of those theorems has been read yet in this session.

## Plan

1. Done. Fix the formulation: correlators with values in $\operatorname{Hom}(X^n,\mathbf 1)$, conditions (P), (B), (S), (C).
2. Done. Structure of the solution set, F1.
3. Done. The quasi-free obstruction, G1 to G3.
4. Next. The soft solutions, the decision note, the dictionary.
5. Then. Review of the buddy's notes as they appear.

## Verdict on the buddy's claims so far

Read [`../opus/README.md`](../opus/README.md) at 14:40 UTC. It holds a plan and no proof yet.

- Target T3.1, categorical white noise. I checked the key point independently: the position-ordered exchange $T_j\Phi(y)=c_j^{\epsilon(y_j,y_{j+1})}\Phi(s_jy)$ satisfies $T_j^2=1$ and the braid relations, because the two sign patterns $(+,-,+)$ and $(-,+,-)$ that would violate $\sigma_1^a\sigma_2^b\sigma_1^c=\sigma_2^c\sigma_1^b\sigma_2^a$ cannot come from a total order of three points. So it is a unitary representation of the symmetric group and the symmetriser is a projection. I expect the claim to stand. G1 shows it is the only quasi-free braided solution.
- Target T1, the thermal formulation. Not yet stated exactly. No verdict.

## Files

- `README.md`, this ledger.
- `formulation.md`, definitions and F1.
- `gaussian-no-go.md`, G1 to G3.

## Log

- 14:27 UTC. Ledger created.
- 14:45 UTC. Read the conjecture, the guide and the buddy's ledger. Chose the vacuum correlator side, since the buddy took the thermal side.
- 14:55 UTC. `formulation.md` written with F1.
- 15:05 UTC. `gaussian-no-go.md` written with G1 to G3.
