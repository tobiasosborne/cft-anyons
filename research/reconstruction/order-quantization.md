# Do the joint gap and local preparation force every charge to survive?

*19 December 2026. PR59, proposed.*

A loop around the bridge between two windows acts by the double-crossing character on the charge carried by that bridge. Averaging the loops of a fusion subcategory gives a finite conditional expectation. If only a proper fusion subcategory survives at bounded energy, the order loss is bounded by the logarithm of its dimension on every fixed separated pair. Shrinking the complementary windows forces the order loss above that bound.

## 1. Conditional expectations from charge loops

**Inputs.** Let $\mathcal C$ be a unitary fusion category in [A1](../annulus-lattice.md) conventions, $\mathcal Z=Z(\mathcal C)$, $F$ the forgetful functor and $\mathcal D=\sum_{a\in\operatorname{Irr}\mathcal C}d_a^2$. Work on a finite unit ring in the four-arc setup of [PR51.1](charged-order.md#1-two-windows-and-the-charge-between-them), including full simple support (F) for each of the four words. Let $X,Y$ be the two window words. Write $M$ for the joint commutant of the gap algebras and $N$ for the join of the window word algebras. Let $E:M\to N$ be the conditional expectation of PR51.1 (3). By [PR6 G1](puncture.md#1-cutting-the-commutant-at-two-gaps) and PR51.3(b) step 2, represent $M$ by natural families $y_B\in\operatorname{End}(X B Y)$ for $B\in\mathcal C$, determined by their components at simple $B=a$. The faithful trace is $\tau_M(y)=\sum_a d_a\operatorname{Tr}_{XaY}(y_a)$. A charge-$p$ component is the subspace spanned by the pairs $B_p(t)^*B_p(u)$ of G1 for that one simple $p$.

**Output PR59.1.** For any full fusion subcategory $\mathcal E\subseteq\mathcal Z$, the projection $P_{\mathcal E}$ onto the charge components with $p\in\mathcal E$ is a $\tau_M$-preserving conditional expectation. Its range $M_{\mathcal E}$ contains $N$. With $\mathcal E'$ the centraliser of $\mathcal E$, for $x\in M$ positive,
$$
            x\le\dim(\mathcal E')P_{\mathcal E}(x),\qquad
            P_{\mathcal E}(x)\le\dim(\mathcal E)E(x),\qquad
                         E P_{\mathcal E}=E .                        \tag{1}
$$
Here $\dim(\mathcal E)=\sum_{p\in\operatorname{Irr}\mathcal E}d_p^2$, and the normalisations involve the actual categorical dimensions.

**⟨1⟩1.** For simple $z\in\mathcal Z$ the maps $L_z:M\to M$ with components
$$
 (L_z y)_B=\operatorname{ptr}_{Fz}^L
                 \big((e_X^{z*}\otimes1_{BY})\,y_{Fz B}\,(e_X^z\otimes1_{BY})\big)  \tag{2}
$$
are completely positive. The normalised maps $L_z/d_z$ are unital and preserve $\tau_M$, and $L_1=\mathrm{id}$.

> **⟨2⟩1.** Formula (2) defines a natural family and is completely positive.
>
> **Proof.** Naturality follows by moving an arrow in $B$ through $y_{Fz B}$, the crossings on $X$ and the partial trace on $Fz$. Evaluation on $Fz B$ is a star homomorphism by the natural direct-sum action on intermediate simples. Unitary conjugation is completely positive. The left partial trace is cup compression by A1 (P) and is completely positive also with arbitrary matrix amplifications. It sends the identity to $d_z1$, giving the unital normalisation. The unit crossing and partial trace give $L_1=\mathrm{id}$.
>
> **⟨2⟩2.** $\tau_M(L_z y)=d_z\tau_M(y)$.
>
> **Proof.** By A1 (P) and cyclicity, the trace of the $a$ component of (2) equals $\operatorname{Tr}_{X Fz a Y}(y_{Fz a})$. Resolve $Fz a$ into simples $b$. Naturality of $y$ gives
> $$
> \tau_M(L_z y)=\sum_b\left(\sum_a d_a[ Fz a:b]\right)
>                                     \operatorname{Tr}_{X b Y}(y_b).
> $$
> By rigidity $[Fz a:b]=[\overline{Fz}b:a]$, whose $d_a$-weighted sum is $d_zd_b$. Substitution gives the identity.
>
> **⟨2⟩QED.** The claims follow from the two substeps.

**⟨1⟩2.** The scalar action of $L_z$ on the charge-$p$ component is $\overline{\chi_p(z)}$, where $\chi_p$ is the inverse double-crossing character of [A78.1](../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings).

> **⟨2⟩1.** Write $b=Fp$, $a=Fz$, $l=e_X^p t^*:X\to X b$ and $r=u:b Y\to Y$ for a pair of coupons. Apart from its scalar twist phase, the natural family $y_B$ of the pair is
> $$
>               (1_{XB}\otimes r)(1_X\otimes e_B^p\otimes1_Y)
>                                   (l\otimes1_{BY}).
> $$
>
> **Proof.** This is G1 (2), after expanding $e^p_{XB}$, and it extends to every $B$ by naturality.
>
> **⟨2⟩2.** Substitution in (2) inserts the left partial trace of $c_{p,z}c_{z,p}$ on $a b$, acting on the $b$ line between $l$ and $e_B^p$.
>
> **Proof.** Expand $e^p_{aB}=(1_a\otimes e^p_B)(c_{p,z}\otimes1_B)$. In the initial segment of the product use naturality of $e^z$ at $l$, in the form
> $$
>          (l\otimes1_a)e_X^z
>               =(1_X\otimes c_{z,p})(e_X^z\otimes1_b)(1_a\otimes l).
> $$
> The consecutive $c_{z,p}$ and $c_{p,z}$ give $M_{z,p}=c_{p,z}c_{z,p}$ on $a b$. The operators $l$ and $e_B^p,r$ are now outside the trace by the partial-trace identity (P), leaving the map on $X b$
> $$
> \operatorname{ptr}_a^L\big((e_X^{z*}\otimes1_b)(1_X\otimes M_{z,p})(e_X^z\otimes1_b)\big).
> $$
> To evaluate it, slide $e_X^z$ through the cup and cap of the $a$ line. Naturality at the central standard cup and the hexagons give
> $$
> (1_{\bar a}\otimes e_X^z)(R_a\otimes1_X)
>         =( (e_X^{\bar z})^*\otimes1_a)(1_X\otimes R_a).
> $$
> The matching cap is the adjoint. The two crossings of $\bar a$ with $X$ commute through the double crossing on $a b$ and cancel, leaving $1_X\otimes\operatorname{ptr}_{a}^L(M_{z,p})$. The twist phase from ⟨2⟩1 is unchanged.
>
> **⟨2⟩QED.** The partial trace in ⟨2⟩2 is central and scalar by simplicity of $p$. It is the adjoint of the inverse double-crossing partial trace defining $\chi_p(z)$, so the scalar is $\overline{\chi_p(z)}$. Apply linearity to the G1 decomposition.

**⟨1⟩3.** For any full fusion subcategory $\mathcal E$ the average
$$
          P_{\mathcal E}=\frac1{\dim\mathcal E'}
                                        \sum_{z\in\operatorname{Irr}\mathcal E'}d_z L_z  \tag{3}
$$
is the trace-preserving expectation in the output.

> **⟨2⟩1.** Formula (3) is a unital completely positive trace-preserving projection with range the charge components in $\mathcal E$.
>
> **Proof.** By step 1 it is a convex combination of the normalised maps. By step 2 and the character sum of A78.1 step 4, its eigenvalue on charge $p$ is the indicator that $p\in(\mathcal E')'$. By A78.1, the dimensions of $(\mathcal E')'$ and $\mathcal E$ agree, and the inclusion $\mathcal E\subseteq(\mathcal E')'$ follows from double-crossing symmetry, hence the subcategories agree. G1 gives the stated range.
>
> **⟨2⟩2.** The range is a unital star algebra, and $P_{\mathcal E}$ is bimodular over it.
>
> **Proof.** For any fixed element $b$ of the projection, the completely positive Schwarz inequality gives $P_{\mathcal E}(b^*b)\ge b^*b$. Trace preservation and faithfulness give equality, and the same holds for $bb^*$. For the $a$ block of (3) the compression is the direct sum of the cup isometries
> $$
> (1_{\overline{Fz}}\otimes e_X^z\otimes1_{aY})
>              (R_{Fz}/\sqrt{d_z}\otimes1_{X a Y})
> $$
> with weights $d_z/\sqrt{\dim\mathcal E'}$. The representation in the corresponding summand is $y\mapsto1_{\overline{Fz}}\otimes y_{Fz a}$. If $V$ is the compression isometry and $\rho$ the direct sum representation, the first equality says $(1-VV^*)\rho(b)V=0$. The adjoint equality does the same for $b^*$. Thus $P_{\mathcal E}(b x)=b P_{\mathcal E}(x)$ and $P_{\mathcal E}(x b)=P_{\mathcal E}(x)b$, proving the subalgebra and bimodule claims.
>
> **⟨2⟩QED.** The range contains the unit charge component $N$, by G1 and PR51.4. The resulting unital positive projection is the claimed expectation. For the trivial subcategory its expectation equals $E$ by trace preservation and the range $N$.

**⟨1⟩QED.** For positive $x$, the unit term of (3) gives its first inequality in (1). For $y=P_{\mathcal E}(x)$, each $L_z$ with $z\in\mathcal E'$ has $L_z y=d_z y$ by steps 2–3 and trivial double crossing on this range. The full loop average for $E$ therefore gives $E(y)\ge(\dim\mathcal E'/\mathcal D^2)y=y/\dim\mathcal E$ by A78.1. Since $E$ keeps only the unit component and $P_{\mathcal E}$ fixes it, $E(y)=E(x)$.

## 2. Bound on the order loss when charges disappear

**Inputs.** Use the finite rings, vacuum states and common energies of [PR1 §1](principle.md#1-the-underlying-data) on any schedule tending to infinity. Assume $D_n\ge0$, with a chosen zero vector $\Omega_n$ in the unit copy and the joint heat growth of PR1 §2. Choose a fixed pair of separated windows, with both gaps of positive angular length. Let $\omega_n$ be the state of $\Omega_n$, and use $N_n\subset M_n$, $E_n$ and $f_n(I)$ of PR51.1. On a given subsequence assume that for every simple $p$ outside a fixed full fusion subcategory $\mathcal E\subseteq\mathcal Z$, the bottom $D_{p,n}$ energy tends to infinity, allowing empty spaces. The subcategory is fixed on this subsequence.

**Output PR59.2.** For this pair of windows $\limsup_n f_n(I)\le\log\dim\mathcal E$ along the subsequence. This bound uses no uniform gap or preparation.

**⟨1⟩1.** On $M_n$, $\|\omega_n-\omega_n\circ P_{\mathcal E,n}\|\to0$.

> **⟨2⟩1.** For any simple $p$ outside $\mathcal E$, the vacuum expectation of the charge-$p$ component $x_{(p)}$ of a contraction $x\in M_n$ tends uniformly to zero.
>
> **Proof.** Use G1 for the presentation of this component. Its two tensor norms are bounded by a category constant and its presentation cost is at most exponential in $n$. Since the windows and their separation are fixed, [PR5 P2](separation.md#2-a-real-interval-from-microscopic-locality) gives one common real interval with uniform errors in the presentation. Apply [P1](separation.md#1-removing-intermediate-heat-uniformly) to the pair sums with zero exterior energy on $\Omega_n$. At $is$ the sum is bounded by $C_{\mathcal C}\operatorname{Tr}e^{-sD_{p,n}}$ by the tensor norm. If $e_{p,n}$ is its bottom, this trace is at most $e^{-s e_{p,n}/2}\operatorname{Tr}e^{-(s/2)D_n}$ by the spectral theorem. It tends to zero at each fixed $s>0$. By P1 (1) the upper limit of the real-zero expectation is bounded by $K s$ with the same constant for every presentation. Send $s\downarrow0$. This argument works for an arbitrary sequence of contractions, hence yields uniformity.
>
> **⟨2⟩QED.** By PR59.1 the difference of the two states tested on $x$ is exactly the sum of those expectations over the finitely many $p\notin\mathcal E$. Apply ⟨2⟩1 and take the supremum over contractions.

**⟨1⟩2.** If $w_n,w'_n,s_n$ denote the densities of $\omega_n,\omega_n\circ P_{\mathcal E,n},\omega_n\circ E_n$ with respect to the faithful trace $\tau_{M_n}$, then
$$
 S(w_n\|s_n)=S(w_n\|w'_n)+S(w'_n\|s_n),\qquad
                 w_n\le\dim(\mathcal E')w'_n,\qquad w'_n\le\dim(\mathcal E)s_n .  \tag{4}
$$

**Proof.** The inequalities dualise (1). Since the expectations preserve the trace and are bimodule maps, the densities are $w'_n=P_{\mathcal E,n}(w_n)$ and $s_n=E_n(w_n)$. Their support projections are nested by the inequalities. The spectral logarithms of $w'_n,s_n$ with value zero on the kernel belong to the range of $P_{\mathcal E,n}$. In the relative entropy their pairing against $w_n$ is therefore equal to their pairing against $w'_n$ by the trace-preserving expectation. Subtract the three entropy expressions to get the equality in (4). Passing between weighted and ordinary block densities does not change any relative entropy, because the logarithms of the central trace weights cancel.

**⟨1⟩QED.** The proof of PR51.2 step 3 applies to the first divergence in (4) with the domination constant $\dim\mathcal E'$ in place of $\mathcal D^2$. It tends to zero by step 1. The second divergence is at most $\log\dim\mathcal E$ by operator monotonicity of the logarithm and the second domination bound in (4). For singular densities restrict to the support of $s_n$ and take logs of $w'_n+\epsilon s_n$ dominated by $(\dim\mathcal E+\epsilon)s_n$, then send $\epsilon\downarrow0$ in the pairing against $w'_n$. This proves the claimed upper bound.

## 3. Survival on the full schedule

**Inputs.** Use the finite setup of [PR1 §§1–2](principle.md#2-a-criterion-for-any-unitary-input) for a generating site containing the unit and a fixed finite-range translation-invariant interaction. Assume a uniform **joint** gap above the simple unit ground, the joint heat growth of PR1 §2, and the joint preparation estimate (I) there. Equivalently for preparation use (V) on all fixed proper arcs at one fixed positive inverse temperature. The wave and compressed energy conditions are not inputs here. Work on any unbounded size schedule. Use the shrinking-window conclusion of [PR51.5](charged-order.md#4-tests-1-and-2-remove-charged-order) on its stated spectral and preparation hypotheses.

**Output PR59.3.** Every simple central puncture has a uniformly bounded lowest scaled energy on the full schedule. In particular the independent generator energies in spectral control of PR1 are redundant for nontrivial $\mathcal C$. Under the other hypotheses of PR1, the only spectral estimates required are the joint gap and heat growth.

**⟨1⟩1.** On each common extraction the actual surviving labels form a full fusion subcategory $\mathcal E$.

**Proof.** Joint heat and (I) give V3–V4 by [PR3 M2](overlap.md) and [PR2](vacuum.md#4-the-intrinsic-local-net). Use the given joint gap to invoke V5, including its case where the unit is the sole present label. The closure assertion in [V5](vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) concerns the actual present labels $p$ with $H_p\ne0$. Its additional conditional statement about prescribed generators is not used. By ordered energies the bottom in any label with $H_p=0$ tends to infinity on this extraction.

**⟨1⟩2.** One has $\dim\mathcal E=\mathcal D^2$ on the extraction.

**Proof.** If $\mathcal E$ were proper, choose $0<\eta<2\log\mathcal D-\log\dim\mathcal E$. First choose two separated complementary gaps of fixed small positive angular length so that their order is eventually bounded by $\eta$, using PR51.5. For this choice the other two windows are also proper separated arcs of fixed positive lengths, so all four words satisfy (F) at late sizes. The vector-state certainty relation PR51.1 (1) gives $f_n(I)\ge2\log\mathcal D-\eta$ on those windows. On the same extraction PR59.2 and step 1 give $\limsup f_n(I)\le\log\dim\mathcal E$, a contradiction. This selection uses positive separation before taking $n\to\infty$. PR51.5 needs the joint gap, heat growth and preparation already assumed here, and uses no spectral upper bounds on individual punctures.

**⟨1⟩QED.** By step 2 and positivity of simple dimensions, every simple is present on the extraction. If any fixed label had unbounded bottom energy on the full schedule, pass to sizes along which it diverges and repeat steps 1–2 on a further extraction of those sizes. Its physical space would be zero, a contradiction. There are finitely many labels, so one upper bound works eventually for all of them. The case of the trivial category still needs its separate nontrivial vacuum excitation test in PR1.

**Application.** With [PR58.3](order-gap.md#3-use-in-the-reconstruction-criterion) this removes the separate generator-response test there. Under the general pre-gap estimates of PR47.4, one fixed pair satisfying the order threshold in PR58 suffices for the missing spectral hypotheses. In the reflection setting, the unit purity, word window or half-turn test and vacuum wave of PR48, together with the fixed-window order threshold, suffice for PR1. The spectral bottom and the energies remain those of the same interaction and unit subtraction used in the tests. The original upper bounds for the even-ring examples follow without a separate generator estimate once their gap, heat and preparation have been established.
