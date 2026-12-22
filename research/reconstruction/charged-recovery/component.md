# Which states can local operations prepare when preparation is not assumed?

*22 December 2026. PR137, §§8–12, by Claude Opus 5.6. Review status is in the [guide](README.md#status) · [Survival](survival.md) · [Response test](response.md)*

Condition (I) of [PR1](../principle.md#2-a-criterion-for-any-unitary-input) says that every bounded-energy state can be prepared from the vacuum inside every proper arc. [PR15](../coexistence.md) shows that it can fail while every other condition holds. This study asks what remains without it.

**Result.** Call a limiting state reachable from an arc if it is a norm limit of vectors obtained from the vacuum by bounded operations there. The bound may depend on the state and the accuracy. The reachable states form a space that does not depend on the arc, however short it is. The projection onto this space belongs to every local algebra. So condition (I) on one arc implies it on all arcs. Under the joint gap this space contains every simple central charge, and local operations that are unitary from its vacuum sector to its charged sectors carry the fusion and exchange of $Z(\mathcal C)$.

**Mechanism.** Suppose operations in a longer arc reach more than operations in a shorter one. The projection $Q$ onto the smaller reachable space is then an operation on the outside of a short arc. Cut the longer arc at an interior point $o$. The two halves are both shorter than the shorter arc, so $Q$ commutes with everything that crosses either half. It can therefore be measured by using only the outside and a tiny neighbourhood of $o$. By [PR137.1](survival.md#2-what-a-charge-concentrated-at-a-point-does-to-the-vacuum) the neighbourhood of $o$ contributes only a number on states prepared elsewhere. So $Q$ is measured on the outside alone and cannot distinguish an operation inside the longer arc from the identity.

Use the setting, hypotheses and common extraction (E1)–(E3) of [§1](survival.md#1-setting). An open arc $I$ is proper if it is nonempty and the interior $I'$ of its complement is nonempty. Write $I_0\Subset I$ if the closure of $I_0$ lies in $I$. For proper $I$ put
$$
 \mathcal G(I)=\mathcal A(I')'\subset B(H) .
$$
This contains neutral and charge-changing operations. For example it contains every projection $e_p$ onto $H_p$, since $\mathcal A$ acts separately in each puncture.

## 8. The reachable space does not depend on the arc

**Inputs.** (H), (G$_1$) and a common extraction for any unitary fusion category $\mathcal C$. The joint gap (G) is not assumed.

**Output PR137.7.** There is one projection $Q$ on $H$ such that for every proper arc $I$
$$
             QH=\overline{\mathcal G(I)\Omega}.                        \tag{7}
$$
It fixes $\Omega$, belongs to $\mathcal A(J)$ for every proper arc $J$ and commutes with all $\mathcal A(J)$ and $\mathcal G(J)$, all $e_p$, the energy $D$ and the motion $V$. For $a\in\mathcal A(J)$ one has $a\Omega=0$ if and only if $aQ=0$.

**⟨1⟩1.** The family $\mathcal G$ is increasing, $V(x)\mathcal G(I)V(x)^*=\mathcal G(I+x)$ and $\mathcal A(I)\subset\mathcal G(I)$. For $I_0\Subset I$ there is $t_0>0$ with $e^{itD}\mathcal G(I_0)e^{-itD}\subset\mathcal G(I)$ for $|t|<t_0$.

**Proof.** The first three assertions follow by commutants from isotony, covariance and locality of $\mathcal A$. For the last, L83.3 (6) gives $e^{-itD}\mathcal A(I')e^{itD}\subset\mathcal A(I_0')$ for small $|t|$, since $\overline{I'}\subset I_0'$. Take commutants and conjugate.

**⟨1⟩2.** For a proper arc $I$ let $Q_I$ be the projection onto the closure of $\bigcup_{I_0\Subset I}\mathcal G(I_0)\Omega$. Then $Q_I$ fixes $\Omega$, increases with $I$, commutes with every $e_p$ and with $D$, and $V(x)Q_IV(x)^*=Q_{I+x}$. If $J$ is a proper arc containing $\overline{I'}$, then $Q_I\in\mathcal A(J)$.

> **⟨2⟩1.** All assertions except the last two hold, and covariance holds.
>
> **Proof.** The arcs $I_0\Subset I$ are directed, so the union is a linear space. Each $\mathcal G(I_0)$ contains $1$ and $e_p$ and is an algebra. Use covariance in ⟨1⟩1 and $V(x)\Omega=\Omega$.
>
> **⟨2⟩2.** $Q_I$ commutes with $D$.
>
> **Proof.** Let $I_0\Subset I_1\Subset I$ and $x\in\mathcal G(I_0)$, and let $\zeta$ be orthogonal to the range of $Q_I$. By ⟨1⟩1 for $I_0\Subset I_1$ and $D\Omega=0$, $\langle\zeta,e^{itD}x\Omega\rangle=0$ for small real $t$. This function has a bounded continuous extension to the closed upper half-plane, holomorphic inside, because $D\ge0$. It vanishes on an interval, hence everywhere by reflection. So the range is invariant under $e^{itD}$ for all real $t$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** For $I_1\Subset I$ the range of $Q_I$ is invariant under the star algebra $\mathcal G(I_1)$, since $I_1$ and any $I_0$ lie in a common $I_2\Subset I$. So $Q_I\in\mathcal G(I_1)'=\mathcal A(I_1')$. Given $J$, choose $I_1$ with $I_1'\subset J$.

**⟨1⟩3.** For all $\ell\in(0,1)$ outside a countable set, called generic, $Q_I$ is the same projection $Q_\ell$ for all arcs of length $\ell$. For generic $\ell$, $Q_\ell\in\mathcal A(J)$ for every proper arc $J$ of length greater than $1-\ell$.

**Proof.** Let $H_E$ be an energy eigenspace. It is finite-dimensional and invariant under $V$ and all $Q_I$. The rank of $Q_I$ on $H_E$ depends only on the length of $I$ by covariance and is a bounded increasing integer function of it. Exclude its finitely many jumps, for the countably many $E$. Let $\ell$ be outside the excluded set and $|I|=\ell$. For small $|x|$, depending on $E$, the arc $I\cap(I+x)$ has the same rank on $H_E$ as $I$ and $I+x$. By monotonicity the three projections agree on $H_E$. Iterate small translations and use covariance to reach all $x$. The last assertion is ⟨1⟩2 for a suitable position of $I$.

**⟨1⟩4.** Let $\ell$ be generic. Let $X,Y$ be disjoint closed arcs of positive length such that both components $U,W$ of the complement of $X\cup Y$ have positive length less than $\ell$. Then $Q_\ell$ is implemented, with adjoints on physical inputs, by contractions in $\mathcal A_n(X)\vee\mathcal A_n(Y)$ on $K_n$.

Here arcs are rounded to cells. Choose the letters so that the cyclic order is $W,X,U,Y$, and place the seam between $Y$ and $W$. Write $\mathsf w=W\,X\,U\,Y$ for the whole word in this order.

> **⟨2⟩1.** *(Folding the punctures into one segment.)* Put $\mathbf s=\bigoplus_pFp$, one summand for each simple $p$, and $\widehat W=\overline{\mathbf s}\,W$. Bending gives a unitary $K_n=\operatorname{Hom}(\mathbf s,\mathsf w)\cong\operatorname{Hom}(1,\widehat W\,X\,U\,Y)$ that carries $\mathcal A_n(X)$ and $\mathcal A_n(Y)$ to postcomposition by $\operatorname{End}(X)$ and $\operatorname{End}(Y)$. For a simple $q$ let $\widehat K_q=\operatorname{Hom}(Fq,\widehat W\,X\,U\,Y)$. Bending and the central braiding identify it with $\bigoplus_pK_{qp,n}$. Under these identifications the endpoint map of a coupon $u:Fq\,U\to U$, padded through $\widehat W X$, is $\bigoplus_pT_p(u)$, the simultaneous family of [A70.1](../../charged-spectators.md#1-the-finite-family).
>
> **Proof.** Bending is unitary for the trace scalar products, and $X,Y$ avoid the seam, so [A2.1](../../annulus-lattice.md#2-results) gives postcomposition. For $f\in\operatorname{Hom}(Fp,\mathsf w)$ put $\widehat f=(1\otimes f)R_{Fp}$. The padded coupon sends $\widehat f$ to
> $$
>  (1_{\overline{Fp}}\otimes T_p(u)f)(e^q_{\overline{Fp}}\otimes1_{Fp})(1_{Fq}\otimes R_{Fp})
>  =(1_{\overline{Fp}}\otimes T_p(u)f\,(e^q_{Fp})^{-1})(R_{Fp}\otimes1_{Fq}) .
> $$
> The equality is naturality of $e^q$ at $R_{Fp}$ and multiplicativity. The map $e^q_{Fp}:Fq\,Fp\to Fp\,Fq$ is a unitary central isomorphism, so precomposition with the inverse of this central arrow is a unitary $K_{qp,n}\to K_{pq,n}$ commuting with all word actions, shifts and energies. The bends at the seam use the half-braidings of $p$ and of the products $qp$ and $pq$, and these are natural for central arrows. So they commute with this precomposition. The right side is the bent form of its value on $T_p(u)f$.
>
> *The Hamiltonians.* The energy on $K_n$ in bent form, and $\widehat D_q$ on $\widehat K_q$, are the transports of the original sums of circle interactions in the punctures $p$ and $qp$, with $qp$ resolved into simples. The object $\overline{\mathbf s}$ adds no cell and no interaction term. Terms that cross the seam act on the letters $Y$ and $\widehat W$ through the bend and stay at positive distance from $U$ at late sizes.
>
> **⟨2⟩2.** Let $x_n$ be contractions in the commutant of $\mathcal A_n(X)\vee\mathcal A_n(Y)$ on $K_n$. Then $x_n=\sum_q\sum_iB_q(t_i)^*B_q(u_i)$ with coupons $t_i$ on $\widehat W$ and $u_i$ on $U$, the two tensors for each $q$ bounded by $C_{\mathcal C}$ and the cost by $e^{cn}$.
>
> **Proof.** [G1](../puncture.md#1-cutting-the-commutant-at-two-gaps) treats the space $\operatorname{Hom}(1,\cdot)$ of a product of four objects, with two of them allowed and the algebras of the other two tested. Its proof decomposes these objects into simples with multiplicity spaces and uses the crossings only at simples. It never uses that they are powers of one site, and its constant is independent of all multiplicities. Take the allowed objects $\widehat W$ and $U$ and the gaps $X$ and $Y$. The multiplicities in $\widehat W$ and $U$ grow at most exponentially in $n$.
>
> **⟨2⟩3.** For $s>0$, with $\widehat D_q=\bigoplus_pD_{qp,n}$ on $\widehat K_q$, put
> $$
>  G_n(s;\xi,\eta)=\sum_q\sum_i\langle\xi,B_q(t_i)^*e^{-s\widehat D_q}B_q(u_i)\eta\rangle .
> $$
> For fixed ordered eigenvectors $\xi,\eta$ of $D$ transported to size $n$, with limiting energies $E_\xi,E_\eta$, there are $K,s_0$ such that for $0<s<s_0$
> $$
>  \limsup_n\big|\langle\xi,x_n\eta\rangle-e^{sE_\eta}G_n(s;\xi,\eta)\big|\le Ks .  \tag{8}
> $$
>
> **Proof.** Apply [P1–P2](../separation.md) in the charged case with exterior space $K_n$ and intermediate spaces $\widehat K_q,\widehat K_{\bar q}$. Here are the inputs.
>
> - *Heat.* $\widehat K_q$ is a sum of copies of the $K_{r,n}$, with fixed multiplicities. (H) gives the heat bound.
> - *Exchange.* The proof of A57.1 uses arbitrary objects for its two words. It applies to $\widehat W$ on the left and to a word on the right that contains $U$.
> - *Real interval.* Only the right coupon is evolved in P2 ⟨1⟩1–3. Choose a collar $U^+$ of $U$ inside $X\cup U\cup Y$, at positive distance from $W$ and from the seam. By ⟨2⟩1 the coupon $u_i$ acts as a simultaneous family on all $K_{p,n}$, so V3 ⟨1⟩4 and P2 ⟨1⟩1 replace its evolution by conjugation with a word unitary on $U^+$. The restricted Hamiltonian on $U^+$ is the same word operator in every puncture. The omitted terms include those crossing the seam. They intertwine through $u_i$ by A70.1 and are estimated as the other omitted terms, since every path from them to $U$ crosses the collar. The conjugation is postcomposition in the folded word and keeps the coupon to the right of $\widehat W$. The same holds for the conjugate coupon and the derivative. The left coupons $t_i$ are never evolved and enter only through their norms.
> - *Cost and tensor norms.* These are ⟨2⟩2.
>
> The energies of the transported eigenvectors converge.
>
> **⟨2⟩4.** For all vectors $\xi,\eta$ of finite energy in $H$, $G_n(s;Q_\ell\xi,\eta)-G_n(s;\xi,Q_\ell\eta)\to0$ at each fixed $s>0$.
>
>> **⟨3⟩1.** For a trace-class $T$ on $\widehat K_q$, $\big|\sum_i\langle\xi,B_q(t_i)^*TB_q(u_i)\eta\rangle\big|\le C_{\mathcal C}\|T\|_1\|\xi\|\|\eta\|$.
>>
>> **Proof.** Expand $T$ in its singular vectors. Each rank-one term is a matrix entry of the tensor $\sum_iB_q(t_i)^*\otimes B_q(u_i)$.
>>
>> **⟨3⟩2.** There are contractions $d_n$ on cells of $X\cup U\cup Y$ and $d_n'$ on cells of $Y\cup W\cup X$, joint word operators, both implementing $Q_\ell$ with adjoints. On $\widehat K_q$ they implement the corresponding amplification $\widehat Q$ on $\bigoplus_pH_{qp}$, which commutes with the limiting energy.
>>
>> **Proof.** The two unions have lengths $1-|W|$ and $1-|U|$, both greater than $1-\ell$. Choose open arcs $J_1,J_2$ of length greater than $1-\ell$ compactly inside them. By ⟨1⟩3, $Q_\ell$ lies in $\mathcal A(J_1)$ and $\mathcal A(J_2)$. By L83.3 (5) and L78.3 it is implementable by words in the two unions, and by contractions as in [G3 ⟨1⟩1](../puncture.md#3-strong-additivity-on-the-unit-space). Joint word operators act on $K_{qp,n}$ through its resolution into simple punctures. Use ⟨1⟩2 for the last assertion.
>>
>> **⟨3⟩3.** $B_q(t_i)d_n=d_nB_q(t_i)$ and $B_q(u_i)d_n'=d_n'B_q(u_i)$, with the actions of $d_n,d_n'$ on $K_n$ and $\widehat K_q$.
>>
>> **Proof.** In the folded word $d_n$ acts by postcomposition on $X\,U\,Y$ and $t_i$ acts on $\widehat W$. The operator $d_n'$ is supported outside the coupon $u_i$, whose simultaneous family intertwines exterior words by A70.1.
>>
>> **⟨3⟩QED.** The step follows.
>>
>> **Proof.** By ⟨3⟩3, applied to $d_n^*$ for the first term,
>> $$
>>  G_n(s;d_n^*\xi,\eta)-G_n(s;\xi,d_n'\eta)
>>   =\sum_{q,i}\langle\xi,B_q(t_i)^*\big(d_ne^{-s\widehat D_q}-e^{-s\widehat D_q}d_n'\big)B_q(u_i)\eta\rangle .
>> $$
>> The heats converge in trace norm and $d_n,d_n'$ implement $\widehat Q$ with adjoints, so both products in the bracket converge in trace norm to $\widehat Qe^{-s\widehat D}=e^{-s\widehat D}\widehat Q$. By ⟨3⟩1 the right side tends to zero. On physical inputs $d_n^*\xi\to Q_\ell\xi$ and $d_n'\eta\to Q_\ell\eta$, and $|G_n(s;\cdot,\cdot)|$ is bounded at fixed $s$ by ⟨3⟩1 and (H).
>
> **⟨2⟩5.** If $x$ is a weak limit of the compressions of $x_n$ along a subsequence, then $xQ_\ell=Q_\ell x$.
>
> **Proof.** Let $\xi,\eta$ be ordered eigenvectors. By ⟨1⟩2, $Q_\ell\xi$ and $Q_\ell\eta$ are finite combinations of ordered eigenvectors with the same energies $E_\xi$ and $E_\eta$. Apply (8) to these finitely many pairs. The factor $e^{sE_\eta}$ is common, so ⟨2⟩4 gives $|\langle Q_\ell\xi,x\eta\rangle-\langle\xi,xQ_\ell\eta\rangle|\le K's$ for small $s$. Let $s\downarrow0$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** By ⟨2⟩5, $Q_\ell$ lies in the commutant of the cluster algebra of the finite commutants. [L78.3 (4)](../../local-reconstruction.md) says that it is then implementable in $\mathcal A_n(X)\vee\mathcal A_n(Y)$. Pass to contractions as in G3 ⟨1⟩1.

**⟨1⟩5.** Let $\ell<\ell''<\min(2\ell,1)$ both be generic, and let $I$ be an arc of length $\ell''$ with midpoint $o$. For every $I_0\Subset I$ there are a proper arc $X^+$ disjoint from $I_0$ and an operator $A\in\mathcal A(X^+)$ with $Q_\ell\eta=A\eta$ for all $\eta\in Q_{\ell''}H$.

> **⟨2⟩1.** Choose a closed arc $X$ centred opposite to $o$, slightly longer than the complement of $I$, and an open arc $X^+\supset X$ disjoint from $I_0$. Let $Y_k$ be the closed arc of radius $1/k$ about $o$. For all large $k$, ⟨1⟩4 applies to $X,Y_k$, and there are contractions $\widetilde a_{n,k}\in\mathcal A_n(X)\otimes\mathcal A_n(Y_k)$ whose products implement $Q_\ell$ as $n\to\infty$.
>
> **Proof.** Enlarge $I_0$ so that it is centred at $o$. The two components of the complement of $X\cup Y_k$ are shorter than $\ell''/2<\ell$. Lift the contractions of ⟨1⟩4 through the finite multiplication homomorphism as in [P3 ⟨1⟩5](../separation.md#3-multiplication-on-separated-arcs).
>
> **⟨2⟩2.** After further selection of sizes the compressions of $\widetilde a_{n,k}$ converge weakly to contractions $Z_k$ on $H\otimes H$ for all large $k$. There are $K,s_0$ independent of $k$ such that for ordered eigenvectors $\xi,\eta$ and $0<s<s_0$, with $(f_l)$ the ordered eigenbasis of $H$ and energies $E_l$,
> $$
>  \Big|\langle\xi,Q_\ell\eta\rangle-e^{sE_\eta}\sum_le^{-sE_l}\langle\xi\otimes f_l,Z_k(f_l\otimes\eta)\rangle\Big|\le Ks .   \tag{9}
> $$
>
> **Proof.** By P3 ⟨1⟩1 the tensors have presentations of cost at most $(\dim K_n)^2$, and the reversed tensors are contractions. Apply P1–P2 in the ordinary case on $K_n$, with first operations on $X$ and second on $Y_k$. The distance between $X$ and $Y_k$ is bounded below for all large $k$, so the real interval and the constants do not depend on $k$. The sum converges by (H).
>
> **⟨2⟩3.** Let $Z$ be a weak cluster point of $Z_k$ as $k\to\infty$. For $\alpha,\beta\in H$ define $y_{\alpha\beta}$ by $\langle\zeta,y_{\alpha\beta}\eta\rangle=\langle\alpha\otimes\zeta,Z(\beta\otimes\eta)\rangle$. There is a scalar $\lambda_{\alpha\beta}$ with $y_{\alpha\beta}\eta=\lambda_{\alpha\beta}\eta$ for all $\eta\in Q_{\ell''}H$.
>
>> **⟨3⟩1.** $y_{\alpha\beta}\Omega=\lambda_{\alpha\beta}\Omega$ for a scalar.
>>
>> **Proof.** By density take $\alpha,\beta$ finite combinations of ordered eigenvectors. The same slice of $\widetilde a_{n,k}$ is a word operator on $Y_k$ of norm at most $\|\alpha\|\|\beta\|$. Its limits as $n\to\infty$, then $k\to\infty$, give $y_{\alpha\beta}$. A word operator is $B_1$ of a coupon on that word, with conjugate its adjoint. [PR137.1](survival.md#2-what-a-charge-concentrated-at-a-point-does-to-the-vacuum) with $p=1$ gives the assertion.
>>
>> **⟨3⟩2.** $y_{\alpha\beta}$ commutes with $\mathcal G(O)$ for every proper arc $O$ with $o\notin\overline O$.
>>
>> **Proof.** For large $k$ the arc $Y_k$ lies compactly in $O'$. The slices of $Z_k$ are weak limits of bounded words on $Y_k$, hence lie in $\mathcal A(O')$ by L83.3 (5). This algebra is weakly closed and commutes with $\mathcal G(O)$.
>>
>> **⟨3⟩QED.** The step follows.
>>
>> **Proof.** Since $\ell''<1$ there is an arc $O$ of length $\ell''$ with $o\notin\overline O$. For $c\in\mathcal G(O_0)$ with $O_0\Subset O$, $y_{\alpha\beta}c\Omega=cy_{\alpha\beta}\Omega=\lambda_{\alpha\beta}c\Omega$. These vectors span a dense subspace of $Q_O H=Q_{\ell''}H$ by ⟨1⟩3.
>
> **⟨2⟩4.** Let $A$ be the slice $\langle\alpha,A\beta\rangle=\langle\alpha\otimes\Omega,Z(\beta\otimes\Omega)\rangle$. Then $A\in\mathcal A(X^+)$ and $Z(\beta\otimes\eta)=A\beta\otimes\eta$ for $\beta\in H$, $\eta\in Q_{\ell''}H$.
>
> **Proof.** The slice of $\widetilde a_{n,k}$ on its second factor is a contraction in $\mathcal A_n(X)$. Its limits lie in $\mathcal A(X^+)$ by L83.3 (5). Taking $\eta=\Omega\in Q_{\ell''}H$ in ⟨2⟩3 gives $\lambda_{\alpha\beta}=\langle\alpha,A\beta\rangle$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** Take $k\to\infty$ in (9) along the cluster subsequence at fixed $s$. The terms are dominated by $e^{-sE_l}$. For an eigenvector $\eta\in Q_{\ell''}H$, expanded in finitely many ordered eigenvectors of its energy, ⟨2⟩4 turns the sum into $\sum_le^{-sE_l}\langle\xi,Af_l\rangle\langle f_l,\eta\rangle=e^{-sE_\eta}\langle\xi,A\eta\rangle$. So $|\langle\xi,Q_\ell\eta\rangle-\langle\xi,A\eta\rangle|\le K's$. Let $s\downarrow0$. Eigenvectors span $Q_{\ell''}H$ by ⟨1⟩2.

**⟨1⟩6.** In ⟨1⟩5, $Q_{\ell''}=Q_\ell$.

**Proof.** Let $I_0\Subset I$ and $b\in\mathcal G(I_0)$. Then $b\Omega\in Q_{\ell''}H$, and $b$ commutes with $A\in\mathcal A(X^+)\subset\mathcal A(I_0')$. Since $Q_\ell\Omega=\Omega$, ⟨1⟩5 gives $A\Omega=\Omega$ and $Q_\ell b\Omega=Ab\Omega=bA\Omega=b\Omega$. So $Q_{\ell''}\le Q_\ell$. Monotonicity gives the other inequality.

**⟨1⟩QED.** The output follows.

**Proof.** Generic lengths are dense in $(0,1)$, and any two are joined by a finite chain of generic lengths with successive ratios below two. By ⟨1⟩6 all $Q_\ell$ with $\ell$ generic equal one projection $Q$. Any proper arc contains an arc of generic length and is contained in one, so $Q_I=Q$ by monotonicity. For (7), $\mathcal G(I)\Omega$ contains the space defining $Q_I$ and is contained in $Q_{I_1}H$ for a proper arc $I_1$ with $I\Subset I_1$. Given $J$, use ⟨1⟩3 with a generic $\ell>1-|J|$ to get $Q\in\mathcal A(J)$. For every proper $J$, $Q\in\mathcal A(J')$ commutes with $\mathcal G(J)=\mathcal A(J')'\supset\mathcal A(J)$. The remaining commutations are ⟨1⟩2 and covariance. Finally let $a\in\mathcal A(J)$ and $a\Omega=0$. Since $J''=J$, $a$ commutes with $\mathcal G(J')=\mathcal A(J)'$. So it kills $\overline{\mathcal G(J')\Omega}=QH$. The converse is $Q\Omega=\Omega$.

**Remarks.** The proof uses the unit gap only through the simplicity of the vacuum line in PR137.1 and in the spatial motion. It uses no wave law, no change of circumference and no crossing of cylinders. The statement resembles the Reeh–Schlieder theorem. The usual proof uses positive generators for enough translations to cover space. Here the spatial motion has no positive generator, and no lower bound on the spread of a short arc under time evolution is assumed. Step ⟨1⟩4 takes the place of that argument.

## 9. Preparation and the hidden part

**Output PR137.8.** Assume (H) and (G$_1$).

(a) If condition (I) of [PR1](../principle.md#2-a-criterion-for-any-unitary-input) holds at one $b>0$ on **one** proper arc, then it holds at every $b>0$ on every proper arc. This is the case exactly when $Q=1$ on every common extraction.

(b) If also (G) holds and $\mathcal C$ is nontrivial, then on every common extraction $QH_p$ is infinite-dimensional for every simple $p\ne1$.

**⟨1⟩1.** If (I) holds on one proper arc $J$ at one $b$, then $Q=1$ on every common extraction.

> **⟨2⟩1.** For every $\varepsilon>0$ there is $L$ such that at all late sizes $\operatorname{Tr}(e^{-bD_n}F)\le L\langle\Omega_n,F\Omega_n\rangle+\varepsilon$ for all $F\in\mathcal A_n(J)$ with $0\le F\le1$.
>
> **Proof.** [M1 (2)](../overlap.md#1-one-sided-continuity-at-the-end-of-the-interval), applied to the one algebra $\mathcal A_n(J)$ with the normalisation of [M2 ⟨1⟩1](../overlap.md#2-a-test-on-finite-chains), turns (I) on $J$ into this domination.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** Take $J_0\Subset J$. By PR137.7, $1-Q\in\mathcal A(J_0)$. It is a positive contraction, so it is implemented by some $F_n\in\mathcal A_n(J)$ with $0\le F_n\le1$. For this, take contractions $a_n$ implementing $1-Q$ and $F_n=a_n^*a_n$. Then $\langle\Omega_n,F_n\Omega_n\rangle\to0$ and $\operatorname{Tr}(e^{-bD_n}F_n)\to\operatorname{Tr}(e^{-bD}(1-Q))$ by trace-norm convergence. By ⟨2⟩1 the limit is at most $\varepsilon$ for every $\varepsilon$. Since $e^{-bD}>0$, $Q=1$.

**⟨1⟩2.** If $Q=1$ on every common extraction, then (I) holds at every $b>0$ on every proper arc.

**Proof.** Let $J$ be the arc on which (I) is to be tested, and let $I_0\Subset I$ with $I$ an arc compactly inside $J'$. By (7), $\mathcal G(I_0)\Omega$ is dense in $H$. Every element of $e_p\mathcal G(I_0)e_1$ is implemented by endpoints inside $I$, by [V4 ⟨1⟩3](../vacuum.md#4-the-intrinsic-local-net), which uses only L83.3, L78.3 and A54.2. So [V4 (4)](../vacuum.md#4-the-intrinsic-local-net) holds for $I$ on a further extraction of every size sequence. (H) bounds the heat at every positive time. The converse part of V4, with $\beta_0=b/2$ in V2, gives the domination test (V) at the given $b>0$ on $J$. M2 turns it into (I).

**⟨1⟩3.** Assertion (b) holds.

**Proof.** Repeat [PR137.4 ⟨1⟩5](survival.md#5-every-charge-survives-with-a-local-preparation) with $QH_p$ in place of $H_p$. The limiting slices $S_j^{(l)}$ intertwine $\mathcal A(J)$ for every $J$ whose closure avoids the coupon arc. So $S_j^{(l)}\Omega\in QH_p$ by (7). At a fixed window and a fixed heat time $s>0$ the limiting heat sum is a partial trace of the limiting tensor against $e^{-sD_p}$. So it may be evaluated in an eigenbasis of the limiting $D_p$ adapted to $Q$. This change of basis is made after the limit in $n$, since vectors that are degenerate in the limit can have different energies at finite size. The time is removed afterwards, at a fixed window. Terms with $f$ orthogonal to $QH_p$ vanish. If $\dim QH_p=m_0<\infty$, at most $m_0$ terms remain, and the contradiction of ⟨1⟩5 ⟨2⟩QED applies.

**⟨1⟩QED.** The output follows.

**Proof.** Steps 1–3 are the assertions. (I) on every arc implies (I) on one.

So condition (I) of PR1 may be tested on a single arc of any convenient length, for example half of the ring. For reflected bonds [PR11–PR13](../windows.md) reduce (I) in other ways, so the reduction to one arc matters mainly outside that class. The failure of (I) has one meaning on all arcs: on some common extraction there is a nonzero projection $1-Q$, measurable in every arc, on states that no local operation prepares from the vacuum. On an irregular size schedule other extractions may have $Q=1$. Part (b) says that these states never carry the only copies of a charge.

## 10. Unitary charged operations on the reachable space

**Inputs.** (H) and (G) for a nontrivial unitary fusion category, and a common extraction refined as in V4 ⟨1⟩5 ⟨2⟩1 so that all bounded weak tuples of coupons and conjugates on a countable basis of arcs are full-sequence limits. Write
$$
 H^0=QH,\qquad H^0_p=QH_p,\qquad \mathcal A^0(J)=\mathcal A(J)Q,\qquad N^0(J)=\mathcal A^0(J)|_{H^0_1}.
$$
For a central object $q$ the space $H^0_q$ is defined by simple resolution. Implementation means norm convergence in the whole output on each physical input, with adjoints.

**Output PR137.9.** Let $I$ be a proper arc.

(a) The restriction $\mathcal A^0(I)\to N^0(I)$ is a normal isomorphism. The vacuum is separating for $\mathcal A^0(I)$, and cyclic for $N^0(I)$ on $H^0_1$.

(b) For every simple $p\in Z(\mathcal C)$ there is a unitary $U_p:H^0_1\to H^0_p$, extended by zero to $(1-Q)H_1$, that is implemented by uniformly bounded coupons on cells inside $I$. The same coupons implement, for every simple $q$, a map $T^p_q$ on $H_q$ whose restriction $H^0_q\to H^0_{pq}$ is unitary. The restriction is determined by $U_p$. In particular every $H^0_p$, including $H^0_1$, is infinite-dimensional.

(c) On $H^0$ these families satisfy the identities of [A70.1 (1) and A70.3 (2)–(3)](../../charged-spectators.md). They compose according to the tensor product of $Z(\mathcal C)$, conjugates are given by A54.2, and operations on disjoint arcs in one chart exchange with its braiding. Finite products with bounded physical times are implemented without intermediate heat.

(d) If $o\in I$ and $I_1,I_2$ are the components of $I\setminus\{o\}$, then $N^0(I)=N^0(I_1)\vee N^0(I_2)$. The commutant of $N^0(I)$ on $H^0_1$ lies in $N^0(K)$ for every proper arc $K\supset\overline{I'}$.

**⟨1⟩1.** Assertion (a) holds. If $J$ is proper and $\overline{I'}\subset J$, then $\mathcal A^0(J)'=\mathcal A(J)'Q$ on $H^0$, and every element of $Qe_p\mathcal A(J)'e_1Q$ is implemented by bounded coupons inside $I$.

**Proof.** If $aQe_1=0$ for $a\in\mathcal A(I)$ then $a\Omega=0$, so $aQ=0$ by PR137.7. The restriction is normal and injective, hence an isomorphism onto a von Neumann algebra. Separation is PR137.7. For cyclicity, elements of $e_1\mathcal G(I_0)e_1$ with $I_0\Subset I$ are implemented by words inside $I$ by V4 ⟨1⟩3, so they lie in $N(I)$, and (7) applies. The commutant formula holds because $Q$ is a projection in $\mathcal A(J)\cap\mathcal A(J)'$. The implementation is V4 ⟨1⟩3, which uses no separation, applied to an element of $e_p\mathcal A(J)'e_1$, since $Q\in\mathcal A(J)'$.

**⟨1⟩2.** Every bounded weak tuple of a coupon and its conjugate inside $I_0\Subset I$ has a simultaneous implementation $(T_q,S_q)_q$ inside $I$. The maps commute with $Q$. On $H^0$ the whole family is determined by $T_1\Omega$, and vanishes there if $T_1\Omega=0$. The identities of (c) hold on $H^0$, with the neutral words on their right sides replaced by the elements of $\mathcal A^0(I)$ whose restriction to $H^0_1$ is the displayed unit-sector operator.

> **⟨2⟩1.** The simultaneous implementation exists.
>
> **Proof.** This is V4 ⟨1⟩5 ⟨2⟩1–2. It averages over small times on the larger arc by V3 ⟨1⟩4 and uses L60 §3 and the heat limit, but no separation.
>
> **⟨2⟩2.** $T_qQ=Q_{pq}T_q$ and $S_qQ=Q_{\bar pq}S_q$, where $Q_{r}$ acts on $H_r$ for a composite $r$ as $Q$ on each simple summand. Below $Q$ stands for all of these.
>
> **Proof.** Choose a proper arc $J$ disjoint from a neighbourhood of the coupon supports. By PR137.7 $Q\in\mathcal A(J)$ is implemented jointly by words disjoint from the coupons. They intertwine by A70.1. Pass to the limit of products.
>
> **⟨2⟩3.** If $T_1\Omega=0$ then $T_qQ=0$ and $S_qQ=0$ for all $q$.
>
> **Proof.** The words $t^\sharp t^{\sharp*}$ implement jointly some $0\le a\in\mathcal A(I)$ with $T_q^*T_q=\pi_q(a)$ by A70.1 (1). Since $\langle\Omega,a\Omega\rangle=0$, $a^{1/2}\Omega=0$ and $aQ=0$. So $T_qQ=0$. By ⟨2⟩2 also $QT_{q,v}=0$, and $T_{q,v}^*Q=0$. The second line of A70.1 (1) gives $S_wQ=0$ for all $w$, since the $K(\widetilde v)$ resolve $\bar pw$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** Apply ⟨2⟩3 to differences after padding into one chart. The finite identities pass to the limit by L60 §2. The neutral words on the right sides converge jointly to elements of $\mathcal A(I)$, whose restrictions to $H^0$ are determined by their restrictions to $H^0_1$ by (a).

**⟨1⟩3.** For each simple $p$ and proper arc $J$, the action $\pi^0_p$ of $\mathcal A^0(J)$ on $H^0_p$ is faithful.

**Proof.** $H^0_p\ne0$ by PR137.8(b). This is [V5 ⟨1⟩1](../vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) on $H^0$. Let $R$ be the join over $I_0\Subset J$ of the support projections in $N^0(I_0)$ of the kernels of $\pi^0_p$. By L83.3 (6), short time translates of these projections are kernel projections on slightly larger inner arcs. Positivity of $D$ gives invariance of the range of $R$ under all times, as in ⟨1⟩2 of PR137.7. So $R\Omega\in\mathbb C\Omega$, and $R$ is $0$ or $1$ on $H^0_1$ by separation. The image of $R$ on $H^0_p$ is zero by normality. If $R=1$ the unit would act as zero on $H^0_p\ne0$. Hence $R=0$. For a given arc apply this to a larger proper arc.

**⟨1⟩4.** $\dim H^0_1>1$.

> **⟨2⟩1.** Suppose $\dim H^0_1=1$. Let $B_1,\dots,B_m$ be unit-sector maps of families in one arc, of charge $p\ne1$, with $B_i\Omega$ orthonormal, and let $C_i$ be their conjugates. Then $d_p^{-1}\le\|C_i\Omega\|^2$ and $\sum_i\|C_i\Omega\|^2\le d_p$.
>
> **Proof.** By (a) $\mathcal A^0(I)$ consists of scalars. With $v_0=\bar R_p/\sqrt{d_p}$, the polarised first line of A70.1 (1) gives $T^{*}_{i,\bar p}T_{j,\bar p}=\delta_{ij}$ on $H^0_{\bar p}$. So the range projections on $H^0_{p\bar p}$ are orthogonal. Compress their sum to the unit channel $v_0$. By the second line the $i$th term is $S_{i,1}^*S_{i,1}/d_p$, which is the scalar $\|C_i\Omega\|^2/d_p$. This gives the upper bound. Exchange $B_i$ and $C_i$. One such term is $\|B_i\Omega\|^2/d_p$, and it is at most $\|S_{i,p}Q\|^2=\|C_i\Omega\|^2$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** So $m\le d_p^2$. The vectors $B\Omega$ from one arc form a linear space that is dense in $H^0_p$ by (7) and ⟨1⟩1. Then $\dim H^0_p\le d_p^2$, against PR137.8(b). A simple $p\ne1$ exists since $\mathcal D>1$.

**⟨1⟩5.** $N^0(J)$ is properly infinite for every proper arc $J$.

**Proof.** Use [V5 ⟨1⟩3](../vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) on $H^0_1$. Its inputs are the propagation inclusion, positivity, the simple vacuum line, separation, and the density of $N^0(I_0)\Omega$ for every arc. These are L83.3 (6), (G) and (a). In detail, the join of ranges of commutators in $N^0(I_0)$, $I_0\Subset J$, is stationary and equals $0$ or $1$. If it is $0$, a self-adjoint $a\in N^0(I_0)$ commutes with its short translates. The vacuum expectation of $[a,e^{itD}ae^{-itD}]$ is $2i\sum_{h>0}\|P_ha\Omega\|^2\sin(th)=0$ for small $t$. Integration gives $\sum_{h>0}\|P_ha\Omega\|^2(1-\cos(th))/h=0$, so $a\Omega\in\mathbb C\Omega$, against density and ⟨1⟩4. So the join is $1$. A nonzero finite central summand $zN^0(J)$ would, by [A69.1](../../charge-unitaries.md#1-a-finite-algebra-with-a-common-cyclic-vector) with the vector $z\Omega$, equal $zN^0(I_0)$ for every inner arc. Two disjoint inner arcs would make it abelian, against the join.

**⟨1⟩6.** For every simple $p$ there is a unitary $U_p:H^0_1\to H^0_p$ in $Qe_p\mathcal A(J)'e_1Q$, for any proper $J\supset\overline{I'}$.

**Proof.** In $\mathcal M=\mathcal A^0(J)'$ on $H^0$ the projections $e_1Q$ and $e_pQ$ have central support one. Indeed a central projection of $\mathcal M$ lies in $\mathcal A^0(J)$, and if it kills either projection it vanishes by (a) or ⟨1⟩3. Take an open arc $J_1$ disjoint from $J$. By locality $\mathcal A^0(J_1)\subset\mathcal M$. Its image in the corner of $e_1Q$ or $e_pQ$ is a unital copy of $N^0(J_1)$ by (a) and ⟨1⟩3, and is properly infinite by ⟨1⟩5. So both projections are properly infinite. They are equivalent by the comparison results quoted in [A69.3](../../charge-unitaries.md#3-a-unitary-preserving-all-exterior-measurements), as in its ⟨1⟩1–2 and QED.

**⟨1⟩7.** Assertion (b) holds.

> **⟨2⟩1.** By ⟨1⟩1–2, $U_p$ is implemented inside $I$ by coupons with a simultaneous family $(T_q,S_q)$, and $T_q^*T_q=1$ on $H^0_q$.
>
> **Proof.** The element $a\in\mathcal A(I)$ of ⟨1⟩2 ⟨2⟩3 satisfies $aQe_1=U_p^*U_p=Qe_1$. So $(a-1)\Omega=0$ and $aQ=Q$.
>
> **⟨2⟩2.** For two such unitaries $U_p,U'_p$ with families in one chart, $T_qH^0_q=T'_qH^0_q$. Hence $T_qT_q^*|_{H^0_{pq}}$ commutes with $D$.
>
> **Proof.** The polarised first line of A70.1 (1) gives $T_q^*T'_q=\pi_q(a')$ on $H^0_q$ with $a'Q\in\mathcal A^0(I)$ restricting to the unitary $U_p^*U'_p$ on $H^0_1$. By (a) $a'Q$ is unitary, so $T_q^*T'_q$ is unitary on $H^0_q$. Two isometries with unitary $T_q^*T'_q$ have the same range. Since $\overline{I'}\subset J$ in ⟨1⟩6, the coupons can be taken in one arc compactly inside $I$. Fix a larger arc $I_2\Subset I$ that contains the coupon supports of $U_p$ and of its translates for all $|t|<t_0$. The translates are unitaries of the same kind localised in $I_2$, and the comparison above is made there. So the range is invariant under these times, and by iteration under all times.
>
> **⟨2⟩3.** $S_1\Omega\ne0$ and $S_w^*S_w=d_p$ on $H^0_w$ for every $w$.
>
> **Proof.** If $S_1\Omega=0$, ⟨1⟩2 applied to the conjugate family gives $T_1Q=0$, which is false. Let $v_0=\bar R_p/\sqrt{d_p}:1\to p\bar p$ and let $E$ be the range projection of $T_{\bar p}$ on $H^0_{p\bar p}$. By the second line of A70.1 (1), $T_{\bar p}^*K(v_0)^*\Omega$ is $d_p^{-1/2}S_1\Omega$ up to the unitary $K(\widetilde v_0)$, so it is nonzero. The vectors of energy zero in $H^0_{p\bar p}$ are the multiples of $K(v_0)^*\Omega$, by (G) and because the unit occurs once in $p\bar p$. As $E$ commutes with $D$, it fixes this vector. Compressing $E$ to the channel $v_0$ gives $S_1^*S_1/d_p$, so $S_1^*S_1\Omega=d_p\Omega$. This is the action on the unit sector of an element of $\mathcal A(I)$, so ⟨1⟩2 and (a) give $S_w^*S_w=d_p$ on $H^0_w$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** Fix a simple $w$. The third line of A70.1 (1) gives $\sum_{q,v}(d_q/d_w)T_{q,v}T_{q,v}^*=d_p$ on $H^0_w$, and $\sum_q\dim\operatorname{Hom}(w,pq)\,d_q/d_w=d_p$. Each $T_{q,v}T_{q,v}^*$ is a compression of the projection $T_qT_q^*$, hence at most $1$. So each equals $1$ on $H^0_w$. The positive operator $1-T_qT_q^*$ on $H^0_{pq}$ has zero diagonal blocks in the channel decomposition, hence vanishes. This is [A71.1](../../charged-fusion.md#1-saturation-from-the-simple-ground). Finally $\dim H^0_1=\dim H^0_p=\infty$ for any $p\ne1$.

**⟨1⟩8.** Assertion (d) holds.

> **⟨2⟩1.** Let $B:H^0_1\to H^0_p$ be bounded and intertwine $\mathcal A^0(J)$ for every proper arc $J$ with $o\notin\overline J$. Then $B=0$ for $p\ne1$ and $B$ is a scalar for $p=1$.
>
> **Proof.** Extend $B$ by zero. It lies in $e_p\mathcal A(J)'e_1$ for each such $J$. By V4 ⟨1⟩3 and ⟨1⟩2 it is implemented by bounded coupons on arcs of radius $1/k$ about $o$, for every $k$. Truncation as in G3 ⟨1⟩1 makes the implementing exterior intertwiners of norm at most $\|B\|$, and A54.2 then bounds the coupons by $\sqrt{d_p}\|B\|$ for every $k$. PR137.1 with the constant sequence $B_k=B$ gives $B\Omega=0$ if $p\ne1$, and $(B-\lambda)\Omega=0$ if $p=1$. The square $B^*B$ is implemented by neutral words near $o$, so ⟨1⟩2 gives $B=0$ on $H^0_1$, and likewise for $B-\lambda$.
>
> **⟨2⟩2.** Let $d$ be a contraction on $H^0_1$ commuting with $N^0(I_1)\vee N^0(I_2)$. Then $d\in N^0(K)$ for every proper arc $K\supset\overline{I'}$ with $o\notin\overline K$.
>
> **Proof.** Extend $d$ by zero. It commutes with $N(I_1)\vee N(I_2)$ since $Q$ does. Follow [G3 ⟨1⟩1–4](../puncture.md#3-strong-additivity-on-the-unit-space). Its steps 1–2 use L78.3, P1–P3 and G1 and no separation. They give tensors $Z_{r,j}$ with G3 (5) for $D=d$ and all $r\in\operatorname{Irr}Z(\mathcal C)$. In a cluster limit $j\to\infty$ each right slice intertwines $\mathcal A(J)$ for $o\notin\overline J$. It commutes with $Q$ for the same reason. By ⟨2⟩1 its restriction to $H^0_1$ is zero for $r\ne1$ and scalar for $r=1$. So on $H_1\otimes H^0_1$ the unit tensor is $A\otimes1$ with a slice $A\in N(K)$, and the others vanish on $H_r\otimes H^0_1$. For an eigenvector $\eta\in H^0_1$, G3 (5) gives $d\eta=A\eta$ after $j\to\infty$ and $s\downarrow0$, as in G3 ⟨1⟩4. So $d=AQ$ on $H^0_1$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** For $I_0\Subset I$ choose $K$ in ⟨2⟩2 disjoint from $I_0$. Then $d$ commutes with $N^0(I_0)$, and with $N^0(I)$ by inner continuity. Take commutants on $H^0_1$. The reverse inclusion is isotony. For the last assertion of (d), an element of $N^0(I)'$ on $H^0_1$, extended by zero, lies in $e_1\mathcal A(I)'e_1$, because $\mathcal A(I)$ is diagonal in the punctures. V4 ⟨1⟩3 implements it by neutral words compactly inside $K$. The limit lies in $N(K)$ and commutes with $Q$.

**⟨1⟩QED.** The output follows.

**Proof.** (a) is ⟨1⟩1, (b) is ⟨1⟩7, (c) is ⟨1⟩2 with L60 §2, and (d) is ⟨1⟩8.

**On which space.** Write $H=QH\oplus(1-Q)H$. The lattice heat traces converge to the trace over all of $H$. The three rows must be kept apart.

| | Under (H) and (G) |
|---|---|
| **On all of $H$** | ordered heat limits, the joint local net $\mathcal A(I)$ with locality and propagation, the motion $V$, the normal product map P3 for separated arcs, bounded word representatives of elements of $\mathcal A(I)$ and bounded coupon representatives of local endpoints on unit inputs, simultaneous implementations of bounded weak coupon tuples after selection and local averaging, with adjoints and with products at bounded physical times, every charge with $\dim H_p=\infty$ for $p\ne1$, and $Q$ itself in every $\mathcal A(I)$ |
| **Guaranteed on $QH$** | $\Omega$ separates $\mathcal A(I)Q$ and is cyclic for its commutant on $QH$, $\Omega$ is cyclic for $N^0(I)$ on $H^0_1$, in a fixed common chart a family is determined by its vacuum vector, $\mathcal A(I)Q$ acts faithfully on every $H^0_p$, unitary charged operations, their fusion and exchange as identities determined by the unit sector, strong additivity of $N^0$ |
| **On $(1-Q)H$** | nothing beyond the first row. No local operation maps the vacuum to a vector with a component there. Its charges and their multiplicities are not prescribed, and no second vacuum, wave law or conformal structure is claimed |

A given bounded lattice sequence need not converge in the full output norm, and its square need not converge to the square of its weak limit. The representatives in the first row are in general new ones, obtained by averaging over short times in a collar and then shrinking the averaging time after the size limit. The vacuum is not cyclic for the joint neutral algebra on $QH$, since that algebra preserves each puncture. If $Q\ne1$, a family is not determined on the hidden part by its action on $\Omega$. For example the words that implement $1-Q$ and the zero word agree on $\Omega$.

**What is recovered.** For every nontrivial unitary fusion category, (H) and (G) alone give the following on a space reached from the vacuum. All simple charges of $Z(\mathcal C)$ are present. For each $p$ and each open arc one operation, unitary from $H^0_1$ to $H^0_p$, has bounded coupons on the lattice. The represented coupon families have real-time products, adjoints, and the fusion and exchange of $Z(\mathcal C)$ on their channels. Recovery of the full sector category with all its bounded intertwiners is a further theorem and is not part of PR137.9. None of this uses preparation, energy regularity, a wave law, reflection or integrality. The unitaries act between limiting spaces. No finite-size unitarity, circuit depth or rate is claimed.

## 11. What remains for the conformal conclusions

The conclusions of PR1 on conformal nets, indices, the full sector category and the return of $\mathcal C$ also use its conditions (II) and (III). Their proofs use (I) through separation, density and V5. PR137.7–9 supply these three facts on $H^0$. The step to the conformal conclusions on $H^0$ is examined in a [separate note](conformal.md) and is not claimed here.

## 12. Controls

- **[PR15](../coexistence.md).** It has gapped states on the all-unit string next to a critical string, in the unit sector and in punctures with $\operatorname{Hom}(Fp,1)\ne0$. (H) and (G) hold and (I) fails on every arc, in agreement with PR137.8(a). The space $QH$ excludes the hidden states, and PR137.9 gives all charges on the string.
- **[PR14](../families.md).** (I) holds, so $Q=1$. PR137.9 gives nothing beyond V5, and the two speeds remain. Unitary charged operations do not imply one speed.
- **[PR51.6](../charged-order.md#5-what-this-number-sees-and-what-it-misses).** (H), (G$_1$) and (I) hold and (G) fails. PR137.7 applies with $Q=1$, and the reachable charges have energy zero. PR137.8(b) and PR137.9 do not apply. In PR137.1 a point charge then has a zero-energy output that need not vanish.
- **Trivial centre.** For $\mathcal C=\mathrm{Vec}$ PR137.7 and PR137.8(a) hold and may be empty, for example with $H_1=\mathbb C\Omega$. A separate nontriviality test is still needed, as in PR1.

**Scope.** No interaction satisfying (H) and (G) is constructed. The common extraction is not unique, and nothing here compares two extractions or two circumferences. The projection $Q$ is a limit object. Its lattice representatives are bounded words on any chosen arc with no bound on their complexity. PR137.7 is qualitative and gives no rate at which short arcs reach a given state.
