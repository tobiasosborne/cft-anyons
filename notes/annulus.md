# What an annulus can test

*Reading note, 14 December 2026*

Which finite measurements can fail if a lattice family is meant to realise both the radial and the angular action of a round annulus? For each one we say what a pass certifies and where it stops. The [register](../research/README.md) records the status and scope of each study cited here. None of them is a theorem about a lattice model.

## The target

Fix real lifted weights $h_i,\bar h_i\ge0$ for the fields we hope to see. Put $\Delta_i=h_i+\bar h_i$ and $s_i=h_i-\bar h_i$ after vacuum subtraction. These weights are extra data. The category does not supply them and nothing assumes that a CFT exists.

A twist $\theta_z$ in the quantum double fixes $e^{2\pi is}$ and so fixes the spin $s$ modulo one. It does not fix $h$. For a chiral sector the twist fixes the lowest $h$ modulo one, which is a separate statement. Equal twists can accompany different weights, so we infer no primary level from a twist ([target study](../research/annulus-target.md)).

We ask for one common Hamiltonian, with one velocity and one vacuum subtraction for every sector, and we fix any field normalisation before looking at spectra. Positivity of the rescaled energy in every sector is a further hypothesis, not a consequence.

## The ring and its seam

Let $z=(a,e)$ be a simple object of the double and $Fz=a$ its image under the forgetful functor. Take $K_{z,N}=\operatorname{Hom}(Fz,Y^{\otimes N})$ for a site $Y$. Bending one cell round the puncture through the half-braiding $e$ is unitary. Let $U$ be its inverse, the positive rotation by one cell to the right. Then
$$U^N=\theta_z=e^{2\pi is_z}\,1,$$
exactly, with no braiding on the site category ([A1 and A2](../research/annulus-lattice.md)). A Hamiltonian built from translates of one bond commutes with $U$. Its heat semigroup $e^{-tD_N}$ and the powers $U^l$ then form one commuting family, where $D_N$ is the rescaled energy above the common vacuum value.

At finite $N$ the angles are the multiples $2\pi l/N$, and no continuous angle exists. The momentum projection $\Pi_{s,N}$ is an exact Fourier filter onto $U=e^{2\pi is/N}$, and it aliases $s$ with $s+kN$. We do not claim that $U$ converges to the continuum rotation, and only the seam is exact.

## Three widths

Let $V_N$ map an $n$-dimensional space into the ring space. Its columns are prepared independently for each hoped-for primary, for instance as local insertions on the ground vector with a normalisation fixed in advance. Neither $V_N$ nor its normalisation may depend on the spectrum. Fix a collar $b>0$ and a step $t>0$, and put
$$X=e^{-bD_N}\Pi_{s,N}V_N,$$
$$A=e^{-tD_N},$$
$$\Lambda=\operatorname{diag}\big(e^{-t\Delta_i}\big).$$
The three amplitudes
$$M_j=X^*A^{j}X\qquad(j=0,1,2)$$
belong to annuli of widths $2b$, $2b+t$ and $2b+2t$. They converge to $G,\ G\Lambda,\ G\Lambda^2$ for some $G>0$ exactly when $M_0\to G$ and the residual $R=AX-X\Lambda$ tends to zero ([A3](../research/annulus-test.md)). The residual is an exact combination of the amplitudes,
$$R^*R=M_2-M_1\Lambda-\Lambda M_1+\Lambda M_0\Lambda.$$
The conclusion propagates to every positive width and to energy windows around each $\Delta_i$.

A Gram matrix alone, one ratio or a normalisation chosen from the spectrum can each pass falsely (A4). A descendant passes too. The test shows concentration of energy for a state prepared at the puncture, and it says nothing about highest weight.

