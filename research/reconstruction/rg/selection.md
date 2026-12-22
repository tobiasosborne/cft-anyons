# Can a single sequence of good unit rings select a genuine fixed cylinder?

**PR134 · Proposal · 22 December 2026.** Unaudited proposal by GPT-6.3 Astra. See [Scope of the test](#scope-of-the-test) and the [guide](README.md#7-a-second-route-from-sparse-physical-data) for the local and marked conclusions. All new results await a different-model review. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Proposed conclusion.** Two unit tests on **one arbitrarily sparse sequence** suffice in addition to the global spectral premises. No relation between consecutive terms of this sequence is needed. The spectral proof uses the finite list of sectors of the conformal theory that the measurements produce on this sequence. It uses no target conformal theory. I cannot remove both tests or decide the problem from the two unmarked trace representations alone.

## Statement

**Global inputs.** Use [PR10 §§1–3](../pressure.md) with its nontrivial unitary fusion category, symmetric strand, generating whole cell $Y=uu$ containing the unit, fixed Hermitian bonds with (R), and the full late even schedule. Put $L_n=\sum(A_j+B_j)$, $h_j=-B_j-(A_j+A_{j+1})/2$, $\Lambda_n=\max\operatorname{spec} L_{1,n}$ and $D_n=n(\Lambda_n1-L_n)$ on the joint puncture space. Write $D_{p,n}$ for the restriction to label $p$. Use (H),(G) of DIL1, namely a bounded $Z_{1,n}(b_*)=\operatorname{Tr}e^{-b_* D_{1,n}}$ at one fixed $b_*>0$ and a simple joint zero with the rest of the joint spectrum in $[g,\infty)$ for fixed $g>0$. The ground lies in the unit. The first strict weighted ratio of PR10 (4) supplies both. The second strict ratio is unused.

**Sparse inputs.** Choose any even $N_i\to\infty$. Assume the following two tests only for $n=N_i$.

* At some fixed $b>0$, with $\omega_{n,b}$ the normalised unit heat state and $\omega_n$ the unit ground state,
$$
 \lim_{\epsilon\downarrow0}\limsup_i
 \sup_{\substack{|J|\le\epsilon N_i\\0\le X\le1,\ X\in\operatorname{End}(Y^{|J|})}}
             |\omega_{N_i,b}(X)-\omega_{N_i}(X)|=0 .                 \tag{S}
$$
This uses the entire word ball on a consecutive segment, as in [PR11 §3](../windows.md). Joint [PR1 §2 (I)](../principle.md) on this same sequence may be used instead.
* At some fixed $a,t,v>0$ and $0<r<1$, use the symmetric density above in [PR1 §§1,3](../principle.md). With $P_r(s)=\sum_m r^{|m|}e^{2\pi ims}$ and $G=P_{r e^{-tv}}+2r(e^{tv}-e^{-tv})\cos(2\pi s)$ require
$$
 \|e^{-(a+t)D_n}E_n(P_r)\Omega_n-e^{-aD_n}E_n(G)\Omega_n\|
                   \longrightarrow0 .                            \tag{P}
$$
Here $E_n(f)=\sum_m\widehat f_m E_{m,n}$ with $E_{0,n}=D_n$ and $E_{m,n}=n\sum_j e^{2\pi i m j/n}h_j$ for $m\ne0$. All measurements in (P) are on the unit ground. The speed is the same along this sequence.

**Output SEL.** Every locally uniform DIL1 limit taken with scales $N_i$ is fixed under **all** simultaneous dilations, with the original bulk subtraction and both discrete ordinary trace representations as in DIL2 (7)–(8). Every physical label has a nonempty list in this limit. No assertion of a simple spatial ground is needed. For every fixed inverse temperature there are sliding logarithmic windows and movable $2^a3^k$ squares where both the signed unit energy test D2 and the unit root test SC1 hold with unrestricted isometries. These windows concern the original rings, including sizes outside the sparse sequence.

The decisive steps are the even-translation identity in §2 and the representation on the whole circle in §3. They avoid a test of (P) on any second sequence at a prescribed ratio. Section 5 additionally identifies the physical vacuum representation at each smaller ratio $0<x<1/2$ and proves $a_0=v(c_++c_-)/24$ for the physical ground coefficient. The local comparison maps and the isometries in the last assertion of SEL have different scopes.

## 1. Which short measurements suffice?

**Inputs.** Use the global inputs. Whenever a limiting local algebra is used take ordered heat and inner algebra extractions from [L83 §3 (5)–(6)](../../local-time-limit.md), on the joint and unit spaces as needed. Inner means the join over compactly contained supports. Implementation means convergence on every physical input in the entire output space, also for the adjoint, as in [L78 §§3–4](../../local-reconstruction.md). Inner algebras persist on further selection by the two inclusions in L83 (5).

**Output SEL1.** If the source sizes $n$ and target sizes $m$ are even and $m/n\to x\in(0,1/2)$, one can take a further comparison with a normal unital surjective star homomorphism
$$
             \Phi_I:M_n(xI)\longrightarrow M_m(I)                 \tag{1}
$$
on the **limiting** inner algebras. Here subscripts denote the two sequences, $I$ is a lifted interval of length below one in turns, and the same cell positions are used on both rings. The source is the unit, and the target may be the unit or the joint space. One may use any prescribed countable set of charts, with consistency under restriction inside a common lift. Local time $s$ on the source becomes time $s/x$ on the target while both evolutions fit inside the chart, in the units $D$ or the same units $D/v$. Also, (S) on $N_i$ implies joint (I) there.

**⟨1⟩1.** The joint heat upper bound of PR10 T-C (5) and the compressed energy bound (II) hold on the full schedule.

**Proof.** T-A gives $Z_{z,n}\le d_z Z_{1,n}$ at common subtraction, hence the weighted bound at $b_*$. The proof of T-C step 2 uses this bound and T-A, T-B only. T-B step 3 gives (II). In particular all traces with the bulk scalar removed at a fixed positive time times the size are bounded on compact ranges of positive aspect ratios by T-B (3).

**⟨1⟩2.** A positive contraction $X$ on at most $\alpha m$ cells, $\alpha<1$, obeys
$$
 f_z^m(X)\le C f_1^n(X)^{c},\qquad
 f_z^l(X)=e^{-Tf l}\operatorname{Tr}_{z,l}(e^{T L_{z,l}}X),
 \quad T=y m,                                                       \tag{2}
$$
for fixed $y>0$ and constants $C,c>0$ independent of late size and word. Here $f$ is the PR10 bulk coefficient. The same estimate holds for $m=n$ if $\alpha<1/2$.

> **⟨2⟩1.** For $x<1/2$ the spatial Hölder exponent of [PR11 W1 steps 2–4](../windows.md) has a positive limit below one.
>
> **Proof.** Pad the word to even $k$ with $k/m\to a\in(\alpha,1)$. Then $(m-k)/(n-2k)\to(1-a)/(1/x-2a)\in(0,1)$. W1 (2) uses the same Hermitian empty column $S_w$ and inserted strip $V_w$ at both sizes, with the even exponents $m-k,n-2k$. Its gluing identities hold at these lengths by exactly the cuts through the positive internal layer there. The bound W1 (3) and the positive unit row of the inverse turn give (2) after the mesh limit, since the reflected copy is a disjoint effect and the other factors are bounded by step 1. One may take any $c$ strictly below half the limiting exponent.
>
> **⟨2⟩2.** At $m=n$ take $k/n\to a\in(\alpha,1/2)$ with even $k$.
>
> **Proof.** Replace W1 (3) by
> $$
> |\operatorname{Tr}S_w^{n-k}V_w|^2
> \le \operatorname{Tr} S_w^n\,
>          \operatorname{Tr} S_w^{n-2k}V_w^*V_w .
> $$
> Use Hilbert–Schmidt Cauchy–Schwarz on $S_w^{n/2}$ and $V_w S_w^{n/2-k}$. Only the resulting trace exponents must be even. W1 step 2 identifies the last trace after the mesh limit with the reflected double insertion at $n$. W1 step 4 bounds it by $(\mathcal D/d_w)f_1^n(X)$.
>
> **⟨2⟩QED.** The estimates hold for each physical label.
>
> **Proof.** Use the finite inverse turn on the single insertion and the triangle inequality. The exponent in the equal-size case is $1/2$.

**⟨1⟩3.** Equation (1) holds. It sends implementing words to the same words on the target, identifies the corresponding weak limits on compact inner supports, and lifts stationary target projections in inner arcs to stationary source projections on slightly larger arcs.

> **⟨2⟩1.** The proof of PR11 W2 steps 1–3 applies at this ratio.
>
> **Proof.** Apply (2) to the positive squares of bounded differences and their adjoints. After T-B (3) removes the bulk factors, the two thermal seminorms have parameters $ym/n$ and $y$. The varying first parameter tends to $yx>0$ and can be replaced by its limit with $o(1)$ error by step 1 and the bound on $E e^{-sE}$ from half-time damping. These norms on bounded implemented families determine strong convergence with adjoints by positivity of each physical heat weight and uniform small tails. The common restricted evolutions at microscopic time $ns$ have respective times $s$ and $ns/m$. They approximate the full evolutions in norm inside any fixed clearance for sufficiently small $|s|$ by L83 §2. Thus fixed-width averages of weakly convergent common words implement the two averages by [L60 §3](../../thermal-probes.md). Decreasing the width after extraction and applying (2) to the difference gives W2 step 2. The countable strong-star dense lists of W2 step 3 therefore give a normal map on bounded balls, independent of representatives, preserving adjoints and products by L78.3 step 1. For a common weak pair take fixed-width averages and then decrease the width using normality. This maps the first limit to the second. Every target inner generator has bounded word representatives and hence a further weak source limit. This gives surjectivity by the normal range argument of [A62 §2 step 4](../../local-resizing.md). These arguments use the unit restriction as explained in the [PR11 review, item 3](../../reviews/reconstruction/windows-review.md).
>
> **⟨2⟩2.** The maps are compatible on nested lifted intervals, with the asserted time comparison.
>
> **Proof.** Use the same integer coordinates $j$ in a lift, projecting modulo $n$ and $m$ on the two rings. On compact inner supports $j/n$ and $xj/m$ differ by $o(1)$ uniformly in a fixed bounded chart. Unchanged representatives give consistency on inner generators and hence by normality on their joins. Use the same restricted evolutions as in ⟨2⟩1 and [L60 §2](../../thermal-probes.md) to compare short times. Select diagonally on the countable list as in W2 step 3. Subsequent selections retain the maps on inner supports by their implementation property.
>
> **⟨2⟩QED.** The stationary lift follows.
>
> **Proof.** Apply W2 step 4 to a projection fixed by the target time group. In the larger source chart take the join of all projections in compact subarcs with image below the given projection. A spectral cut of a self-adjoint lift gives equality of the image with that projection. Short time translates of each contributing range stay in the join by ⟨2⟩2. Matrix entries against the orthogonal complement continue by positive energy as in W2 step 4, so the join is stationary. Only a separate time neighbourhood for each contributing projection is required.

**⟨1⟩4.** On a joint extraction along $N_i$ satisfying (S), every stationary projection in a proper arc is zero or one.

> **⟨2⟩1.** Such a projection belongs to arbitrarily short target arcs.
>
> **Proof.** Enlarge the given arc within a proper chart. Use step 3 with source $20N_i$, target $N_i$, to lift to a stationary projection on the source unit net in an arc shorter than $1/10$ turn. Apply PR11 W3 steps 1–2 and step 3 / ⟨2⟩1 there. These steps use only finite-block spatial lifts [A58 §2](../../spatial-lift.md), locality, W2 again with source $400N_i$ as supplied by step 3, and finite unit complementary commutants. They give a globally central projection belonging to every source arc. In particular it belongs to arbitrarily short subarcs inside the same divided chart. By compatibility its original image belongs to the corresponding target subarcs. No (S) was used on either longer sequence.
>
> **⟨2⟩2.** The restriction to the unit is zero or one.
>
> **Proof.** Replace the projection by its complement if necessary so that it kills the simple ground. On each chosen short arc use positive contractive word representatives on a slightly larger arc. These exist by L83 (5), L78.3 and the unitary lift of twice the projection minus one in [L78 §1](../../local-reconstruction.md), followed by real part and affine rescaling. If the restriction is nonzero its unit thermal probability at $b$ is strictly positive by faithfulness and independent of the arc. By the heat tails, the finite probabilities tend to this value and the ground probabilities tend to zero. This contradicts (S), taking size first and then arbitrarily short arcs.
>
> **⟨2⟩QED.** The projection with ground weight zero vanishes jointly.
>
> **Proof.** On a support shorter than half a turn, use (2) at equal sizes with $y=b$ on the same representatives. The unit bulk trace tends to zero, hence so does the joint thermal weight. The limiting joint heat is faithful on its physical support.

**⟨1⟩QED.** Joint (I) follows on the sparse sequence.

**Proof.** Use PR11 W3 step 5 on this sequence. A nonzero local positive element killing the vacuum gives a nonzero stationary projection killing it, by taking the join of all vacuum-killing projections on inner arcs of a slightly larger arc and continuing each translated range by positive energy. Step 4 excludes this. Failure of local domination on any fixed band would give such a positive element by weak extraction, since the band ranks are bounded by step 1. Apply [PR2 V2](../vacuum.md) and [PR3 M2](../overlap.md) with the smaller-time heat bound. This proves SEL1 including its sparse assertion.

## 2. A half-ring determines the even translations

**Inputs.** Use the statement's hypotheses. Start with any DIL1 limit with scale parameters $N_i$. Write $n=N_i$ on further extractions, $U_n$ for the positive one-cell shift on the unit puncture, adjusted by its scalar ground character to fix $\Omega_n$. Work on the unit physical space with the spatial circle in turns. Use $H=\lim D_{1,n}/v$ in ordered comparison and the labels $H_p=\lim D_{p,n}/v$ for the source Hamiltonians. Write $\mathcal A(I)$ for the source unit net and $\pi_p$ for its representation on the physical Hilbert space $\mathcal H_p$.

**Output SEL2.** On a further source extraction the physical time and sectors of PR1 are available. For any **even** integers $j_n$ with $j_n/n\to s\in\mathbb R$, the adjusted $U_n^{j_n}$ converge with adjoints on unit physical inputs to
$$
          R(s)=\exp\!\left(2\pi i s(L_0^+-L_0^-)\right).            \tag{3}
$$
This is the spatial rotation of the stresses. Neither a momentum cutoff nor an identification on charged shifts is assumed.

**⟨1⟩1.** There is such a conformal source extraction with the prescribed DIL1 functions unchanged.

**Proof.** SEL1 gives heat, (II) and joint (I) on the chosen schedule. Apply [PR59 §3](../order-quantization.md) there, using (G), for all charged bottoms. PR1 §3 gives (III) from (P). Apply PR1 §2 to that schedule, in particular [PR4 Q1–Q4](../wave.md) and [PR8 D1–D3](../inclusion.md). The ground is cyclic and separating on every unit interval. The local algebras are properly infinite factors. The net is strongly additive, and the irreducible transportable localised line representations are the finite list $\pi_p$. The actual time on each is $H_p$ with $H=H_1$. These selections keep the limiting trace functions. The rotation convention is that of [R31 §2](../../modular-arcs.md), with the plus ray at positive spatial coordinate.

**⟨1⟩2.** There are antiunitary involutions $\Theta_n$ of the unit spaces fixing $\Omega_n$, commuting with $D_{1,n}$, and satisfying
$$
 \Theta_n U_n\Theta_n=U_n^{-1},\qquad
 \Theta_n E_{m,n}\Theta_n=e^{2\pi i m/n}E_{m,n}
 \quad\text{on the unit}.
$$
For any bounded word $X_n$ supported compactly inside the positive half-circle between the internal bonds $A_0,A_{n/2}$,
$$
             \omega_n(X_n^*\,\Theta_n X_n^*\Theta_n)\ \ge 0 .       \tag{4}
$$
No Hermiticity of $X_n$ is required.

> **⟨2⟩1.** Reversal of strand order through the centre of $A_0$, with conjugation, has the stated action on shifts and bonds.
>
> **Proof.** Use the symmetric cup to identify the reversed dual word. At a cut between cells $-1,0$ the map $f\mapsto(f^*)^\vee$ on $\operatorname{Hom}(1,u^{2n})$ is antiunitary and involutive by [A1 §1](../../annulus-lattice.md), its unitary dual functor and the symmetric zigzags. It takes postcomposition to postcomposition with the adjoint transpose in reversed order. It interchanges left and right cyclic shifts. Indeed the unit left bend on one strand is $(R^*\otimes1)(1\otimes f\otimes1)R$ with the other legs straight, and the reversed conjugate bends the last strand to the front by $(1\otimes R^*)(1\otimes\bar f\otimes1)R$. Here $R$ denotes the cup in that formula. Apply twice for a cell. Compose the cut reversal with one positive cell shift to send cell $j$ to $-j$. For $T=A,B$, $S(T)^*=S^{-1}(T^*)$ by [A24 §1 step 1](../../turned-strip.md). Also $S^2(T)=T^\vee$ since two right turns bend both legs in reverse order, by inserting the nested cup of $uu$ in A1 (T). Thus (R) and $T=T^*$ give $T^\vee=T$. The resulting reflection sends $A_j$ to $A_{-j}$ and $B_j$ to $B_{-j-1}$, using cyclic recuts by [A1–A2 §2](../../annulus-lattice.md). It fixes $L_n$. Adjust its phase on the simple ground. The involution and the inverse-shift relation persist, also after the scalar adjustment of $U_n$, by antilinearity.
>
> **⟨2⟩2.** The energy modes transform as stated.
>
> **Proof.** The symmetric density goes to $h_{-j-1}$. Conjugate the coefficients of the Fourier sum and change indices. At zero the common real subtraction is unchanged.
>
> **⟨2⟩QED.** The half-circle form is positive.
>
> **Proof.** At any microscopic $T>0$, insert $X_n^*$ strictly inside the half between the two split internal columns. Glue this half to its spatial adjoint. As in PR11 W1 step 2 / ⟨2⟩2 the resulting two insertions are $X_n^*$ and its reflected adjoint transpose $\Theta_n X_n^*\Theta_n$ on the same row. This calculation uses linearity for arbitrary coupons, as in [A52 §1 step 1 and §2 (2)](../../turned-ring.md). The turned trace in each label is the mesh limit of $\operatorname{Tr}V_w^*V_w\ge0$. This particular gluing identity needs no parity of the half width $n/2$, since there is no leftover power. Undo the turn in the unit using the positive weights $d_w/\mathcal D$. Divide by the positive unit heat trace and send $T\to\infty$ at fixed $n$, giving (4).

**⟨1⟩3.** For **any** integer shifts $k_n/n\to u$, any subsequence admits a further one with joint limits $V$ of $U_n^{k_n}$ and $\Theta$ of $\Theta_n$ on the unit physical space, with adjoints. Both fix $\Omega$ and preserve each energy space. They obey
$$
 VR(s)=R(s)V,\qquad
 \Theta V\Theta=V^{-1},\qquad
 \Theta R(s)\Theta=R(-s).
$$
Moreover $V\mathcal A(J)V^*=\mathcal A(J+u)$.

> **⟨2⟩1.** The limits, the relation for $V$ under $\Theta$, and its geometric action exist as claimed.
>
> **Proof.** Around each limiting energy isolate the corresponding finite spectral block by regular cutoffs. The same ordered indices occur eventually, and the blocks are invariant under both finite operators. Use finite-dimensional compactness also for antiunitaries, then a diagonal subsequence and density. Step 2 gives the inverse relation. For a generator on a compact inner support conjugate its bounded implementing words by the shifts. The support eventually fits in any fixed enlargement of its translated support and products pass on vectors. Use L83 (5), then the inverse shifts for equality, as in A58 §2 step 3.
>
> **⟨2⟩2.** The limiting energy modes on finite-energy vectors satisfy
> $$
>        VE_m V^*=e^{-2\pi i m u} E_m,\qquad
>        \Theta E_m\Theta=E_m .
> $$
>
> **Proof.** The finite phase for the shift follows by translating $h_j$ one cell at a time. Use step 2 for the reflection. Here $E_m$ uses the source division by $v$. Pass the two equalities in matrix entries on each pair of limiting blocks by PR4 Q1 step 1 and (II), since the comparison of the two symmetries stays entirely within those blocks. No undamped lattice energy output norm is needed.
>
> **⟨2⟩QED.** The relations with $R$ follow.
>
> **Proof.** The component $A_m^\sigma$ of $E_{\sigma m}$ with transfer $-m$ in PR4 Q2 is selected by energy blocks. It picks up the corresponding phase under $V$ and is fixed under $\Theta$. For each sign $L_0^\sigma=\tfrac12[A_1^\sigma,A_{-1}^\sigma]$ on the invariant energy span by PR4 Q4. The phases cancel and this bracket has real coefficients. Apply spectral calculus within each finite block, conjugating $i$ to $-i$ under $\Theta$. This proves the claimed relations.

**⟨1⟩4.** For $D=R(-u)V$ one has $D^2=1$.

> **⟨2⟩1.** $D$ fixes $\Omega$, preserves every interval algebra by conjugation and obeys $\Theta D\Theta=D^{-1}$. For a fixed nonempty $J\Subset(0,1/2)$ the form
> $$
>       B(X,Y)=\langle X\Omega,\Theta Y^*\Omega\rangle ,
>                     \qquad X,Y\in\mathcal A(J)
> $$
> is positive semidefinite.
>
> **Proof.** The operator assertions follow by step 3 and spatial covariance. For each $X$ take uniformly bounded implementing words with adjoints in a slightly larger segment still inside the half-circle by PR2 V4 step 2 and PR8 D1 step 1. Equation (4) converges to $B(X,X)$ by full output convergence on the vacuum, unitarity and the antiunitary convergence in step 3. This sesquilinear form is thus positive.
>
> **⟨2⟩2.** If $\operatorname{Ad}D(X)=\lambda X$ with $|\lambda|=1$ and $\lambda\ne\bar\lambda$, then $X=0$.
>
> **Proof.** $X\Omega$ has eigenvalue $\lambda$. The vector $\Theta X^*\Omega$ has eigenvalue $\bar\lambda$ since $D\Theta=\Theta D^{-1}$ and $\Theta$ is antilinear. Thus $B(X,X)=0$. Cauchy–Schwarz gives $B(Y,X)=0$ for every $Y$. By cyclicity $\Theta X^*\Omega=0$. Separation gives $X=0$.
>
> **⟨2⟩QED.** The spectrum of $D$ is supported on $\{1,-1\}$.
>
> **Proof.** $D$ is block diagonal with finite energy blocks, so has a complete orthonormal eigenbasis. For a nonreal eigenvalue $\lambda$ and arbitrary $X\in\mathcal A(J)$ take a weak cluster point of $M^{-1}\sum_{l=0}^{M-1}\lambda^{-l} D^l X D^{-l}$. It belongs to $\mathcal A(J)$, is an eigenoperator by the boundary terms, and sends $\Omega$ to the $\lambda$-projection of $X\Omega$ by scalar Cesàro convergence on that eigenbasis. By ⟨2⟩2 this projection vanishes for every $X$, contradicting cyclicity.

**⟨1⟩QED.** All even shifts satisfy (3).

**Proof.** Apply steps 3–4 to $k_n=j_n/2$, so $u=s/2$. For every such cluster limit $V^2=R(u)^2D^2=R(s)$ by commutation. The finite even shifts are those squares. Every subsequence has this further convergence with adjoints, proving SEL2. The argument permits a sign discrepancy before squaring.

## 3. Comparing the physical unit at a smaller circumference

**Inputs.** Keep SEL2's chosen source and the limiting functions. Fix $0<x<1/2$ and any late even $m=m_i$ with $m_i/N_i\to x$. Take any further ordered heat and unit inner extraction there. Write $\mathcal M_x(I)$ for that target unit algebra, $\mathcal K_x$ for its physical space and $H_x^{\rm tar}$ for the limiting unit $D_{1,m}/v$. Write $\tau_t$ for conjugation by $e^{itH}$ and $\tau^{\rm tar}_t$ for the target time. Use lifts of spatial intervals in turns. The ray rotations of $\tau_t$ move the two coordinates by $t/(2\pi)$ turns each.

**Output SEL3.** For some source label $p$ there is a unitary $W:\mathcal K_x\to\mathcal H_p$ with
$$
 W\mathcal M_x(I)W^*=\pi_p(\mathcal A(I))\quad\text{for all }I,\qquad
 W H_x^{\rm tar} W^*=H_p-\min\operatorname{spec}(H_p)1 .           \tag{5}
$$
This formula identifies the target **unit** as a representation. The scalar in it follows from the actual ground convention. It is not a new subtraction for the source puncture.

**⟨1⟩1.** There is a compatible family of normal isomorphisms
$$
                  \rho_I:\mathcal A(I)\longrightarrow\mathcal M_x(I)
                                                                    \tag{6}
$$
on the entire circle, obtained by first moving the source observables and then comparing identical words.

> **⟨2⟩1.** On a lifted interval $I$ use a smooth increasing lift $h_I$ of a degree-one diffeomorphism equal to $s\mapsto xs$ near its closure. With $h_{I,*}=(h_I,-h_I(-\,\cdot\,))$ on the two rays and $U$ the source conformal action, put
> $$
>       \rho_I=\Phi_I\circ\operatorname{Ad} U(h_{I,*})
>                             \big|_{\mathcal A(I)} .
> $$
> This is a normal isomorphism taking each subarc algebra onto its namesake.
>
> **Proof.** Use SEL1 with unit target for every interval of rational lifted endpoints and length less than one on one further selection, including all their integer translates. To construct $h_I$, specify derivative $x$ on a neighbourhood of $\overline I$, add a nonnegative smooth periodic bump outside it to bring the integral over a period to one, and choose the additive constant. Source covariance sends the algebra onto $\mathcal A(xI)$ and does the same on subintervals. Any two choices agreeing on the source ray intervals act identically there by [W36 §2 Lemma 4](../../dimer-conformal.md), in the ray order of PR8 D1 step 2. SEL1 is onto, and a normal unital map out of the source interval factor is injective since its kernel is a central summand. This also proves compatibility under lifted inclusions.
>
> **⟨2⟩2.** Changing the lift by an integer $k$ does not change (6).
>
> **Proof.** On the source intervals the corresponding spatial motions differ on the output by $R(kx)$. Indeed $h_{I+k}(s+k)=xs+kx$ near $\bar I$. Subtracting $k$ from the output lift to evaluate at $s$ instead of $s+k$ changes the spatial action by a full deck translation, trivial on the unit by R31 §2. Use the same pointwise-fixer assertion as in ⟨2⟩1. To compare the second factors, take an inner implementing word in $xI$ and translate its cells by exactly $km_i$ on the source. It implements conjugation by $R(kx)$ by SEL2, because $m_i$ is even. Using this translated word on the target gives **the same action** as the original word, since this is precisely $k$ full target turns. Both comparisons use lifts with fixed positive clearance. Thus $\Phi_{I+k}\circ\operatorname{Ad}R(kx)=\Phi_I$ on inner generators, then on the algebra by normality. This cancels the change in the first factor.
>
> **⟨2⟩QED.** The maps define (6) on all proper circle intervals.
>
> **Proof.** For any interval take a slightly larger rational one and restrict. On any smaller compact subarc, lift into either larger chart and use a rational intermediate interval inside both in the matching lifts. Use ⟨2⟩1 and ⟨2⟩2 there, then inner generation. This gives independence, compatibility and the claimed images. A cut-line comparison only, without ⟨2⟩2, would not give normality on complements crossing the cut.

**⟨1⟩2.** For $I\Subset J$ inside one proper chart, there is $\delta_{I,J}>0$ such that
$$
           \rho_J(\tau_t(A))=\tau^{\rm tar}_t(\rho_I(A))
          \qquad(A\in\mathcal A(I),\ |t|<\delta_{I,J}).            \tag{7}
$$

**Proof.** Use $h_J$ in step 1, enlarging within a rational chart if needed. On the two lifted ray intervals of $I$, for sufficiently small $|t|$, $h_{J,*}$ following time $t$ agrees with time $xt$ following $h_{J,*}$, since both slopes are $x$. Conjugations therefore agree on $\mathcal A(I)$ by W36 Lemma 4. The common-word comparison of SEL1 carries that source time $xt$ to target time $t$. Indeed the corresponding finite target time is $(n/m)xt\to t$, with the same $v$. Choose the time bound so the propagation collars for SEL1 still fit in $J$ and $xJ$. Both bounds are uniform over $A$ in this algebra.

**⟨1⟩3.** On deleting a point from the circle, (6) defines an irreducible transportable localised representation of the source line net up to equivalence.

> **⟨2⟩1.** The joint commutant of the target unit interval algebras is scalar.
>
> **Proof.** Let $B$ belong to that commutant. For any interval $I$ take a nonempty interval $I_0\Subset I$. At finite size the commutant of the unit word algebra of $I_0$ is the complementary word algebra, by [A54 §2 steps 1–2](../../arc-fields.md) on the unit. Every weak cluster limit of those complementary contractions lies in a fixed larger proper target arc containing the closed complement of $I_0$, by L83 (5). Thus $B$ commutes with the whole weak cluster algebra. L78.3 (4) and L78.4 give representatives for $B$ on $I_0$, so $B\in\mathcal M_x(I)$ by L83 (5). This algebra is a factor by step 1. Since $B$ commutes with it, $B$ is scalar.
>
> **⟨2⟩2.** The compatible maps on bounded line intervals give an irreducible representation $\rho$ of the norm-closed line algebra.
>
> **Proof.** The union is directed and the maps are isometric, so extend by continuity. If a circle interval contains the deleted point, the source algebra is the join of its two pieces by strong additivity in PR8 D1. For intervals ending at the deleted point use inner continuity. Local normality in step 1 then gives the full target algebra from the images of line intervals. Use ⟨2⟩1.
>
> **⟨2⟩3.** For any prescribed bounded open localisation interval on the line, $\rho$ is unitarily equivalent to the vacuum on its exterior.
>
> **Proof.** Take a smaller interval compactly inside the prescribed one. Its open complement $C$ on the circle contains the two exterior rays and the deleted point. Use $\operatorname{id}\oplus\rho_C$ on $\mathcal A(C)$ and its commutant on the direct sum of the two Hilbert spaces. By step 1 the represented algebra is a factor and the two summand projections in its commutant have full central support. Both corners contain two isometries with orthogonal ranges from a common disjoint interval, by proper infiniteness of the source factor and its unital image under (6), and locality. Apply the separable projection comparison in [A69 §3 steps 1–2 and QED](../../charge-unitaries.md) as in PR2 V5 step 4. The resulting partial isometry gives a unitary intertwining both representations on $C$, hence on the exterior.
>
> **⟨2⟩QED.** This is the line selection criterion of PR8 D3.
>
> **Proof.** After the exterior identification the action fixes the exterior. It maps each larger bounded interval containing the localisation into its own algebra by locality and source line duality from PR8 D3 step 4. This yields a localised endomorphism. The same selection works at every prescribed interval. Intertwiners between these choices are local by duality outside a larger common interval. Use irreducibility from ⟨2⟩2.

**⟨1⟩4.** There is a label $p$ and a unitary $W$ such that $W\rho_I(A)W^*=\pi_p(A)$ for every proper circle interval and every $A\in\mathcal A(I)$.

**Proof.** Apply PR8 D3 steps 4–5 to the source net of SEL2. Their exhaustion includes arbitrary irreducible DHR representations, without a prior finite-index assumption on $\rho$. This gives the unitary on the line. Use the source strong additivity and local normality argument of step 3 / ⟨2⟩2 for both representations to extend the equality through the cut. In particular there are only finitely many eligible source spectra.

**⟨1⟩QED.** The Hamiltonian in (5) is forced.

**Proof.** The source sector time $e^{itH_p}$ implements $\pi_p(\tau_t(A))$ on local images for sufficiently short times in a larger interval, by PR8 D1 step 2 and PR4 Q4. By steps 2 and 4 the same is true of $W e^{itH_x^{\rm tar}}W^*$. Use a finite open cover by small intervals with a fixed larger proper chart for each, and take the minimum of the finitely many time bounds. The covered algebras generate the global algebra since each source interval splits into finitely many pieces subordinate to the cover by strong additivity, with normal images. Thus the quotient of the two unitaries is scalar for these times by step 3. The group laws extend scalar proportionality to every real time by subdivision. The scalar is a continuous character $e^{ict}$ by those same laws. Hence the generators differ by $c1$. The actual target unit ground is zero, giving $c=-\min\operatorname{spec}H_p$. This proves (5) without any assumption of a target speed law or target stress action.

## 4. Finiteness excludes drift on this extraction

**Inputs.** Keep the DIL1 limit of SEL2. With the bulk coefficient $f$ of PR10 T-B, the quantities $\mathcal F_z(x,t)$ are the limiting physical traces of $e^{N_i t (L_{z,m}-fm)}$ at $m/N_i\to x$. The turned traces are $\mathcal G=\mathsf C\mathcal F$. Write $\alpha(x)=\lim N_i(\Lambda_m-fm)$ and let $-\nu(t)$ be the spatial unit minimum as in DIL1 (1)–(3). Define
$$
          Z(x,b)= e^{-bx\alpha(x)}\mathcal F_1(x,bx).
$$
This is the actual ground-subtracted unit heat at aspect $b$. Use SEL3 separately at each fixed $0<x<1/2$. No common uncountable comparison of operators is required.

**Output SEL4.** On this extraction the whole DIL2 spectral conclusion holds, and both sliding tests in SEL follow.

**⟨1⟩1.** At every fixed $b>0$, $Z(x,b)$ is constant on $(0,1/2)$.

**Proof.** By (5), ordered heat convergence and the fixed division by $v$, it belongs to
$$
 \left\{\operatorname{Tr}_{\mathcal H_p}
       e^{-bv(H_p-\min\operatorname{spec}H_p)}:
                         p\in\operatorname{Irr} Z(\mathcal C)\right\}.
$$
Every further selection used in SEL3 leaves the DIL1 functions unchanged. The set displayed is finite for this source. Continuity and connectedness give constancy. This does not require the label itself to be determined by its trace.

**⟨1⟩2.** $Z(x,b)$ is constant in $x$ on $(0,\infty)$ for each $b>0$.

> **⟨2⟩1.** Put $Z_*(b)=Z(1/4,b)$. At fixed $t>0$,
> $$
>       \frac{\mathcal F_1(x,2t)}{\mathcal F_1(x,t)^2}
>                    =\frac{Z_*(2t/x)}{Z_*(t/x)^2}
>                       \qquad(x>0).                               \tag{8}
> $$
>
> **Proof.** The bulk and ground shifts cancel in this ratio, so step 1 gives (8) on the open interval there. At fixed $t$ the inverse unit row of the turn writes $\mathcal F_1$ as the positive finite linear combination $\sum_w(d_w/\mathcal D)\mathcal G_w$. The discrete exponential series of DIL1 (3) are analytic in $x$ for $\operatorname{Re}x>0$ by convergence at every positive real argument and the lower energy bounds. Similarly $Z_*$ is analytic in the positive right half-plane by the physical list at the fixed circumference. Both ratios are real analytic on the positive axis with nonvanishing denominators there. Use the identity theorem. No analyticity of $\alpha$ was needed.
>
> **⟨2⟩QED.** For fixed $x$, the ratio $u(b)=Z(x,b)/Z_*(b)$ is one.
>
> **Proof.** Set $t=bx$ in (8) to obtain $u(2b)=u(b)^2$. As $b\to\infty$ both unit heats tend to one by the simple joint gap and the heat bounds. Hence $u(b)^{2^k}\to1$ and $u(b)>0$ forces $u(b)=1$.

**⟨1⟩3.** All labels have fixed spectra in the DIL2 units. In particular
$$
 \begin{split}
 \alpha(x)=a_0/x,\quad \nu(t)=c_0/t,\qquad
 \mathcal F_z(x,t)&=e^{a_0t/x}\sum_i e^{-(t/x)e_{i,z}},\\
 \mathcal G_w(x,t)&=e^{c_0x/t}\sum_i e^{-(x/t)\widehat e_{i,w}},
                    \qquad a_0,c_0>0 .
 \end{split}                                                       \tag{9}
$$

**Proof.** Step 2 is precisely [D1 (D1)](dilation-check.md#d-one-unit-sector-determines-all-the-fixed-spectra). Apply its steps 1–2 and QED with DIL1. The hypotheses here include both ordinary integer lists, the positive inverse unit row and $|\alpha(x)|\le K/x$. The countable set of allowed first correction coefficients in D1 step 1 fixes the subtraction. Its step 2 separates ordinary spatial multiplicities by continuity even when dimensions are rationally dependent. The finite inverse turn and trace uniqueness give the physical lists. At $x=1$ the physical source has every label by PR59, so all physical lists in (9) are nonempty. The argument imposes no simple spatial ground. The signs in (9) use the positive bounds of DIL1.

**⟨1⟩QED.** The original spectra give the requested sliding windows.

**Proof.** Fix any $b>0$. At an edge $l\to ql$, $q=2,3$, use the isometry matching the increasing lists of actual **unit** energies, with arbitrary orthonormal choices at ties. Unit padding permits this. By [DIL3a steps 3–4 and QED](dilation.md#3-sparse-variational-trials-and-sharpness) in the unit version of [D2 QED](dilation-check.md), (9) makes the signed energy differences of these full trials tend uniformly to zero for $l/N_i$ in any fixed compact positive interval. This uses the two-sided logarithm-squared ordered bounds on unit levels supplied there, so high indices after matching do not hide large generator costs. Also $\log Z_{1,ql}(b)-\log Z_{1,l}(b)\to0$ uniformly there by DIL1 and step 2. Thus the unit relative entropy identity of D2 step 1 and [A15 §1 step 1](../../annulus-overlap.md) give the vanishing normalised-root loss of SC1 on the same edges.

For each integer $h\to\infty$ pick a source term $N_i$ so late that both uniform bounds on $1\le l/N_i\le 2\cdot 6^h$ are at most $1/h$. On a prescribed even divisor use the next multiple at or above $N_i$ as base. The square of side $h$ and the harmonic sample up to $6^h N_i$ now have both outgoing edges controlled, including boundary edges. Their means vanish. The size selection can depend on $b$ and needs no estimates uniform in $h$ before choosing $N_i$. This proves SEL4 and SEL.

## 5. Which representation was it?

**Inputs.** Keep SEL2–4, including the fixed spectral result (9). Let $h_p=\min\operatorname{spec}H_p$ and $C=(c_++c_-)/24$, with $c_\pm$ the two source stress charges of PR4 Q4. No equality of the charges is assumed. Use angle $\theta$ in radians in this section and write $\langle q\rangle=\int q(\theta)d\theta/(2\pi)$. Write
$$
 T(q)=T^+(q)+T^-(\check q),\quad X(q)=iT(q),\quad
 Y(q)=i(T^+(q)-T^-(\check q)),\qquad \check q(\theta)=q(-\theta)
$$
on the smooth source domain. Use closures in exponentials. A subscript $p$ specifies a source sector. The proof uses the affine change of coordinates of [R35 §2](../../stress-charts.md) **within one conformal source**. Its two-ring cup hypotheses are not invoked.

**Output SEL5.** The source ground coefficient in (9) is $a_0=vC$. The label in (5) is necessarily the unit. Thus for every $0<x<1/2$ the corrected comparison (6) between the two unit nets is spatially implemented, preserving the vacuum line and time. No correction of a charged coupon is asserted here.

**⟨1⟩1.** Take a centred proper chart $I$, now in radians, and $q$ real smooth compactly supported in $xI$. Put $q_x(\theta)=q(x\theta)/x$ on $I$ and extend by zero. With $h=h_I$ of SEL3 in these coordinates,
$$
  \operatorname{Ad} U(h_*)^{-1}(e^{sX(q)})
      =e^{is C(1-x^{-2})\langle q\rangle}e^{sX(q_x)}              \tag{10}
$$
on the source unit for all real $s$.

> **⟨2⟩1.** The expression holds for some scalar coefficient $\kappa(q)$ in place of $C(1-x^{-2})\langle q\rangle$. The analogous statement holds for $Y$ with its own coefficient.
>
> **Proof.** Conjugating either pair of compactly supported flows by $h_*^{-1}$ gives the indicated fields by the differential equation, since $h'=x$ there. The projective action of [R11 I3](../../integration.md) identifies the implementing groups up to phase. Both are strongly continuous one-parameter groups, so the phase is a continuous character. Their generators therefore differ by precisely the corresponding scalar times $i$. The smooth energy domain is preserved under the conjugation by R11 I3, so these generator identities hold on it.
>
> **⟨2⟩2.** For real smooth $u,w$ supported compactly in $xI$ and $q=u'w-uw'$,
> $$
> [Y(u),X(w)]=X(q)+2i C\langle(u''+u)w'\rangle1,\qquad
> \kappa(q)=2C(x^{-2}-1)\langle uw'\rangle .
> $$
>
> **Proof.** Apply R11 I1. Reflection changes the cocycle sign on the minus ray and the minus sign in $Y$ reverses it again. Conjugate the bracket using ⟨2⟩1. The scalar corrections on its two inputs commute with everything. The transformed bracket has field $q_x$ and scalar form $\langle(u''+x^{-2}u)w'\rangle$ by change of variable. Subtract the equations. All products act on the invariant smooth domain by R11 I1–I3.
>
> **⟨2⟩QED.** Equation (10) holds.
>
> **Proof.** Any such $q$ is a bracket as above. Take $w$ a compactly supported bump equal to one near the support of $q$ and $u=w\int_{-\infty}^{\theta}q$ on the lift. Then $u'w-uw'=q$ and $\langle q\rangle=-2\langle uw'\rangle$ as in R35 §2 step 3. Apply ⟨2⟩2.

**⟨1⟩2.** Fix a real smooth $q$ as in step 1 with nonzero average. Choose an even real smooth probability density $\eta$ supported in a sufficiently short interval about time zero. With $n=N_i$, use the local matrix
$$
 K_n=\frac n v\left(\sum_j q(2\pi j/n)h_j+
                                    \Lambda_n\langle q\rangle1\right)
$$
on the lifted segment and take its real-time average $B_n$ against $\eta$ using **restricted** evolution in a slightly larger segment compactly inside $xI$ at microscopic time $ns/v$ for integration variable $s$. For each real $r$, the bounded words $e^{ir B_n}$ implement $e^{ir T(q_\eta)}$ on the source unit, where $q_\eta(\theta)=\int\eta(s)q(\theta-s)ds$.

> **⟨2⟩1.** On finite-energy inputs the averaged matrices converge in the full output norm to $T(q_\eta)$.
>
> **Proof.** Choose the time support small enough for the propagation collars on both rings, and for $q_\eta$ to be supported inside $xI$. Replacing restricted by full evolution costs $o(1)$ in norm by L83 §2 as in PR4 Q1 step 2 / ⟨2⟩2, including the $O(n^2)$ cost. Use PR4 Q1 step 2 / ⟨2⟩1 on the source for full output convergence. The limit has $E_j=L_j^++L_{-j}^-$ by Q4, so the two opposite energy transfers give the same multiplier by evenness of $\eta$, also preserving the constant mode.
>
> **⟨2⟩QED.** The exponentials implement the asserted unitaries with adjoints.
>
> **Proof.** The finite energy span is a core by PR4 Q4 step 4. Use the resolvent argument of R35 §1 step 1 / ⟨2⟩2–QED. On the ranges of the limiting core operators shifted by $\pm i$, apply the finite inverse of norm at most one to ⟨2⟩1. These ranges are dense. Products and uniform approximation give all continuous functions vanishing at infinity, then cut off the exponentials at $[-M,M]$. On each core vector the omitted output is bounded by twice the norm of the averaged generator on that vector divided by $M$, uniformly at late size by ⟨2⟩1. Send $M$ to infinity and use density.

**⟨1⟩3.** Write $B_n^{(m)}$ for the **same word** on the target unit at $m=m_i$, with $x_n=m/n\to x$. Then
$$
 \sup_{i\text{ late}}\|B_n^{(m)}\Omega_m\|<\infty,\qquad
 \lim_i\omega_m(B_n^{(m)})
             =\frac{a_0}{v}(1-x^{-2})\langle q\rangle.              \tag{11}
$$

> **⟨2⟩1.** Up to an operator norm error $o(1)$, $B_n^{(m)}$ is the target full average of $E_m(q_{x_n})/v$ at target times $s/x_n$, plus
> $$
>        \frac n v(\Lambda_n-\Lambda_m/x_n)\langle q\rangle1 .
> $$
> Here $E_m(\cdot)$ is the finite profile at size $m$.
>
> **Proof.** As in step 2 use the uniform microscopic propagation bound with clearance fixed at this $x>0$. At every marked site the coefficients agree because $m/x_n=n$. The target average of the test function is $\langle q_{x_n}\rangle=\langle q\rangle/x_n^2$. The scalar difference follows. With (9) it tends to the right side of (11) since the two extensive terms cancel exactly.
>
> **⟨2⟩QED.** The full target average in ⟨2⟩1 has bounded output on the ground and vanishing ground expectation.
>
> **Proof.** The functions $q_{x_n}$ have common compact clearance and uniformly bounded smooth seminorms. On each output band of $D_{1,m}/v$ in $[j,j+1)$ the averaged multiplier on a ground input decays faster than any power of $1+j$, uniformly since $x_n\to x>0$. Sum the polynomial (II) bound against this decay and the uniformly rapid Fourier tails exactly as in PR4 Q1 step 2 / ⟨2⟩1. This bound uses no target wave assumption. The zero mode kills the ground. All nonzero modes except aliases have zero expectation by translation covariance of the ground line. The aliases cost $O(m^2)$ each before multiplication by the rapidly decreasing coefficients at nonzero multiples of $m$, giving $o(1)$ in total.

**⟨1⟩4.** For every comparison of SEL3,
$$
                h_p=(a_0/v-C)(x^2-1).                              \tag{12}
$$

> **⟨2⟩1.** In the target ground the characteristic functions of $B_n^{(m)}$ converge to the characteristic function in $\xi=W\Omega^{\rm tar}$ of
> $$
>                T_p((q_\eta)_x)+C(1-x^{-2})\langle q\rangle1 .
> $$
>
> **Proof.** Step 2 and SEL1 transfer the bounded exponentials by $\Phi_I$. By (6), $\Phi_I$ on $\mathcal A(xI)$ first applies $\operatorname{Ad} U(h_*)^{-1}$ and then $\rho_I$. Use (10) on $q_\eta$, which has the same average as $q$. By SEL3 step 4, conjugation by $W$ now gives $\pi_p$ of the result. The source exponentials of both compact ray fields have exactly the corresponding joint lifts by PR4 Q4 step 4 and PR2 V4. Restricting that common lift to $p$ gives the exponential with the stated scalar. The target unit ground converges in ordered coordinates.
>
> **⟨2⟩QED.** The first moments converge and (12) follows.
>
> **Proof.** At real $r\ne0$, $|(e^{irz}-1)/(ir)-z|\le |r|z^2/2$ for real $z$. The uniform second moment in (11) justifies taking the limit in $i$ and then $r\to0$. On the right $\xi$ is a finite-energy ground vector of $H_p$ by (5), hence in the domain of the limiting generator. Only its zero Fourier mode contributes in expectation by the transfers. Its first moment is therefore $h_p\langle q\rangle/x^2+C(1-x^{-2})\langle q\rangle$. Compare with (11) and cancel the nonzero average. This use of generator expectations would not follow from convergence of the exponentials without tail control.

**⟨1⟩QED.** The label is the unit and the coefficient is fixed.

**Proof.** The left side of (12) belongs to a single finite set for all $x\in(0,1/2)$ with this source. The right side could not have finite range unless $a_0/v=C$. Thus $h_p=0$ in every such comparison. The source joint gap leaves only $p=1$. Apply (5) and simplicity of the two unit grounds.

## Scope of the test

* The new inputs examine single rings of one sparse sequence. They do not compare sizes, prescribe a map, or require those rings to contain any growing grid. They are stronger physical hypotheses than mere spectral fixedness. For unrestricted trials and movable windows, D2's optimised converse already makes the signed test equivalent to existence of a fixed limit. SEL gives a different way to establish it. No strict weakening of that equivalence is claimed.
* SEL1 compares unchanged bounded common words and their implementations locally. SEL3 first acts on the source by a spatial diffeomorphism and uses the resulting word representatives. SEL5 identifies this representation as the source unit with its vacuum and time. This is a separate comparison at each $0<x<1/2$ after subselection. The spectral isometries of SEL4 need preserve no named mark. Neither their locality nor a comparison of the marked height inclusion or charged endpoints across these ratios is proved. There is no estimate on product isometries across persistent cuts or on a summable infinite tower.
* PR1 is obtained on the sparse sequence. Its extra tests have not been established on the whole even schedule, or on all late multiples of a fixed divisor, from the global premises. The strict ratio in the other orientation, the construction of any new passing bond, and the exclusion of recurrent spectra from (R),(H),(G) alone remain open here. A failure of spectral selection would, by SEL, exclude simultaneous (S) and (P) even along one arbitrarily sparse sequence. No microscopic counterexample or abstract recurrent trace pair is supplied.
