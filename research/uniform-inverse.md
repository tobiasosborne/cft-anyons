# Can one lattice prescription realise both chiral and full conformal nets?

*18 December 2026. L94, by GPT-6.3 Astra. Consolidation of the [vacuum construction](rational-time-zero.md) and its chiral case. [Review](reviews/uniform-inverse.md).*

> Every completely rational CFT (chiral or full, with trace-class heat) whose sectors realise $Z(\mathcal C)$ is an operator-algebraic scaling limit of local lattice models on fusion rings of $\mathcal C$, by one uniform prescription.

Here is the precise vacuum statement behind this formulation. The continuum net and dynamics are inputs. The same choice of carrier and the same vector construction work for both inputs. A separate chiral theorem also realises all the sectors at punctures.

## 1. The common vacuum theorem

**Inputs.** Let $\mathcal C$ be a unitary fusion category. Give a nontrivial irreducible conformal net in its vacuum representation on a separable Hilbert space $H$, with vacuum $\Omega$ and a unitary braided identification of its Doplicher–Haag–Roberts (DHR) sectors with $Z(\mathcal C)$ in the chosen orientation. Use either of the following inputs.

- **Chiral.** A positive-energy completely rational chiral net on the circle as in [L62 §§1–2](chiral-cells.md), with local diffeomorphism implementers. Write $B(I)$ for the algebra on an arc $I$, and $D$ for the rotation Hamiltonian.
- **Full.** A positive-energy two-dimensional conformal net on the cylinder, covariant under the two lifted Möbius groups. Write $B(I)$ for its time-zero diamond algebras and $D$ for its generator of cylinder time. Require the hypotheses of [L76 §1](rational-time-zero.md), including the two commuting positive light translations with the indicated half-sided wedge inclusions.

In both cases use the interval and covariance assumptions of [L38 §1](net-junction.md) with **finite** two-interval index in place of equation (1). Thus the interval factors are type III with cyclic separating vacuum, inner continuity, strong additivity, split and single-interval Haag duality. There are local spatial diffeomorphism implementers and genuine vacuum-preserving rotations of period one turn. Use [L40 §1](net-finite-bins.md) with $D\ge0$ commuting with these rotations, $\ker D=\mathbb C\Omega$ and $\operatorname{Tr}_H e^{-tD}<\infty$ for every $t>0$. This is a heat assumption on the actual vacuum space of the supplied theory, including its extension fields in the full case.

**Output L94.** There is a fixed site $Y$ from $\mathcal C$ and an increasing sequence of neutral fusion rings
$$
     K_k=\operatorname{Hom}_{\mathcal C}(1,Y^{\otimes M_k})
$$
with local Hermitian Hamiltonians $H_k$, unital local embeddings of observable algebras and intertwining isometries of states. The terms have range $O(\log M_k)$ in sites, hence vanishing angular range. The construction permits sparse sizes, growing coupling strengths and a translation period of one coarse cell.

