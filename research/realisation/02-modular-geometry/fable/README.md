# Ledger of the Fable prover, pair 2 (modular geometry)

Started 2026-12-29 14:26 UTC. Author: Fable 5.2. Nothing here has a status before a signed review by the buddy (Opus 5.6).

## Status in one line

In progress (last update 14:52 UTC by the clock; earlier time stamps in this file were guesses and too late). UR0 is **not** proved. Written and complete as they stand: [structure.md](structure.md) (Theorem S) and [automatic.md](automatic.md) (A0 to A4). Still to write: `obstructions.md` and the reviews of the buddy's two notes.

## Where the work stands

**Read and recorded** in [sources.md](sources.md): Guido–Longo–Wiesbrock (GLW), Kawahigashi–Longo–Müger (KLM), Longo's Connes-cocycle section (LKW). Bischoff's generalized orbifold paper (arXiv:1608.00253) is read in part (Theorems 1.3, 1.7 and 5.16, Propositions 2.2, 5.1, 5.5, Lemma 5.2) and still has to be entered in the source file with pages.

**Findings so far, to be written as notes with Lamport proofs.**

1. *The exact structure.* By GLW Corollary 1.7 a strongly additive conformal net is the same as a standard $+$hsm inclusion $(N\subset M,\Omega)$, with $M=\mathcal B(0,\infty)$ and $N=\mathcal B(1,\infty)$. By GLW's isotony argument (proof of Theorem 1.2, p. 7) a conformal subnet is the same as a von Neumann subalgebra $P\subset M$ carried into itself by every Möbius transformation that maps $\mathbb R_+$ into itself. With Bischoff's Theorem 1.7 this turns UR0 for $\mathcal C$ into: a standard $+$hsm inclusion of factors that is split with $\mu=1$, and one such subalgebra $P$ of finite index whose category of $\alpha^+$-induced endomorphisms is $\mathcal C$. Planned file `structure.md`.
2. *Modular covariance selects nothing.* By LKW Propositions 1.1, 1.3, 1.4, for **every** faithful normal state $\omega$ on an infinite factor $M$ and every finite-index endomorphism $\rho$ there is a two-variable cocycle with $\operatorname{Ad}u(\rho,t)\cdot\sigma^\omega_t\rho\,\sigma^\omega_{-t}=\rho$. So the requirement that the modular group of one algebra be compatible with the category holds for every state. The category does not see the vector through a single algebra. Planned file `automatic.md`.
3. *Consequences inside a net* (own lemmas, proofs to be written). (a) An endomorphism of $M$ trivial on $\mathcal B(0,a)$ for one $a>0$ is inner equivalent to one trivial on $\mathcal B(0,a')$ for every $a'>0$, by item 2 and Bisognano–Wichmann. (b) Junction criterion: $\rho\in\operatorname{End}(M)$ is inner equivalent to an endomorphism trivial on $\mathcal B(0,1)$ iff $x\otimes y\mapsto x\rho(y)$ on $\mathcal B(-\infty,0)\odot\mathcal B(0,1)$ extends to a normal representation of $\mathcal B(-\infty,1)$.
4. *Three levels for $\mathcal C\subset\operatorname{End}(M)$.* L0, an abstract embedding, always exists and is unique up to conjugacy (Popa's theorem as quoted in KLM p. 25, not read in the original). L1, every object localisable away from the boundary point (a soliton). L2, a local action with fixed-point subnet, which is UR0′. The analytic content of UR0 sits in L1 and in the step from L1 to L2, not in modular covariance.
5. *Obstructions.* (a) Uniqueness always fails: a solution tensored with a holomorphic net is a solution on the same subfactor data. (b) The isomorphism class of the two-interval inclusion does not detect whether the representation category is a centre (for pointed categories it is a crossed product by an abelian group, whatever the quadratic form). (c) For a holomorphic net every finite-index endomorphism of an interval algebra that is trivial near both ends is inner (KLM Corollary 32 after extension to a DHR endomorphism), so the category has to reach an endpoint. Planned file `obstructions.md`.

## Files

- `README.md` this ledger.
- [sources.md](sources.md) statements read in the source, with pages.
- [structure.md](structure.md) Theorem S: UR0′ for $\mathcal C$ iff an S-structure exists. Proposed, unreviewed.
- [automatic.md](automatic.md) A0 to A4 and the three levels L0, L1, L2. Proposed, unreviewed.

## Open gaps

- UR0 itself.
- Whether L1 is always achievable for some or every holomorphic net, and whether a fusion category of finite-index solitons of a holomorphic net automatically has a fixed-point subnet. Not decided.
- All notes above still have to be written and then reviewed.

## Verdict on the buddy's work

Not yet read.
