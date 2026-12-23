# What bounds a slowly varying stretch of a local face?

*PR179 · 23 December 2026 · Claude Opus 5.6. [Programme](../../../PLAN.md#fixed-point-first) · [PR166](../diagonal-propagation/README.md) · [PR149](../transfer-readout/README.md) · [Claim register](../../README.md)*

**Question.** Deform a positive face, over an arbitrary unitary fusion category, by a small stretch that is odd under the quarter turn and varies slowly. [PR166 DP9](../diagonal-propagation/stretch.md#1-dp9-gaussian-domination-at-finite-size) bounds the modes of such a stretch by a deficit, the second variation for the uniform stretch minus that for the wave. It leaves open whether the scaled deficit stays bounded. What bounds it, and what follows for the correlations of the stretch?

**Answer.** On the plane, a second positivity. In reflections along the diagonals a turn-odd mark is anti-Hermitian, and this gives its pair function the sign opposite to the one along the axes. For a translation invariant functional with both kinds of reflection the deficit of the wave with momentum $K$ lies between $0$ and $3c_1|K|^2$, where $c_1$ is one nearest-neighbour correlation (SF2). The rescaled pair function then has a limit along all scales, $\beta\cos4\varphi/r^4$ off the origin, with one number $\beta\ge0$ (SF4). $\beta=0$ is not excluded.

On the torus the question of PR166 **stays open**. A normalised bound on uniform closed traces does not settle it by the arguments here (SF5), and on the square torus the second sign is lost through a half rotation (SF6).

**This is a conditional statement on the vacuum of the plane.** No functional with the four reflections and a nonzero $\beta$ is supplied. No fixed point, stress field, generator or time evolution is constructed.

**Review.** Acceptance and the hashes of all files are recorded only in the [review directory](../../reviews/reconstruction/stretch-field/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

| Output | Statement | Hypotheses |
|---|---|---|
| [SF1](plane.md#1-sf1-the-two-signs) | The pair function $c$ of the stretch of a $2\times2$ block has properties (C), a dihedral symmetry and two opposite signs in reflections along the axes and the diagonals. The mark has mean zero. | (F), (P) |
| [SF2](plane.md#3-sf2-the-deficit-on-the-plane) | $0\le D(K)\le3c_1\lvert K\rvert^2$ in every direction, without summability of $c$. The limits $\sigma,\sigma'$ of $D/\lvert K\rvert^2$ along an axis and along a light ray exist. | (C) |
| [SF3](plane.md#4-sf3-the-smeared-stretch-at-one-time) | A bound on the reflected form of a smeared stretch at one time, with the exponents of weight two and a constant independent of the scale. | (C) |
| [SF4](scaling.md#1-the-statement) | $n^2D(K/n)$ and $n^4c(n\,\cdot)$ converge along all $n$. Off the origin the second limit is $\beta\cos4\varphi/r^4$, $\beta=\frac{12}\pi(\sigma'-\sigma)\ge0$. If $c$ has an absolute second moment, then $\beta=0$. | (C) |
| [SF5](torus.md#1-sf5-the-bulk-pressure-and-envelopes) | The bulk pressure $\mathfrak f$ exists, is even in $\theta$ and is below every upper envelope. Every path has a constant upper envelope. | (F) |
| [SF6](torus.md#2-sf6-which-tori-give-the-signs) | Diagonal tori have the diagonal reflections and square tori those along the axes. If their pair functions of the stretch have one common limit, (C) holds for it. On the square torus the diagonal reading contains a half rotation, with the exact formula (10). | (F), in (ii) also the common limit |

The two scalar lemmas S and R are in [plane.md §2](plane.md#2-two-auxiliary-facts).

## Hypotheses

| Name | Content | Status |
|---|---|---|
| (F) | $F_\theta>0$ of class $C^2$ with $S(F_\theta)=F_{-\theta}$ for a unitary fusion category and a symmetrically self-dual $u$ | A choice of path, available for every category: for $F>0$ with $S(F)=F$ and Hermitian $G$ with $S(G)=-G$ take $F+\theta G$ for small $\theta$. $G=0$ is allowed and gives $c=0$ |
| (P) | A translation invariant functional on lattice marks, positive under the reflections along both axes and both diagonals, with a bounded pair function for the stretch | **Supplied.** PL3 of [PR149](../transfer-readout/plane.md#4-one-face-supplies-the-four-reflections) gives the positivities for translation invariant limits of its box functionals. Existence of such a limit and the bound are not derived |
| (C) | Three properties of one function on $\mathbb Z^2$ | Derived from (F) and (P) in SF1, or from a common limit of torus pair functions in SF6(ii) |

No heat bound, gap, decay of correlations, criticality, scale covariance or rotation invariance is assumed in SF1–SF4.

## Exact scope

- **Plane input.** SF2–SF4 are statements on functions with (C). The category enters through SF1 only.
- **Lattice and continuum.** SF2 and SF3 are inequalities on the lattice. SF4 is a limit in the sense of distributions away from the origin. No pointwise rate or decay of $c$ on the lattice is claimed.
- **Subsequences.** For a given $c$ the limits in SF4 are along all integers. The functional behind $c$ is supplied and may itself be a subsequential limit. Uniqueness of the functional, and of $\sigma,\sigma',\beta$ among different functionals, is not claimed.
- **Sign and size of $\beta$.** $0\le\beta\le\frac9\pi c_1$ is derived. $\beta>0$ is shown for no face. $c_1>0$ does not imply it.
- **Stationarity.** Mean zero of the stretch follows from the reflections on the plane. Differentiability of the pressure at $\theta=0$ is not shown.
- **Uniform stretch.** $\beta$ is a difference between two directions at nonzero momentum. That uniform stretches determine it is not shown.
- **Not a stress field.** SF4 concerns a two-point function on the vacuum. No smeared operator with a domain, no limit of several marks, no conservation law and no action on other marks is obtained. The mark is not identified with a density of the generator, and nothing is said about time.
- **Not a fixed point.** SF4 holds for every $c$ with (C), including those with $\beta=0$. It does not show that a network returns to itself under a change of scale.
- **Blocks.** SF2 is for blocks of four vertices, stretched on the even blocks. For single faces $D\ge0$ holds and the upper bound would need a positive diagonal row.
- **Charges.** The outputs concern neutral marks. Charged marks, the turned cone, the conditions of PR1 and PR0 are not addressed.

## Relation to earlier studies

- **PR166.** DP9 is a theorem on the torus at finite size, by Hölder's inequality in the axis readings. SF2 is a theorem on the plane, by the diagonal reflections. SF2 does not bound $\Delta_n(\kappa)$ of DP9. The [four gaps](torus.md#3-what-is-missing-between-the-plane-and-the-torus) between them are listed.
- **PR149.** SF4 uses Lemma T and one step of PL1, and repeats the argument of PL4(i) for a pair function. PL4(ii) assumes scaling under one factor. SF4 derives the scaling of the pair function from (C), including the possibility that the limit is zero.
- **PR151.** Its heat bound plays no role in SF1–SF4. SF5 separates it from a bound at each $\theta$.

## Background

Upper bounds on correlations in momentum space from reflection positivity go back to J. Fröhlich, B. Simon and T. Spencer, [Commun. Math. Phys. 50 (1976) 79–95](https://doi.org/10.1007/BF01608557). Their abstract states such a bound for nearest-neighbour ferromagnets. It is named for orientation and used in no proof. The literature was not searched further, and no claim of novelty is made.

## Failed attempts

These are not results.

- *Reverse Hölder on the torus.* No lower bound was found for a trace of products of rows $R_\theta$ with $R_\theta^*=R_{-\theta}$ at finite amplitude. Only the second order has a sign, and only with the reflections of SF1.
- *Complex amplitudes.* Bounds on closed traces for complex $\theta$ gave derivatives that grow with the size.
- *From the plane to the circle.* Reflection positivity bounds large volumes by small ones. The torus question needs the converse.
