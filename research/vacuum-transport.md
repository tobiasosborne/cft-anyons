# Can we check chiral propagation just on the vacuum?

*18 December 2026. R29, by GPT-6.3 Astra. [Review record](reviews/vacuum-transport.md).*

**Question.** The limiting stress modes in [R2](transport.md) have prescribed energy transfer on a common invariant domain. Can we recover both the domain and that transfer from weak one-mode data on the ground, also in charged sectors?

**Idea.** A bounded operation commuting with an arc can be carried to finite size in the exact commutant of a slightly smaller arc. This lets a weakly convergent field pass through it as a form. The commutant applied to the vacuum fills the entire component under study. Compare a translated field with the field smeared at the translated position.

## 1. Weak locality and uniqueness

**Inputs.** Use the uniform cups and buffered crossings of [A48 §§2–3](charged-heat.md), $\mathcal D>1$, and a fixed joint extraction as in [A68](charge-support.md), one copy per simple puncture. On $H_{\rm all}=\bigoplus_z H_z$ let $\mathcal A(I)$ be the joint neutral word algebra of the proper open arc $I$. Let $P$ be the neutral vacuum projection of [A66.3](arc-cyclicity.md), $\widehat P$ its joint lift and
$$
     G=\widehat P H_{\rm all},\qquad M(I)=\mathcal A(I)|_G,\qquad
     H=\lambda\bigoplus_z D_z\big|_G,\qquad \lambda>0.
$$
The commutant $M(I)'$ is always taken **on $G$**. Use inner products linear in the second slot. Let $\Omega$ be the unit ground and $\mathcal V$ the algebraic span of energy eigenvectors in $G$. Write $V_N$ for the ordered comparison into the joint finite space $K_N$.

For $s=+1,-1$, take self-adjoint joint neutral word actions $\ell^s_{j,N}$ supported within $r_N=o(N)$ cells of $j$, the same coupon in every puncture, and real scalars $a^s_N$. Put
$$
 L^s_{m,N}=\sum_{j\in\mathbb Z/N}e^{2\pi i smj/N}\ell^s_{j,N}
                     +\delta_{m,0}a^s_N1 .
$$
Assume the following bound on the **full finite outputs**, with fixed $b\ge0$. For every $\xi\in\mathcal V$ there is $C_\xi$ such that
$$
            \|L^s_{m,N} V_N\xi\|\le C_\xi(1+|m|)^b
                  \qquad(m\in\mathbb Z,\ s=\pm1,\ \text{all }N).       \tag{1}
$$
Call a weak mode limit the simultaneous weak limits in $G$ of $(V_N|_G)^*L^s_{m,N}V_N\xi$ on $\mathcal V$. Denote them by $L^s_m\xi$. For a smooth function $f(x)=\sum_m\hat f_m e^{2\pi i mx}$ put $L^s(f)=\sum_m\hat f_m L^s_m$ and use the same definition at finite size. Its spatial support convention is $s\operatorname{supp}f$ in turns.

**Output R29.1.** Every subsequence has a further weak mode limit. For each limit, $(L^s_m)^*\supset L^s_{-m}$ on $\mathcal V$. Write $X=L^s(f)$ with $f$ real and $s\operatorname{supp} f\Subset I$. Then for all $Y\in M(I)'$ and $\eta,\xi\in\mathcal V$,
$$
                     \langle X\eta,Y\xi\rangle
                       =\langle\eta,YX\xi\rangle .                     \tag{2}
$$
$X$ has a closed symmetric extension affiliated with $M(I)$. Any two weak mode limits agreeing on $\Omega$ agree throughout $\mathcal V$.

**⟨1⟩1.** $H$ is well defined, nonnegative, with finite-dimensional energy spaces spanning densely, and $M(I)'\Omega$ is dense in $G$.