Let $j_k:K_k\to\mathcal G$ be the Hilbert limit inclusions, $\sigma$ the representation of the observable limit and $\mathcal M(I)$ the von Neumann algebra of the eventual inner supports of [L42 §3](net-vector-limit.md). There is an isometry $J:H\to\mathcal G$ with $P=JJ^*$ such that for every $t>0$ and every proper open arc $I$,
$$
 \begin{aligned}
 j_k e^{-tH_k}j_k^*&\longrightarrow J e^{-tD}J^*
                                      &&\text{in trace norm},\\
 \sigma(e^{-tH_k})&\longrightarrow J e^{-tD}J^*
                                      &&\text{strongly},\\
 J^*\mathcal M(I)J&=J^*(\mathcal M(I)\cap\{P\}')J=B(I).
 \end{aligned}
$$
In $\sigma$ use the full stage family associated to $H_k$. The physical space is $P\mathcal G=JH$. On it both real-time evolutions converge strongly, locally uniformly in time. Fixed ordered products of the reducing representatives converge with adjoints, and for full nets the time translates of the recovered interval algebras generate the supplied double-cone algebras.

**⟨1⟩1.** One site rule supplies the neutral carrier for both inputs.

**Proof.** In [L48 §1](universal-site.md) take $X$ to be the sum of all simples, using two copies of the unit for the trivial category. Take $Y=F I_{\mathcal C}(X)$ for the forgetful functor $F:Z(\mathcal C)\to\mathcal C$ and its left adjoint $I_{\mathcal C}$. L48 gives a central vacancy and unbounded unit multiplicity, exactly the carrier requirements of [L41 §1](net-vector-lattice.md).

**⟨1⟩2.** Both inputs supply the initial vacuum isometry required for the same refinement.

**Proof.** The full case is [L76 §§2–3](rational-time-zero.md). In the chiral case take the positive line translations on the first ray and the identity on the second. Positive shifts carry the right half-line into itself, and the second inclusion is equality. This is the trivial-ray case of [the L76 review](reviews/rational-time-zero.md) and the vacuum choice of L62 §2. Both use a conjugate sector in a single cell to obtain the vacuum at the reference partition. The remaining local charts and gates are those of L38 §§2–4.

**⟨1⟩3.** The prescribed finite lattice data exist and satisfy both comparison estimates in [L42 §1 (1)](net-vector-limit.md).

**Proof.** Use the vacuum isometry of step 2 in [L39 §2](net-random-cuts.md). The cyclic approximants of [L40 §§1–4](net-finite-bins.md) apply by the spectral assumptions. On the site of step 1 use [L41 §§1–4](net-vector-lattice.md). Its equations (2)–(3) give the heat comparison with the finite spin energy and the exact intertwining. L40 (4) and its complementary heat estimate give the summable vector errors and heat errors of L42 §1. With $M_k=m_N N$ the range is at most two consecutive blocks of $m_N=O(\log N)$ sites. L41 §4 gives summable angular collars.

**⟨1⟩4.** Both heat assertions, the vacuum and local algebra identifications, and the time and product assertions hold.

**Proof.** L40 (5) with the lifts of L41 §2 gives [L42 §1 (2)](net-vector-limit.md) on slightly enlarged arcs. Step 3 and the full-family lower bound of L42 §2 give both limits in L42 (3)–(4) and identify $\mathcal G$ as the vacuum GNS space with vacuum $J\Omega$. The limiting heat has support $P$. L42 (5) gives the displayed interval equality. Apply [L57 §§1–2](physical-time.md) to the same comparison and lower bound. On $JH$ the reducing representatives implement their compressions under ordinary multiplication. For unrestricted fixed bounded observables, L57 §3 instead gives the product after an independent vanishing time average at each insertion.

**⟨1⟩5.** In the full case, every double-cone algebra is generated by time translates of time-zero algebras whose translated diamonds lie inside the cone.

> **⟨2⟩1.** Write the cone as $O=gO_I$, where $O_I$ is based at time zero. Its algebra is generated by images of arbitrarily small time-zero subdiamonds of $O_I$ with closures inside $O_I$.
>
> **Proof.** Use the two Möbius actions and [W36 Lemma 6](dimer-conformal.md) for the geometry. Exhaust $I$ by inner intervals. Subdivide each such interval into arbitrarily small intervals, recovering its algebra by repeated strong additivity. Use inner continuity and covariance by $g$.
>
> **⟨2⟩2.** For each fixed inner interval, a sufficiently fine subdivision makes every moved subdiamond fit compactly in an equal-width box inside $O$.
>
> **Proof.** Work in a lifted box for $O$. The image of the closed inner diamond has positive clearance from its boundary. The two lifted maps are uniformly continuous there on the original compact coordinate intervals. Make both moved side lengths less than one quarter of the clearance. Enlarge the two sides slightly to the same length inside the box. Such a box is a time translate of a time-zero diamond by the null coordinate formula in [W36 Proposition 8](dimer-conformal.md).
>
> **⟨2⟩QED.** The first two substeps give one inclusion by isotony. The reverse inclusion is isotony on the translated diamonds. Step 4 supplies their algebras and the physical time used in those translations.

**⟨1⟩QED.** Steps 1–4 give the same prescription for the two vacuum inputs. Step 5 recovers the full spacetime net. This is generation in the limit and makes no microscopic support claim for an evolved lattice observable.

## 2. What depends on the sector identification?

The neutral construction uses copies of the unit and works even without the centre identification. With the identification, the recovered vacuum net has the specified representation category. L94 assigns no nontrivial full-theory sector to a particular lattice puncture.

For a matching chiral net with heat traces in **every** simple sector, [L49 §1](chiral-realisation.md) gives simultaneous interval representations with one interaction at all punctures under Möbius covariance. With local diffeomorphism covariance, [L68](chiral-vector.md) also gives the vector and real-time conclusions at the punctures, with the joint interval equality on reducing representatives. [L75 Proposition 2.2](categorical-full.md) verifies the time-zero conditions for full nets specified by the stated chiral extension data. [A22.1](static-limit.md) gives a clock-free option for the neutral construction.

The existence of a matching conformal net for an arbitrary centre and the [selection of fixed interactions from categorical data](../PLAN.md#direct-reconstruction-conjecture) are separate questions.
