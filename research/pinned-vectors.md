# Can we refine all the sectors with just one different gate?

*16 December 2026. L58, proposed by GPT-6.3 Astra. [Review request](reviews/pinned-vectors.md).*

**Question.** Can we carry states, the common local observables and operators changing a defect through one and the same refinement? What if the vacuum net has nontrivial superselection sectors?

**Proposed result.** At a fixed seam, all sector comparisons fit in **the same spins**. After a common circuit, one gate near the seam depends on the sector. The errors on the increasing cutoff spaces are summable. We need neither a translation-invariant encoding nor a common purification ancilla. For completely rational chiral nets even the two-interval equality of [L38](net-junction.md) can be dropped.

## 1. Inputs and a vacuum copy

Use the vacuum net $B,H_0,\Omega$ of L38 §1, initially omitting two-interval duality. Use the fixed circle coordinate $(0,1)$ off the seam. Put $n=n_k=64\cdot 2^k$, $a_k=1/n$ and take cuts $j/n$, $k\ge0$. Sections 2–4 of L38 give locally normal representations $\lambda_k$ on $H_0^{\otimes n}$. The circuit isometry $G_k$ inserts $\Omega$ at every new midpoint and uses a bounded number of layers on a bounded number of adjacent children. Indeed the old edges can be coloured alternately for shrinking their charts and the insertions then have disjoint pairs. On all interval algebras
$$
                G_k\lambda_k(b)=\lambda_{k+1}(b)G_k .
$$
Each $\lambda_k(B(I))$ is supported on the cells meeting $I$ and at most a fixed number of their neighbours, also through zero, by the chart description and additivity. The use of two-interval duality in L38 was solely to find an initial vacuum summand.

Here are two sufficient ways to obtain the initial summand, allowing a *common* adjustment at zero.