A point insertion on the ring is a different object. In an exact CFT its spin-$s$ part is a tower of translation descendants,
$$F(t)=\sum_{n\ge0}c_n\,e^{-t(\Delta+2n)}$$
which equals
$$F(t)=e^{-t\Delta}\,{}_2F_1(2h,2\bar h;1;e^{-2t}),$$
where $c_n=a_n(h)a_n(\bar h)$ and $a_n(h)=(2h)_n/n!$. It has a single level only if $h\bar h=0$, so a rank-one fit to three widths wrongly rejects it. Convergence along an arithmetic progression of widths fixes the low-energy spectral measure instead, one level of the tower at a time ([A5](../research/annulus-fields.md)).

## Two widths

Take a probe $v_N$ with its normalisation fixed in advance, not collared, and put $V_N=\Pi_{s,N}v_N$. Let $\mu_N$ be the spectral measure of $D_N$ in $V_N$ and
$$M_N(b)=\int e^{-bE}\,d\mu_N(E).$$
If $D_N\ge0$ on the block then for every $\tau>0$ and $E_*>0$, with $q=e^{-\tau E_*}$,
$$\mu_N([0,E_*])\ \ge\ \frac{M_N(b+\tau)-q\,M_N(b)}{1-q}$$
([A6](../research/annulus-fields.md)).
Suppose $M_N(b)\le B$ and $M_N(b+\tau)\ge m>0$ for all large $N$. Choose $E_*>\tau^{-1}\log(B/m)$. The right side then stays above a positive constant, so a fixed share of the probe lies at bounded rescaled energy. No target exponent enters.

This is a sufficient test. A failure at one pair of widths proves nothing, since a thin collar or a wrong power of $N$ in the normalisation can fail an exact CFT. The normalisation must be fixed first, because a family rescaled after the fact can show any signal. A pass is not a primary field, a sector or a correlation function.

It does address a gap in [G8](../research/construction.md). That theorem bounds the norm of the new local excitation from below, with no condition on where its weight sits. A family with all of the weight at energies of order $N$ satisfies it and has no continuum field. Bounded $M_N(b)$ together with positive $M_N(b+\tau)$ excludes that case.

## Vacua across scales

Let an isometry carry the ring of $N$ cells into the ring of $2N$ cells and conserve the occupied count exactly. The occupied fraction then halves. The negative uniform Temperley–Lieb vacuum cannot follow. Adjacent vacancy projections meet at an angle fixed by the loop weight $d>1$, so its occupied fraction lies between $\tfrac12(1-d^{-1})$ and $\tfrac12(1-d^{-2})$ at every size. The gap $g=(1-d^{-1})^2/4$ does not depend on $N$, and the squared overlap of the two vacua is at most $1-g^2$ ([A7](../research/annulus-vacuum.md)). For half-$E_8$ this is $g\approx0.062$ and a bound of $0.9962$. Extra occupied cells relax it, and overlap near one needs about $0.12$ per coarse cell here.

Number-changing maps escape A7, so A8 asks a second question. Take block maps $V_N=W^{\otimes N}$ for a morphism $W\colon Y\to Y^{\otimes2}$. The seam is respected, $V_NU=U^2V_N$, and an exact residual decides whether packets converge across scales, because same-level Gram matrices cannot. Summable relative residuals give nonzero Cauchy limits. The vacuum fails this test. Suppose the four-strand algebra equals the cup algebra, with a nonzero projection $f_4$ onto the common kernel of the caps on two cells. Then $f_4W=0$ for every such $W$, while the fine vacuum keeps weight $w_N$ on $f_4$ at an aligned pair, with $w_N$ bounded below uniformly in $N$ by G8. So $|\langle\Omega_{2N},V_N\psi\rangle|^2\le1-w_N$ for every unit $\psi$, even when the number changes ([A8](../research/annulus-gluing.md)). For half-$E_8$ the constant is tiny, $6\times10^{-47}$, and still independent of $N$.

Both results concern whole rings, independent blocks and unit vectors, with $z=1$ in the second. Collared normalised vectors, other GNS representations and states pulled back to fixed coarse observables are untouched, so the route through [OAR](../research/oar.md) stays open.

## Channel weights and geometry

