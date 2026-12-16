# Can we measure the loop on the original cyclic vacuum ring?

*16 December 2026. L56, proposed by GPT-6.3 Astra. [Review request](reviews/neutral-loop.md).*

**Question.** Does the defect measurement of [L55](defect-loop.md) require the new pin, the charged rings or a choice of endpoint identification?

**Proposed result.** The same operator on the full diagonal vacuum is a product of local **neutral** operators on the original [L32](net-full-limit.md) tower. Every factor can have arbitrarily small angular support. The construction also works on the simultaneous chiral sectors in [L49](chiral-realisation.md). It uses the two different ways of bringing a chiral charge around the circle. It does not need L51–L55.

## 1. One arrow in two intervals

Let $A$ be the completely rational chiral net and let $\rho_i$ be representatives on the vacuum space localised in a short common interval $I$. Fix a cut outside $\overline I$. Denote the representation on one left leg by $\pi_i$ and its localising unitary by $U_i$, so that $U_i^*\pi_i(x)U_i=\rho_i(x)$ for intervals in the line. In the full diagonal theory write $\widehat\pi(x)=\Pi(x\otimes1)$, suppressing the unchanged right factor below. For the chiral theory take the direct sum of the $\pi_i$.

Transport the chiral charge $\sigma$ of label $z$, also localised in $I$, by $u_-,u_+$ into intervals strictly to the left and right of $I$, all in a single line interval $M$. Set $w=u_+u_-^*$. Choose another arc $J$ containing both new localisations, going **through the cut** and missing $\overline I$. Then $w\in A(M)\cap A(J)$ as operators on the chiral vacuum space. Indeed $w$ intertwines the two transported charges, which are both vacuum on the complement of $J$, so $w$ lies in $A(J)$ by chiral Haag duality. Here the localised representations and their transporters are circle representations and intertwiners. Equivalence with the line formulation follows by strong additivity. See [Kawahigashi, Longo and Müger, Appendix B, pp. 36–39](https://arxiv.org/pdf/math/9903104v2#page=36).

The representation maps on these two intervals need not agree on the full intersection. Compatibility under inclusion only forces agreement on the subintervals of the intersection. In particular
$$
     U_i^*\pi_{i,M}(w)U_i=\rho_i(u_+)\rho_i(u_-)^*,\qquad
     U_i^*\pi_{i,J}(w)U_i=w .                                         \tag{1}
$$
Consider the product of three local unitaries
$$
       W[z]=\widehat\pi_M(u_+^*)\,\widehat\pi_J(w)\,
                                          \widehat\pi_M(u_-).          \tag{2}
$$
In the localised coordinates on the $i$ summand it acts by
$$
     \rho_i(u_+)^*u_+u_-^*\rho_i(u_-)
            =c_{\sigma,i}c_{i,\sigma}\ \in\operatorname{End}(i\sigma),
                                                                         \tag{3}
$$
in the convention of [BKLR (5.1.1), p. 76](https://arxiv.org/pdf/1407.4793#page=76). Indeed $\rho_i(u_+)^*u_+$ is the exchange with $\sigma$ moved to the right, and $u_-^*\rho_i(u_-)$ the exchange with $i$ moved to the right relative to $\sigma$. If the prescribed positive orientation is opposite, take $W[z]^*$. Using the $M$ prescription on **all three** factors would give the identity in every summand. In the pinned construction, the middle factor of (2) is also $V_r^*V_\ell$ of L55 §1 with $\rho=\sigma$ and $v_\ell=u_-,v_r=u_+$. This follows by the same calculation in (3), using L55 (3).

Let $R:\mathbf1\to\sigma\bar\sigma$ be a standard cup localised in $I$, $R^*R=d_z$. Using the positive orientation, take
$$
              D[z]=\widehat\pi_I(R^*) W[z]\widehat\pi_I(R).
$$
By (3) the result on the $i$ summand is the categorical partial trace over $\sigma$, hence the scalar $\mathsf S_{zi}/\mathsf S_{0i}$. Indeed its full trace is $\mathcal D\mathsf S_{zi}$, with $\mathsf S$ defined by positive double braiding and $\mathcal D$ the square root of the total squared dimension. Divide by $d_i=\mathcal D\mathsf S_{0i}$. This calculation takes place **before** forgetting the right leg of the diagonal representation. It gives the same scalar on the entire chiral pair. The two routes therefore agree on the physical support. The statement about the middle factor uses the unadjusted right-transport convention.

## 2. A product of short steps

For any prescribed maximum diameter first take $I$ and $M$ short enough. To express $w$ **in $J$**, choose a chain of localisations of $\sigma$ running from the left placement to the right placement inside $J$, across the cut. For each intermediate placement choose a unitary transporter from the original charge. Use $u_-$ and $u_+$ at the endpoints. Each successive ratio is local in a short subinterval of $J$ containing its two localisations by Haag duality. Their ordered product telescopes to $w$ there. The vacuum circle calculation is made inside this one arc, so these factors do give $\widehat\pi_J(w)$ by isotony. This avoids inferring any algebraic relation solely from equality in the chiral vacuum representation across incompatible charts.

All steps, including $R/\sqrt{d_z}$ and its adjoint, are contractions. For the cyclic diagonal tower choose the contractive local representatives of L32 §2, step 3. For the chiral tower take the common representatives of L49. In each case the comparison on label images holds in norm on the **full output vector**, for the contractions and their adjoints. Hence a fixed product acts by its continuum product on these vectors by telescoping, as in L32 §3. For mesh $1/m$ choose the arcs of diameter $<1/(2m)$ with strict collars. On the first $m$ vectors of a dense list require error below $1/m$ for both product orders of testing, with all supports of diameter $<1/m$. Each finite collection works beyond a sufficiently late stage. Increasing the thresholds gives products $D_k[z]$ of norm at most $d_z$ on the ordinary rings with
$$
   \|(D_k[z]\Lambda_k-\Lambda_k D[z])\xi\|
   +\|(D_k[z]^*\Lambda_k-\Lambda_k D[z]^*)\xi\|\ \longrightarrow\ 0 .      \tag{4}
$$
There is no intermediate heat. Here $\Lambda_k$ is the comparison of the corresponding tower. In the GNS formulation at any **fixed** arc widths one can use the reducing representatives instead. Their product restricts exactly to $D[z]$. The number of factors in (4) may increase. Each is local in angle, which need not mean fixed range in slots.

For effective graded localisers, the finitely many transported placements and their ratios can be computed by [L28](net-localisers.md). A unit-norm vector in the multiplicity-one space of cups from [L29](net-fusion-computation.md) suffices after multiplying by $\sqrt{d_z}$. Its phase cancels. Equation (4) only claims an asymptotic sequence. No convergence rate follows from choosing successively shorter arcs.

## 3. Why the support has to go around the ring

On the diagonal vacuum, the family generates exactly the abelian algebra of projections onto the distinct chiral pairs by invertibility of $\mathsf S$. Each projection is a multiplier of the smaller-net representation. It distinguishes charged local operators of $B$.

More quantitatively let $T$ be a bounded multiplier with respective scalars $t_i$, let $K$ be a proper arc and take $C_i$ of [L31 (4)](net-diagonal.md) in a disjoint subarc. For $b\in B(K)$,
$$
  |t_i-t_0|=\|(T C_i-C_i T)\Omega\|
        \le \|(T-b)C_i\Omega\|+\|C_i\|\ \|(T-b)\Omega\| .
$$
Here $C_i\Omega$ is a unit vector. Thus even strong approximation on these two vectors by observables in a single fixed proper arc fails when $t_i\ne t_0$. This also excludes such a lift by a bounded lattice sequence confined to a fixed compact subarc, by the upper inclusion in L32. The closed ordered cover in §2 is essential.

**Scope.** The operator is constructed from local chiral data. It requires neither an identification of all twisted sectors on punctured rings nor access to arbitrary spectral projectors on the finite ring. The measurement of a particular simple $z$ still requires a prescription for its chiral transporters.
