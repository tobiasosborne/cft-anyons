# Can the tilted mobile vacancy spectrum be read from Hermitian operators?

*19 December 2026. Argument by Sol.*

**Two Hermitian spectra.** The positive real seam tilt of the mobile vacancy bond has an invariant subspace spanned by ordinary vacuum cup diagrams. Its quotient is the two-tag auxiliary ring with seam phase $\pi$. The eigenvalues of the tilted matrix are all real. The quotient has deficit at least $\Delta$ from the tilted top. Once the winding bound on $\Delta$ is supplied, the remaining spectral separation $G$ is therefore a gap test on an explicit physical subspace of the unit puncture.

## The physical cup subspace and the two-tag quotient

**Inputs.** Keep the site $1\oplus a$, symmetric standard cup $R$, $d=d_a>2$, fixed interaction and schedule of [PR93 §§1–2](mobile-vacancy.md#2-the-three-margins). Write $\mathcal V_k$ for the auxiliary space of total tag $k$, $h=\operatorname{arcosh}(d/2)$ and $\xi=e^h$. Let $P_* = l_0(h)$, $\Delta=P_*-l_0(0)$ and $G$ be as in PR93.2. Use [A1–A2](../annulus-lattice.md#2-results) for the physical unit-puncture heat sum $L_1$ and its recut. Use the positivity and even-tag comparison of PR93.2 steps 1–2.

For each placement of an even number of occupied sites, take all noncrossing pair matchings in their linear order at the cut. In the auxiliary matching vector each pair, in increasing order of its endpoints, has coefficients $\sqrt\xi$ for $+,-$ and $\xi^{-1/2}$ for $-,+$. The other sites carry zero. Let $W\subset\mathcal V_0$ be the span, including the all-vacancy vector. Let $W_{\mathrm{phys}}\subset\operatorname{Hom}(1,(1\oplus a)^{\otimes M})$ be the corresponding span with the physical cup $R$ at every pair.

**Output PR94.** The action on the invariant subspace $W$ is Hermitian in its inherited product and unitarily equivalent to the restriction of $L_1$ to its reducing subspace $W_{\mathrm{phys}}$. The quotient of $A_0(h)$ by $W$ is isomorphic to $A_2(i\pi)$ on $\mathcal V_2$. The characteristic polynomial factors as
$$
  \det(z-A_0(h))
  =\det(z-L_1|_{W_{\mathrm{phys}}})\det(z-A_2(i\pi)).             \tag{1}
$$
Let $g_W=P_* -\lambda_2(L_1|_{W_{\mathrm{phys}}})$, counting multiplicities in decreasing order. On the scheduled sizes the top on $W_{\mathrm{phys}}$ is $P_*$ and
$$
 G=\min\{g_W,\;P_* -\lambda_{\max}(A_2(i\pi))\},\qquad
 \min\{g_W,\Delta\}\le G\le g_W .                               \tag{2}
$$
This gives an exact comparison with two Hermitian matrices, with no hypothesis on $B$.

**⟨1⟩1.** With $q=-\xi^{-1}$ define $E\colon\mathcal V_0\to\mathcal V_2$ on the word basis by
$$
 E\lvert s\rangle=\sum_{j:s_j=-1}q^{\sum_{i<j}s_i}\lvert s^{j,+}\rangle ,
$$
where $s^{j,+}$ replaces the tag at $j$ by $+1$. Then
$$ E A_0(h)=A_2(i\pi)E .                                      \tag{3} $$

> **⟨2⟩1.** $E$ intertwines the bonds that avoid the seam, including the individual creation and annihilation terms.
>
> **Proof.** A flip outside the active link commutes with its action, since every move preserves the sum of the two acted tags. Inside the link let $a_+=\sqrt\xi$, $a_-=\xi^{-1/2}$ be the unnormalised cup coefficients, before their common factor $1/\sqrt d$ in PR93 (1). On a created cup the contributions of the two flips to $+,+$ cancel by $a_+q+a_-=0$. On $-,-$, flip followed by annihilation has sum $a_++a_-q^{-1}=0$. These are the only cases with a possibly nonzero product of the flip and a conversion acting on the same pair. A hop preserves the prefix sum before the moving occupied tag because the crossed site is a vacancy. The diagonal depends on occupation and a flip preserves occupation.

> **⟨2⟩2.** For $u\in\mathbb C$ define
> $$ C_u\lvert s_0,\ldots,s_{M-1}\rangle
>     =e^{u s_{M-1}}\lvert s_{M-1},s_0,\ldots,s_{M-2}\rangle . $$
> Then $E C_h=C_{i\pi} E$, and $C_u$ conjugates the bond on $(M-2,M-1)$ to the seam bond in $A_k(u)$.
>
> **Proof.** The conjugation multiplies each entry by $e^{u(s'_0-s_0)}$, as prescribed in PR93.2. For a flip away from the last position, moving the last tag $v$ first changes the prefix factor by $q^v$. Its new multiplier is $e^{h v}q^v=e^{i\pi v}$. If the last position is flipped it originally has tag $-1$ and its prefix has sum $1$. Rotation followed by its flip has coefficient $e^{-h}$. Flip followed by rotation with $C_{i\pi}$ has coefficient $q e^{i\pi}=e^{-h}$.

> **⟨2⟩QED.** Use ⟨2⟩1 for internal links and conjugate the last internal link by the invertible rotations of ⟨2⟩2 to get (3).

**⟨1⟩2.** $E$ is surjective, and on a placement of $2j$ occupied sites its kernel has dimension $\binom{2j}{j}-\binom{2j}{j-1}$, with the second binomial zero for $j=0$.

> **⟨2⟩1.** On each fixed placement, a diagonal sign change and a nonzero scalar on each tag block turn the prefix flip into the raising operator $X=\sum_p X_p$, where $p$ runs over occupied sites in order and the weight for changing $-1$ to $+1$ at $p$ is
> $$ t^{(\ell_p-r_p)/2},\qquad t=\xi^{-1}, $$
> with $\ell_p$ and $r_p$ the sums strictly before and after that site.
>
> **Proof.** Multiply a word by $(-1)^{\sum_{p:s_p=+1}(p-1)}$ using occupied indices starting at one. A flip at $p$ changes this sign by $(-1)^{p-1}=(-1)^{\ell_p}$, cancelling the sign of $q^{\ell_p}$. On an input of tag $k$ with $s_p=-1$, one has $r_p=k+1-\ell_p$. Multiply the resulting operator on this block by $t^{-(k+1)/2}$.

> **⟨2⟩2.** On tag $k$ the commutator is
> $$ [X,X^*]=\frac{t^k-t^{-k}}{t-t^{-1}}\,1. $$
>
> **Proof.** For distinct sites $p<b$, the lowering at $b$ multiplies the weight of the raising at $p$ by $t$, and raising at $p$ multiplies the weight of lowering at $b$ by the same $t$. For $p>b$ the common multiplier is $t^{-1}$. Thus the distinct-site commutators vanish. The diagonal term of $[X_p,X_p^*]$ on a word is $s_p t^{\ell_p-r_p}$, which equals
> $$ \frac{t^{2(\ell_p+s_p)-k}-t^{2\ell_p-k}}{t-t^{-1}} . $$
> This telescopes along the occupied sites from prefix zero to prefix $k$.

> **⟨2⟩QED.** On tag two, $\|X^*v\|^2=\|Xv\|^2+(t+t^{-1})\|v\|^2$ by ⟨2⟩2. Thus $X^*$ is injective there, and $X$ maps tag zero onto tag two. Use ⟨2⟩1, and count the tag-zero and tag-two words on each even placement.

**⟨1⟩3.** $W=\ker E$.

> **⟨2⟩1.** Every matching vector belongs to $\ker E$.
>
> **Proof.** Starting from the all-vacancy word, prepare the matching by successive internal pair creations and hops. For the induction, remove a pair enclosing no occupied endpoint, prepare the other pairs and create the removed pair at the left endpoint and its next vacant site. Hop its right leg through the vacant interval to the right endpoint. All links used avoid the cut and the common cup normalisation can be restored by a scalar. The all-vacancy word is in the kernel, and ⟨1⟩1 / ⟨2⟩1 shows that these operations preserve it.

> **⟨2⟩2.** The matching vectors are linearly independent on every placement.
>
> **Proof.** In each vector choose the word having a plus at every left endpoint. This is a Dyck word and determines the matching by closing each pair at the latest unclosed left endpoint. Reversing any pair orientation reduces the prefix sums by two along its interior interval. Thus each matching has a distinct leading word in an order extending the pointwise order of prefix sums. The coefficient on that word is nonzero, giving independence.

> **⟨2⟩QED.** There are $\binom{2j}{j}-\binom{2j}{j-1}$ such matchings on $2j$ endpoints. Indeed the Dyck words count the balanced words after excluding those with negative prefix, which are bijective with words of tag two by sign reversal through the first prefix of value $-1$. Use ⟨2⟩1–2 and ⟨1⟩2 on each placement.

**⟨1⟩4.** The correspondence of matching vectors gives a unitary $W\to W_{\mathrm{phys}}$ intertwining the physical sum and $A_0(h)|_W$.

> **⟨2⟩1.** The Gram matrices agree and the correspondence intertwines every internal bond.
>
> **Proof.** Distinct placements are orthogonal. For a fixed placement, gluing the two ordinary cup diagrams gives one factor $d$ per loop. The auxiliary cup satisfies the same snake identities as $R$ since $\sqrt\xi\,\xi^{-1/2}=1$, and its squared norm is $\xi+\xi^{-1}=d$. This proves equality of Gram matrices. Postcomposing with an internal hop or cup, cap or occupation projection gives the same diagram on both sides, with the common $1/\sqrt d$ for conversion. Internal action stays in the corresponding matching span by this composition and removal of closed circles.

> **⟨2⟩2.** On $W$, $C_h$ is the physical right recut of the matching vectors.
>
> **Proof.** Rotate the matching by moving the last site to the first. A vacancy has weight one. If it is occupied, the only pair whose linear order reverses is its partner pair. With last tag $+1$ its coefficient $\xi^{-1/2}$ acquires the factor $\xi$ and becomes $\sqrt\xi$. With last tag $-1$ its coefficient $\sqrt\xi$ acquires $\xi^{-1}$ and becomes $\xi^{-1/2}$. The result is the coefficient of the rotated matching. The physical unit recut moves the strand around an unlabelled hole by A1 items 1–4, and the symmetry and snake identities of $R$ give the rotated cup matching. Thus the correspondence intertwines the recuts, including their inverses.

> **⟨2⟩QED.** Step ⟨2⟩1 gives the unitary and the internal intertwining. Conjugate the last internal bond by the recuts of ⟨2⟩2 and ⟨1⟩1 / ⟨2⟩2 to include the seam. The physical matching span reduces the Hermitian physical sum. Its transported restriction is Hermitian in the ordinary product on $W$.

**⟨1⟩5.** Equation (1) is a factorisation with algebraic multiplicities, and $\lambda_{\max}(A_2(i\pi))\le l_0(0)$.

**Proof.** By ⟨1⟩1–3 the induced map of $E$ from $\mathcal V_0/W$ to $\mathcal V_2$ is an isomorphism carrying the quotient operator to $A_2(i\pi)$. A matrix adapted to the invariant subspace is block triangular, so its characteristic polynomial is the product of those of the restriction and the quotient. Use ⟨1⟩4 for the restriction. The seam phase is unitary at $i\pi$, so the quotient matrix is Hermitian. Testing on the entrywise moduli of a vector bounds its Rayleigh quotient above by $l_2(0)$, since each off-diagonal entry's modulus is bounded by the associated nonnegative entry at zero seam parameter and the diagonal is unchanged. The even-tag comparison of PR93.2 step 2 gives $l_2(0)\le l_0(0)$.

**⟨1⟩QED.** By PR93.2, $P_*>l_0(0)$ and $P_*$ is a simple Perron eigenvalue. Step 5 puts it in $W$ and gives (1). Taking the largest remaining eigenvalue in the two spectra proves (2). The factorisation counts all eigenvalues, including the algebraic multiplicities at common roots of both factors.

**Open.** On any part of the schedule where $\liminf M\Delta>0$, (2) makes $\liminf M G>0$ equivalent to $\liminf M g_W>0$. The Hermitian reformulation does not give a lower bound at scale $1/M$ for $g_W$. It provides the explicit physical matching space on which to test one. The argument concerns the specified mobile bond in the unit puncture and does not change $B$ or the joint subtraction.
