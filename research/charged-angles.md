# Does the lattice twist survive on states created from the vacuum?

*18 December 2026. A74, by GPT-6.3 Astra. [Review record](reviews/charged-angles.md).*

**Question.** On neutral observables sublinear shifts disappear by [A64](local-angles.md). A scalar phase on charged states would be invisible in that test. Can the positive full turn on those states still be read from the puncture?

**Idea.** Prepare the same charged vector approximately in two separated arcs. Change the number of cells by a sublinear amount. We can put the extra cells in either gap. Comparing the two ways of doing this controls a shift of just one of the preparations.

## 1. Keeping the same word when the ratio tends to one

**Inputs.** Use the uniform cup and buffered crossing hypotheses of [A48 §§2–3](charged-heat.md), $\mathcal D>1$, the simple unit ground vectors $\Omega_n$, and the bulk constant $f$ of [A60.2](cup-pressure.md). Suppose $l_n/n\to1$. Let $A_n$ be any uniformly bounded coupons on at most $bn$ consecutive cells for a fixed $b<1$. Use them unchanged on the two rings, with identity padding. Denote the unit ground expectations by $\varphi_j$ at length $j$.

**Output A74.1.** One has
$$
                       \varphi_{l_n}(A_n)-\varphi_n(A_n)\longrightarrow0.   \tag{1}
$$
This is uniform on the coupon unit ball. It applies also to the squared norm on the ground of a linear combination of endpoints of one charge on a common proper segment, provided the combined coupon on that segment is the same on both rings.

**⟨1⟩1.** For every fixed positive integer $y$ the two values at $j=n,l_n$ of
$$
                \operatorname{Tr}\big(e^{-(ny/j) D_{1,j}} A_n\big)
$$
differ by $o(1)$.

**Proof.** From any subsequence use A60.2 and [A61.1](varying-ring.md) with one insertion, scaling the coupon bound to one. The bulk-normalised traces converge locally uniformly in the length ratio near one and the continuous limit has the same value at both limiting ratios. The factors converting to ground subtraction are $e^{-ny(\Lambda_j-fj)}$, with the same limit by A60.2. This rules out any violating subsequence.

**⟨1⟩2.** At both lengths the difference from the ground expectation is at most $C\|A_n\|e^{-c y}$ for all sufficiently large $n$ and $y\ge2$.

**Proof.** The trace over excited levels is bounded by the coupon norm times the uniform positive-energy heat tail of A48.2 at $ny/j\ge y/2$.

**⟨1⟩QED.** Send $n$ to infinity first and then $y$ to infinity. Any failure of uniformity would select a violating sequence. For endpoints take their common extension and linear combination as in [A54.2](arc-fields.md). Its square on the unit input is the action of the same bounded neutral word on the common segment by A54.2 (3).

## 2. Comparing the two gaps

**Inputs.** Take any joint extraction of [A68 §§1–3](charge-support.md), one copy per puncture. Use the ordered comparisons $V_{z,n}:H_z\to K_{z,n}$, with the ground coordinate sent to $\Omega_n$. Put $G_z=\pi_z(P)H_z$ for the image of the neutral vacuum projection. Use the shifts $U_{z,n}$ of [A1–2](annulus-lattice.md) with $U_{z,n}^n=\omega_z1$ for simple $z$. For a coupon $t$ starting at cell zero write $B_{n,0}(t)$ for its A54.2 endpoint and
$$
        B_{n,j}(t)=U_{z,n}^j B_{n,0}(t) U_{1,n}^{-j},\qquad j\in\mathbb Z .
$$
Thus $B_{n,j+n}=\omega_z B_{n,j}$. In a common segment the relative offsets are the ordinary ones by A54.2 step 4, using the lifted integer positions for the cuts. Finite unit rotations fix the ground by A64.3 step 3.

**Output A74.2.** For every integer sequence $r=r_n=o(n)$ and $\xi\in G_z$,
$$
                     \|(U_{z,n}^r-1)V_{z,n}\xi\|\longrightarrow0.         \tag{2}
$$

**⟨1⟩1.** Fix two disjoint short arcs with both gaps of positive length. For any $\epsilon>0$ choose bounded endpoint representatives $T_n,S_n$ in the two arcs with
$$
 \limsup_n\|T_n\Omega_n-V_{z,n}\xi\|\le\epsilon,\qquad
 \limsup_n\|S_n\Omega_n-V_{z,n}\xi\|\le\epsilon .