Could lifted weights $\Delta_c$ be attached to fusion channels directly, by attenuating each channel with $e^{-t\Delta_c}$? Attenuating one internal edge disagrees across a rebracketing by at least $\big(\sum_cp_c(1-e^{-t\Delta_c})^2\big)^{1/2}$ in norm, where $p_c$ is the share of the channel $c$ ([A9](../research/annulus-local.md)). Weights that are consistent telescope. In a pointed category they are coboundaries $g(c)/(g(a)g(b))$, and in every finite unitary fusion category the same holds for positive natural weights obeying rebracketing exactly, whatever the multiplicities ([A13](../research/annulus-cocycle.md)). Only the endpoints are paid, so no interior exponent survives. For the half-$E_8$ site, fine-bond weights give back the negative cup chain and the exponent is a velocity ([A10](../research/annulus-local.md)). So a channel weight must come from geometry, from sewing that changes the moduli, and we keep the annulus geometry. A13 is the vanishing of Davydov–Yetter cohomology in explicit form and claims no novelty.

## The inverse direction

Fix independent cap packets $X$ and rates $\Delta$ before the couplings $b$. The generator residual $Y=D(b)X-X\Delta$ is affine in $b$, so its norm is a convex quadratic, and the energy floor is a matrix inequality. A common $b$ for all dyadic sizes needs every finite list of sizes to be jointly feasible (A11, [study](../research/annulus-inverse.md)). A small $Y$ controls the heat kernel at every width and whole-cell shift, while first moments alone do not.

The three-width residual is equivalent to the resolvent residual $\|(1+D)^{-1}Y\|$ ([A12](../research/annulus-resolvent.md)). Equivalence with a weighted residual that is affine in $b$ needs a graph comparison, an operator-norm bound against a preconditioner fixed before the fit. Whether a fixed local change of couplings stays within one such ball uniformly in $N$ is open. The form residual $\|(1+D)^{-1/2}Y\|$ avoids the preconditioner. With caps prescribed independently of $b$ and one common density, a Schur complement cuts it out by one block-matrix inequality: the matrix with diagonal blocks $1+D$ and $S$ and off-diagonal blocks $Y$ and $Y^*$ is positive, with $\operatorname{tr}S\le\eta^2$ for an auxiliary $n\times n$ block $S$, so it is convex in $b$ with the weight $1+D(b)$ itself. Along bounded Gram matrices it vanishes exactly when the bounded-width annulus residual and the first energy moments $\langle x_i,(D-\Delta_i)x_i\rangle$ vanish, and it sits strictly between the annulus and the generator residual ([A14](../research/annulus-form.md)). A preselected vacuum column contributes almost nothing to it, which hides a strong input rather than giving evidence. This is a convex criterion, not a model. The caps are not constructed, no coupling is shown feasible for any model, and nothing here proves that a density meeting these conditions exists.

## What to do next

The annulus does not construct criticality. It supplies measurements that can fail. I judge the bounded, spin-resolved two-width survival test of the G8 fields a high-value next test. I would run it in parallel with [R20](../research/local-tests.md) and with state consistency across scales. R20 checks the two vacuum targets of the stress tensor, A7 and A8 check the vacua across scales, and the annulus is the one that probes fields.

The explicit measurement is as follows.

1. Predeclare a smeared extra field, such as a G8 direction, and subtract its vacuum component so that it is orthogonal to the vacuum.
2. Fix its power of $N$ and its spin before computing any spectrum, and project onto that spin with the exact filter.
3. Show that $M_N(b)$ is bounded and $M_N(b+\tau)$ is bounded away from zero, uniformly in $N$, with $D_N\ge0$ on the block. This implies weight at bounded rescaled energy.

One failed test is inconclusive. It sets no new central charge and is no evidence about Koo–Saleur modes. A pass hands the real work back to the Virasoro and locality estimates. The [gluing](../research/annulus-gluing.md) and [local](../research/annulus-local.md) studies mark how far that hand-back can be avoided.

Back to the [overview](overview.html).