**Proof.** By A66.3 and A68.1 the central lift is fixed by small time translations inside a larger arc, hence by all times. Use A48.2–3 for the spectrum. A68.3 step 3 gives $\overline{\mathcal A(I)'\Omega}=G$. Since $\widehat P$ is central in $\mathcal A(I)$, restriction gives the assertion.

**⟨1⟩2.** Weak mode limits exist after subselection, with the adjoint relation and the bound (1) on the limit. The smeared compressions converge weakly on the same vectors.

**Proof.** The comparisons are contractions. Use a countable orthonormal energy basis, weak compactness on bounded balls and diagonal extraction over the two signs, modes and basis vectors. Take adjoints as matrix entries and use lower semicontinuity of the norm. Rapid Fourier decay and (1) give absolute convergence on each vector and uniformly small tails, also before compression. The finite smear is the sum with weights $f(sj/N)$ plus the scalar $\hat f_0 a_N^s$.

**⟨1⟩3.** Equation (2) holds.

> **⟨2⟩1.** Choose an open arc $O$ with $s\operatorname{supp}f\Subset O\Subset I$. Every $Y\in M(I)'$, extended by zero off $G$, has uniformly bounded representatives $Y_N$ commuting with the finite word algebra of $O$, with adjoints on all physical inputs.
>
> **Proof.** The extension commutes with $\mathcal A(I)$. The subsequential weak compressions of bounded words in $O$ belong to $\mathcal A(I)$ by [L83.3 (5)](local-time-limit.md), using an intermediate basis region. Apply [L78.3 (4)](local-reconstruction.md) to their finite commutants, as in A68.3 step 2. This applies on every further subsequence by the two sides of L83.3 (5).
>
> **⟨2⟩2.** Write $X_N=L_N^s(f)$. For all sufficiently large $N$,
> $$
> \langle X_N V_N\eta,Y_N V_N\xi\rangle
>                  =\langle Y_N^* V_N\eta,X_N V_N\xi\rangle .
> $$
>
> **Proof.** The non-scalar summands of $X_N$ are in the word algebra of $O$ by the support clearance. Use self-adjointness and ⟨2⟩1.
>
> **⟨2⟩QED.** Replace the bounded representatives on their inputs by $V_NY\xi$ and $V_NY^*\eta$ respectively, at a cost tending to zero by (1) and ⟨2⟩1. Take the weak limits of step 2.

**⟨1⟩4.** There is an affiliated closed symmetric extension of $X$.

**Proof.** On finite sums of $Y\xi$ with $Y\in M(I)'$, $\xi\in\mathcal V$, prescribe $Y\xi\mapsto YX\xi$ linearly. Equation (2) with $Y_1^*Y_2$ shows symmetry of this prescription on pairs of sums. A zero input therefore gives an output orthogonal to the dense domain and hence zero. Take the closure. Its graph is invariant under the diagonal action of every commutant unitary and its inverse, which is affiliation.

**⟨1⟩QED.** If the difference of two such real smearings vanishes on $\Omega$, apply (2) with $\xi=\Omega$ and use step 1 to see that it vanishes on every $\eta$. Use a smooth partition into proper arcs and complex linearity to compare any mode. Steps 2–4 give the other claims.

## 2. Transport and the commutator distribution

**Inputs.** Keep §1 on a weak mode limit. Assume for both signs and every integer $m$ the vacuum condition
$$
         e^{itH}L^s_m\Omega=e^{-imt}L^s_m\Omega\quad(t\in\mathbb R).     \tag{3}
$$
Equivalently the compressed vacuum vector has energy $-m$ or is zero. No condition on the action of a product on the vacuum is used.

**Output R29.2.** Each mode preserves $\mathcal V$, and
$$
               [H,L^s_m]=-m L^s_m,\qquad [L^+_m,L^-_n]=0
                               \quad\text{on }\mathcal V.             \tag{4}
$$
For each $k$ the commutator $[L^s_m,L^s_{k-m}]$ is a polynomial in $m$ of degree at most $\lfloor 2b\rfloor$ there. Products of any fixed number of modes have per-vector polynomial norm bounds on $\mathcal V$.

**⟨1⟩1.** For real smooth $f$ supported in a short arc, on $\mathcal V$ and for sufficiently small $|t|$,
$$
       e^{itH}L^s(f)e^{-itH}=L^s(f_t),\qquad f_t(x)=f(x-t/(2\pi)).
$$

**Proof.** Enlarge the spatial support twice inside a proper arc $I$. The translated extension of §1 step 4 is affiliated with $M(I)$ for small times by L83.3 (6), with physical time $\lambda t$, since $M(I)'$ commutes with the translated inner algebra. Its restriction to the invariant energy span satisfies (2) there. The second field also satisfies (2) there by support clearance. Their vacuum values agree by (3) and absolute convergence. Apply the argument of §1 QED.

**⟨1⟩2.** The time covariance holds on every mode for all times. In particular $L^s_m$ maps each eigenspace at $E$ into the one at $E-m$, taken as zero if absent.

**Proof.** Use a fixed finite smooth partition of unity to apply step 1 to each Fourier monomial for a common small time interval. Iterate using invariance of the input domain under time. Apply the resulting identity to an eigenvector and use the spectral decomposition of $H$.

**⟨1⟩3.** For real smearings $X,Z$ of either sign with disjoint spatial supports separated in two arcs, one has
$$
                 \langle X\eta,Z\xi\rangle=\langle Z\eta,X\xi\rangle
                          \quad(\eta,\xi\in\mathcal V).
$$

**Proof.** Take the closed symmetric extension $T$ of $X$ from §1 and set $B_j=T(1+T^*T/j)^{-1}$. These are bounded members of the first arc algebra since they commute with its commutant unitaries. On $\mathcal V$, $B_j\xi\to X\xi$ by spectral calculus for $T^*T$, and $B_j^*\eta=(1+T^*T/j)^{-1}T^*\eta\to X\eta$ by symmetry. Apply (2) for $Z$ to $B_j$, using locality from L83.3 (5), and pass to the limit.

**⟨1⟩4.** The same-sign and mixed commutator polynomials of [R24 §3 step 1](weak-locality.md) have finite degree bounded by $\lfloor2b\rfloor$.

**Proof.** Form the distribution there directly with Fourier coefficients $\langle\eta,[L^s_m,L^{s'}_n]\xi\rangle$, using the signs $s,s'$ on the two indices. These are bounded by $2C_\eta C_\xi(1+|m|)^b(1+|n|)^b$ by §1 step 2 and step 2 here. Step 3 makes the distribution zero on products of tests supported in separated arcs, by complex linearity. Such products span a dense subspace of tests on any rectangle of separated arcs by smooth Fourier approximation with cutoffs. A partition of unity gives diagonal support. Apply the cutoff and difference argument of R24 §3 step 1 from (3.1) there onwards. On each diagonal $m+n=k$ or $m-n=k$ in the respective conventions the growth bound is $O_{\eta,\xi,k}((1+|m|)^{2b})$. Thus higher coefficients vanish. Interpolation gives operator identities on the invariant span.

**⟨1⟩QED.** Step 2 gives the first identity in (4). The mixed polynomial has energy transfer $-(2m-k)$ for $n=m-k$. Between two fixed energy vectors its entries can be nonzero at most at one integer $m$, so the polynomial vanishes. For the product assertion apply [R25 §§2–3](local-mode-bounds.md) with $p=1+\lfloor2b\rfloor$. Adjointness, locality of that order and eventual annihilation all hold by §1 and steps 2 and 4. The two signs commute, so they may be included in the word argument of R25 §3 step 5.

**Scope.** The weak limits may depend on the extraction. The argument proves no norm convergence of an unsmeared finite mode and does not establish (1) or (3) for the cups. It requires neither $P=1$ nor the presence of every label. The zero modes have not yet been identified with the Hamiltonian.