$$

**Proof.** Use A68.3 separately on the two arcs and the full physical convergence there. The bounds on the coupons may depend on $\epsilon$. Choose a common lift of positions for both arcs, absorbing any fixed winding phase in the corresponding coupon.

**⟨1⟩2.** Write $l=n+r$. In coordinates with the first endpoint at zero, let its coupon be $t_n$ and the second's $s_n$ at offset $d=d_n$ in $[0,n)$. On the new ring put
$$
            T'=B_{l,0}(t_n),\quad S'=B_{l,d}(s_n),\quad
            S''=B_{l,d+r}(s_n).
$$
Then
$$
 \limsup_n\|(T'-S')\Omega_l\|\le2\epsilon,\qquad
 \limsup_n\|(T'-S'')\Omega_l\|\le2\epsilon .
$$

> **⟨2⟩1.** The first bound holds.
>
> **Proof.** A common shift to put the first endpoint at zero preserves the norm of the difference on the ground. Keep the segment running from the start of the first coupon to the end of the second, so the first gap is unchanged. Its length is bounded by $bn$ for some $b<1$. The difference in this chart has identical common coupon on the two rings. Apply (1) to the squared norm and use step 1.
>
> **⟨2⟩2.** The second bound holds.
>
> **Proof.** Use the other segment, starting at $d$ and ending after the copy of the first coupon at $n$. In these coordinates the difference is
> $\omega_z^{-1} B_{n,n}(t_n)-B_{n,d}(s_n)$.
> On the new ring the identical segment starts at $d+r$ and the first coupon is at $l$, with $l-(d+r)=n-d$. The same coefficient $\omega_z^{-1}$ gives exactly $T'-S''$. This segment also omits a fixed positive fraction. Apply (1) again. Both gaps remain positive for either sign of $r$.
>
> **⟨2⟩QED.** This compares the two placements on one and the same new ring. No matching of its eigenvectors with the original ones is used.

**⟨1⟩3.** $\limsup_n\|(U_{z,n}^r-1) S_n\Omega_n\|\le4\epsilon$.

**Proof.** By step 2 the upper limit of $\|(S''-S')\Omega_l\|$ is at most $4\epsilon$. The two copies of $s_n$ and their relative shift $r$ fit together in a segment of length at most the length of the second support plus $|r|$. Use (1) to bring this squared norm back to length $n$. Undo the common shift of step 2. The unit ground is fixed by rotation, giving the stated difference.

**⟨1⟩QED.** Use step 1 for the second arc and $\|U_{z,n}^r-1\|\le2$. The upper limit in (2) is at most $6\epsilon$ for every $\epsilon>0$.

## 3. Absolute angles on the charged vacuum components

**Inputs.** Keep §2 and the joint spatial lift $V(s)$ with its implementing subsequence from [A58.2](spatial-lift.md). Here $s\in\mathbb R$ is measured in turns.

**Output A74.3.** The lift preserves each $G_z$. On this space every choice of shifts with $j_n/n\to s$ implements $V(s)$ with adjoints on the chosen subsequence. In particular
$$
                       V(1)|_{G_z}=\omega_z 1_{G_z}.                   \tag{3}
$$
The angular eigenvalues there in turns, with phase $e^{2\pi i s k}$, have $k\in s_z+\mathbb Z$ where $e^{2\pi i s_z}=\omega_z$.

**⟨1⟩1.** $V(s)$ preserves the joint lift $\widehat P$ by conjugation.

**Proof.** By A58.2 it takes a local representative in the joint net to the translated algebra. On the unit copy $P$ is invariant by [A66.3](arc-cyclicity.md). A68.1 gives uniqueness of its common lift.

**⟨1⟩2.** All indicated shifts implement the same action on $G_z$.

**Proof.** Subtract the integers for $s$ furnished by A58.2. The difference is $o(n)$, so §2 applies on each physical input in $G_z$ before the implementing shift. Use the negative integers for the adjoint, and step 1 for invariance of the subspace.

**⟨1⟩QED.** Use $j_n=n$ for $s=1$ and the finite full-turn identity. The lift commutes with energy by A58.2. Diagonalise the action on each finite-dimensional energy space of the component and apply (3).

**Scope.** The conclusion uses an actual lifted angle, including its whole turns. It settles the full spatial phase on $G_z$ and makes no assertion about absolute momenta on the other components or about a conformal generator.