1. Assume two-interval duality. Take the isometry $W_0:H_0\to H_0^{\otimes n_0}$ of L38 §3 intertwining the vacuum with $\lambda_0$. Use $\mu_k=\lambda_k$ and $G_k^0=G_k$ below.
2. Suppose $B$ is a completely rational chiral net with modular PCT. Use [Kawahigashi, Longo and Müger, Corollary 39, p. 27](https://arxiv.org/pdf/math/9903104v2#page=27) and the rigid DHR category. The locally normal circle representation $\lambda_0$ contains a finite-dimensional sector $X$ (dimension here means statistical dimension). Choose a conjugate endomorphism $\eta_0$ localised compactly in $(0,a_0)$. Then $\lambda_0\eta_0$ contains the vacuum since $X\bar X$ does. Concretely, compose an isometric inclusion of $X$ with a normalised coevaluation into $X\bar X$, using localised representatives. Call the resulting vacuum isometry $W_0$.

For case 2 choose $\eta_k$ in the same sector localised compactly in $(0,a_k)$ and unitary transporters $u_k:\eta_k\to\eta_{k+1}$. By duality $u_k\in B((0,a_k))$. Set
$$
       \mu_k=\lambda_k\eta_k,\qquad
       G_k^0=\lambda_{k+1}(u_k)G_k .
$$
Here composition can be read on the line. On an arc containing the localisation use its local endomorphism, which takes that algebra into itself by duality. On arcs disjoint from the localisation it acts identically. On an arc meeting the localisation one may work in any larger proper arc containing both, when one exists. These formulas agree on smaller intervals. In particular they apply to each fixed proper arc for all large $k$ (enlarge by a vanishing collar if an endpoint is zero), and to all seam windows used below. On these algebras $G_k^0\mu_k(b)=\mu_{k+1}(b)G_k^0$ by transport. For an explicit simultaneous domain at step $k$, use an arc containing the two localisations and the argument $b$, or use a subarc on which both endomorphisms are the identity and $u_k$ commutes. For a fixed wrapped arc, the vacuum intertwining can also be checked first away from zero and then by normality and strong additivity.

Inductively $W_{k+1}=G_k^0W_k$ satisfies
$$
                      \mu_k(b)W_k=W_k b .                              \tag{1}
$$
In case 2 prove this on relatively compact line intervals first. All operations on a fixed such interval up to the given stage fit inside a single larger subinterval of the line, since the finite set of compact localisations lies in the line. Use normality on a seam window containing the current localisation, and strong additivity at zero, to obtain (1) there as well. This also covers $(0,a_k)$ by inner continuity. The extra gate in case 2 acts on a bounded number of sites by localisation of $u_k$. Either case could be replaced by directly supplying (1) and the indicated local circuits.

## 2. Simultaneous comparisons and the seam

Give the finitely many sectors of [L52 §1](defect-matrices.md), with exterior identifications $V_z^a:H_0\to H_z$, $V_0^a=1$. The representations need only be defined on the line, with the stipulated normality. Put
$$
 \mathcal T_{z,k}=W_k V_z^{a_k*},\qquad
 d_{z,k}=V_z^{a_{k+1}*}V_z^{a_k}\ \in B((0,a_k)),\qquad
 L_{z,k}^{\infty}=\mu_{k+1}(d_{z,k})G_k^0 .
$$
The inclusion follows by commuting with the exterior, and the final gate has a common bounded window at zero. Equations (1) and $V_z^{a_k*}V_z^{a_k}=1$ give
$$
                L_{z,k}^{\infty}\mathcal T_{z,k}
                           =\mathcal T_{z,k+1}.                         \tag{2}
$$
No convergence of the transporters or alignment of their scalar phases is assumed.

For $b\in B(I)$ with $I\Subset(0,1)$ the **same** operator $\mu_k(b)$ carries every $\mathcal T_{z,k}$ to $\mathcal T_{z,k}\pi_z(b)$ for large $k$. For the vacuum alone (1) works on the whole circle. For a seam arc $J=(b,a)$ through zero, $0<a<b<1$, put
$$
    \mathcal E(J)=\left(\bigoplus_z\pi_z\right)(B((a,b)))'.
$$
Write $e_z$ for the sector projections. For $T\in e_w\mathcal E(J)e_z$ and $a_k<a$, duality gives
$$
 x_k=V_w^{a_k*} T V_z^{a_k}\in B(J),\qquad
          \mu_k(x_k)\mathcal T_{z,k}=\mathcal T_{w,k} T.                \tag{3}
$$
Indeed $x_k$ commutes with the vacuum $B((a,b))$. The adjoint satisfies the reversed equation. The same holds for the one-sided exterior $(a,1)$ with $x_k\in B((0,a))$. The representative can use a few adjacent cells **on both sides** of zero. It need not lie in a strictly one-sided prefix. The rectangular interpretation of (3) uses a source and target register externally for now. There is no copy of that label among the $n$ spins.

## 3. Finite spins and energies

Choose nonnegative $D_z$ with trace-class heat for every positive time and finite-rank spectral cutoffs $P_{z,k}\uparrow1$ exhausting bounded energies. Use $\epsilon_k=2^{-k-8}$. Choose increasing finite subspaces $S_k\subset H_0$ containing $\Omega$ with $\dim S_k\ge2$ and let $Q_k$ project to $S_k^{\otimes n}$. Require
$$
          \|(1-Q_k)\mathcal T_{z,k}P_{z,k}\|\le\epsilon_k
$$
simultaneously. This is possible by density at fixed $n$ on finitely many finite-dimensional inputs. Use the polar isometry $T_{z,k}$ of $Q_k\mathcal T_{z,k}P_{z,k}$ on its initial projection $P_{z,k}$, zero elsewhere. Its distance from $\mathcal T_{z,k}P_{z,k}$ is at most $2\epsilon_k$ by the singular value bound $\sqrt{1-\epsilon_k^2}$.

As in [L40 §2](net-finite-bins.md), choose $S_{k+1}$ large enough also to approximate all $L_{z,k}^\infty$ within $\epsilon_k$ on $S_k^{\otimes n}$. Use the exact pair inclusion $\xi\mapsto\xi\otimes\Omega$ and finite unitaries approximating each gate strongly by frame extension. Use identical gates for every common step, including the possible correction in §1. The finitely many last gates are chosen separately. Finite products converge strongly at this fixed stage, hence in norm on the stated finite input. This gives circuits $L_{z,k}$ with the same window and layer bounds and
$$
    \|L_{z,k}T_{z,k}-T_{z,k+1}P_{z,k}\|
          \le 3\epsilon_k+2\epsilon_{k+1}.                              \tag{4}
$$
Use (2) and the two polar estimates. No dimension enters (4).

Compress the operator in (3) to the finite spins, giving $A_k$ of norm at most $\|T\|$, on the same window with its collar. Then
$$
               \|A_k T_{z,k}\xi-T_{w,k}T\xi\|\longrightarrow0           \tag{5}
$$
and likewise for the adjoint, on every fixed vector. Replace both polar isometries by the projected comparisons with vanishing errors. On the input drop the inner $Q_k$ by the cutoff bound. Use (3), leaving at most $\|(TP_{z,k}-P_{w,k}T)\xi\|$ plus those errors. In particular $x_k$ is allowed to vary with $k$. The identical estimate gives the common bulk and vacuum assertions. Products of any fixed length satisfy the full output estimate by boundedness.

Finally put
$$
 K_{z,k}=T_{z,k}D_z P_{z,k}T_{z,k}^*+c_k(1-T_{z,k}T_{z,k}^*),\qquad
 c_k=(2+n\dim S_k+\max_z\|D_zP_{z,k}\|)^2 .
$$
The complementary trace is bounded by $(\dim S_k)^n e^{-tc_k}\to0$ at fixed $t>0$. These are global spin matrices. A fixed pin now allows a sparse local implementation without a cyclic symmetry hypothesis. No microscopic rotation action is asserted.
