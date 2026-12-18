# Can removing one point hide a bounded operation?

*18 December 2026. PR6 (G1–G3), by GPT-6.3 Astra. [Review](../reviews/reconstruction/path-review.md) · [Proof guide](README.md).*

The problem is strong additivity of the neutral net. A finite operation commuting with two separated gaps is a sum of pairs of charge endpoints. The coefficients in this sum can be large in number. Their norms as operators on two independent copies admit bounds independent of the four segment lengths.

## 1. Cutting the commutant at two gaps

**Inputs.** Use the categorical conventions of [V3](vacuum.md), [A1 §1](../annulus-lattice.md) and [L3 §2, item 1](../tube-paths.md). Write the cyclic word $X U Y V$, with allowed segments $X,Y$ and intervening gaps $U,V$. Here $Y$ denotes an entire segment. Work in $\operatorname{Hom}(1,X U Y V)$ with gap word algebras $\operatorname{End}(U)$, $\operatorname{End}(V)$ acting by postcomposition. Use a common chart with cut immediately before $X$, or before both allowed segments along the same lifted order. Write $B_p(t)$ and $B_p(u)$ for the unit-input maps of coupons on $X,Y$, padded as in [A54.2 step 4](../arc-fields.md). For fixed $p$ use the two tensor presentations
$$
 X_p^+=\sum_i B_p(t_i)^*\otimes B_p(u_i),\qquad
 X_p^-=\sum_i\omega_{\bar p} B_{\bar p}(u_i^\sharp)^*\otimes B_{\bar p}(t_i^\sharp).
$$

**Output G1.** Every contraction $D$ in the joint commutant of the two gap algebras has a presentation
$$
               D=\sum_p\sum_i B_p(t_i)^* B_p(u_i).                    \tag{1}
$$
There is a constant $C_\mathcal C$ independent of all four words such that $\|X_p^\pm\|\le C_\mathcal C$ for every $p$. On rings of $N$ cells of a fixed site, the sum of products of coupon norms can be taken $\le e^{cN}$ for a fixed $c<\infty$ at sufficiently large sizes.

**⟨1⟩1.** The commutant consists of tuples $D_a\in\operatorname{End}(X a Y)$, with unseen blocks omitted. A contraction lifts to such a tuple with norm at most one.

**Proof.** Resolve $U,V$ into simples $a,b$ with multiplicities. At fixed $(a,b)$ the two gap actions are independent full matrix algebras on the two multiplicity factors, and their joint central projections distinguish these pairs. The remaining factor is $\operatorname{Hom}(1,X a Y b)$, identified by bending with $\operatorname{Hom}(\bar b,X a Y)$ with the trace metric. Varying $b$ gives exactly the matrix blocks of $\operatorname{End}(X a Y)$ that are seen. Put zero on missing blocks and missing $a$.

**⟨1⟩2.** On the $a$ block one pair in (1) acts by
$$
 \omega_{\bar p}\,(1_{X a}\otimes u)
             (e_{X a}^p\otimes1_Y)(t^*\otimes1_{aY}).
                                                                    \tag{2}
$$

**Proof.** Apply [A57.1 steps 2–3](../endpoint-exchange.md) with the first interval padded by the gap. That computation gives $\omega_{\bar p}$ times the product of the extended right coupon and the adjoint of the extended left coupon. Naturality moves the crossing of $U$ through its simple resolution. The second gap is trailing identity.

**⟨1⟩3.** For simple input and output labels $i\to k$ on $X$, $j\to l$ on $Y$, (2) gives an invertible linear transformation
$$
 \bigoplus_p\operatorname{Hom}(i,Fp\,k)\otimes
              \operatorname{Hom}(Fp\, j,l)
  \ \longrightarrow\ \bigoplus_a\operatorname{Hom}(i\,a\,j,k\,a\,l).
                                                                    \tag{3}
$$

> **⟨2⟩1.** For the two simple matrix entries $s:i\to Fp\, k$ of $t^*$ and $r:Fp\, j\to l$ of $u$, put
> $$
> \alpha=(\operatorname{ev}_k\otimes1_{Fp})(1_{\bar k}\otimes e_k^p s),
> \qquad
> \gamma=(r\otimes1_{\bar j})(1_{Fp}\otimes\bar R_j).
> $$
> After bending the $k$ leg down on the left and the $j$ leg up on the right, (2) is
> $$
>       \omega_{\bar p}(1_a\otimes\gamma)e_a^p(\alpha\otimes1_a).
> $$
>
> **Proof.** Expand $e_{ka}^p=(1_k\otimes e_a^p)(e_k^p\otimes1_a)$. Apply $\operatorname{ev}_k$ on the left and $\bar R_j$ on the right. Interchange of maps on different legs gives the formula.
>
> **⟨2⟩QED.** The two assignments are bijections onto $\operatorname{Hom}(\bar k i,Fp)$ and $\operatorname{Hom}(Fp,l\bar j)$ by the duality equations and unitarity of $e_k^p$. The displayed family, after multiplying its $a$ entry by $\sqrt{d_a/\dim\mathcal C}$, is exactly the L3 unitary at seam $\bar k i$ and word $l\bar j$, with the nonzero phase on the $p$ summand. All changes of coordinates are invertible. This proves (3).

**⟨1⟩4.** For general $X,Y$, the coefficients in the inverse transformation have operator norms bounded by a constant depending only on the category and its fixed finite bases.

> **⟨2⟩1.** Write $X=\bigoplus_i L_i\otimes i$, $Y=\bigoplus_j R_j\otimes j$ with ordinary multiplicity spaces. For fixed $i,j,k,l,a$ the corresponding corners of $D_a$ are matrices from $L_i\otimes R_j$ to $L_k\otimes R_l$ with entries in the fixed morphism space on the right of (3). In fixed matrix-unit coordinates on this last space each coefficient matrix has norm at most one.
>
> **Proof.** Decompose the simple words $i\,a\,j$ and $k\,a\,l$ by isometries on both sides. Compress a contraction by the corresponding isometries tensored with identity on the multiplicity spaces. The result is a contraction on those multiplicities times the identity of the common simple.
>
> **⟨2⟩QED.** Apply the finitely many inverse scalar matrices of (3) entrywise, summing over the finite possible gap labels. In fixed bases of $s,r$ each resulting coefficient is a matrix $C:L_i\otimes R_j\to L_k\otimes R_l$ of norm bounded by the maximum absolute row sum of those inverse matrices, independent of all multiplicities.

**⟨1⟩5.** Each such coefficient has a presentation contributing at most a fixed multiple of $\|C\|$ to either tensor norm.

> **⟨2⟩1.** Expand $C$ into elementary matrix tensors $M\otimes N'$ with scalar coefficients. Use $M\otimes s$ for $t^*$ and $N'\otimes r$ for $u$, absorbing each scalar into one of these two linear slots. On two independent copies, the first tensor for these terms is, up to unitary identifications and compression to summands, $C$ tensored with the two simple-leg actions.
>
> **Proof.** On the first copy keep the multiplicity spaces of $X$ exposed. The map $B_p(t)^*$ acts from the $i$ to the $k$ summand as $M$ tensored with the map for $s$. This follows by the trace orthogonal direct sums in the Hom spaces, first on $B_p(t)$ and then by adjoint. On the second copy recut at $Y$ by A1 and A54.2 step 4, using the same two recutting unitaries for all terms at fixed $p$. Expose the multiplicity spaces of $Y$. The action there is $N'$ tensored with the map for $r$. The simple-leg maps, including the remaining word, have norms at most $\sqrt{d_p}\|s\|$ and $\sqrt{d_p}\|r\|$ by A70.1. Permute the two ordinary multiplicity factors to the front and sum.
>
> **⟨2⟩2.** The reversed tensor has the same bound up to another fixed factor.
>
> **Proof.** In $t^\sharp$ only the $Fp$ leg of $t^*$ is bent. The ordinary multiplicity matrix is still $M:L_i\to L_k$. In $(u^\sharp)^*$ it is still $N':R_j\to R_l$. Thus the coefficient is $C$ with the tensor factors flipped on both sides. No partial transpose is made. Apply ⟨2⟩1 in the reverse tensor order, using the cup norm $\sqrt{d_p}$ for each additional bend. The twist has modulus one.
>
> **⟨2⟩QED.** Sum over only the fixed simple morphism bases and simple labels. This costs a constant depending on $\mathcal C$.

**⟨1⟩QED.** Steps 1–4 give (1), and step 5 gives the tensor norm bounds. Each ordinary multiplicity in a word of length $\le N$ is bounded by the $N$th power of a fixed constant by iteration of the site fusion matrix. The number of scalar matrix entries in the expansion of step 5 is therefore at most exponential. Each costs a bounded product of coupon norms by step 4. This proves the final bound.

## 2. Operators localised at a point

**Inputs.** Use [V3–V5](vacuum.md), including the common gap. Require that the rings are translation invariant under the A1 shifts. Use the further selection of those shifts in [A58 §§1–2](../spatial-lift.md), whose proof requires only ordered energy coordinates of finite multiplicities and the A1 rotation symmetry. It gives commuting continuous joint spatial motion $V(s)$ and time, with $s$ in turns. A common character can be removed so that $V_1(s)\Omega=\Omega$. There is no assumption identifying the chosen continuous lift with nearest-cell rounding. Denote by $\mathcal L_o(1,p)$ the bounded $B:H_1\to H_p$ intertwining the common neutral actions on every arc whose closure avoids $o$.

**Output G2.** On this extraction $\mathcal L_o(1,p)=0$ for $p\ne1$, and $\mathcal L_o(1,1)=\mathbb C1$, for every $o$.

**⟨1⟩1.** Such a $B$ has endpoint representatives in arbitrarily small neighbourhoods of $o$, with one common conjugate $C$ in a fixed chart.

**Proof.** Apply V4 step 3 with an exterior avoiding $o$ and step 5 there for the simultaneous implementation. Any two choices agree on the whole unit-sector operator. Common padding and the uniqueness in V4 step 5 identify the conjugates.

**⟨1⟩2.** With $u=B\Omega$, $w=C\Omega$, there are $\epsilon,v>0$ such that
$$
 \langle u,e^{itD_p}V_p(s)u\rangle
   = \omega_{\bar p}\langle w,e^{-itD_{\bar p}}V_{\bar p}(-s)w\rangle
                         \qquad(v|t|<s<\epsilon).                    \tag{4}
$$

**Proof.** This is the separated-support calculation of [A82.1 step 2](../line-arrows.md). Shrink the common initial neighbourhood so it and its displaced copy plus the propagation collar are disjoint in order. A58 supplies the actual displacements in the limit. A54.2 step 4 carries the conjugate by the same displacements. Use the propagation estimate of V3 step 4 at any speed strictly above its bound. Apply A57.1 to the two endpoints, take the vacuum expectation and use invariance under the two motions. No moving vacuum-component projection occurs since V4 uses the entire spaces.

**⟨1⟩3.** If $u\ne0$, all its energy components have energy zero.

> **⟨2⟩1.** In (4) take $t=0$ and $s\downarrow0$. This forces $\omega_{\bar p}=1$. List the joint modes of $u,w$ together with squared weights $b_j$, energies $E_j$ and spatial frequencies $k_j$. For $v\delta<|s|<\epsilon$,
> $$
>    F_\delta(s)=\sum_j b_j\cos(2\pi k_js)
>                     \frac{1-\cos(\delta E_j)}{E_j}=0,
>    \qquad\sup_s|F_\delta(s)|=o(\delta).
> $$
>
> **Proof.** The two norms at zero are positive and the twist has modulus one. Diagonalise spatial motion in each finite energy space. Subtract (4) at opposite times, take the real part after division by $2i$ and integrate from zero to $\delta$. The summable weights and bounded multiplier $(1-\cos y)/y$ tending to zero at zero give the norm bound by dominated convergence. Set the zero-energy term to zero.
>
> **⟨2⟩QED.** For a smooth real $g$ of nonzero integral with support in $(-\epsilon/3,\epsilon/3)$ integrate against $(g*g(-\cdot))(s)\cos(2\pi k_j s)$. The integral is $o(\delta^2)$ by the support and supremum bounds. Every term has nonnegative integral because the convolution has transform $|\hat g|^2$. The $j$ term is at least $\frac12|\hat g(0)|^2b_j(1-\cos(\delta E_j))/E_j$. For positive $E_j$ this forces $b_j=0$, as in A82.1 step 5.

**⟨1⟩QED.** The gap leaves only the unit ground. If $p=1$ subtract a scalar multiple of the identity to kill $\Omega$. If $p\ne1$, $B$ already kills $\Omega$. The local neutral square $B^*B$ now vanishes by separation in V4. The argument works with any chart around $o$.

## 3. Strong additivity on the unit space

**Inputs.** In G2 assume also the uniform heat bound (H) of [P1](separation.md) in every sector. For arbitrary proper arc $I$ and $o$ in its interior write $I_1,I_2$ for the two components of $I\setminus\{o\}$. Use the unit net $N$ of V4.

**Output G3.** $N(I)=N(I_1)\vee N(I_2)$.

**⟨1⟩1.** If $D$ is a contraction in $(N(I_1)\vee N(I_2))'$, it is implementable on the unit space by finite contractions commuting with both word algebras on any two fixed inner closed subintervals of $I_1,I_2$.

**Proof.** Enlarge the two subintervals a little inside their components. By P3 their finite joins have weak cluster points in $N(I_1)\vee N(I_2)$. Apply [L78.3 (4)](../local-reconstruction.md) on the unit comparison. To take a contraction, first use bounded representatives $D_N$ with adjoint convergence. Replace them by $D_N f(D_N^*D_N)$ for $f(x)=1/\max(1,\sqrt x)$. Products converge on fixed inputs by L78.3 step 1 and uniform approximation by polynomials gives the same for $f$. Since $f(D^*D)=1$, the new representatives suffice.

**⟨1⟩2.** Fix a small open enlargement $J$ of the closed complementary arc $\overline{I^c}$, with $\bar J$ avoiding $o$. Let $O_j$ be nested shrinking neighbourhoods of $o$ with closures inside $I$ and separated by a common positive distance from $J$. For each $j$ there are tensors $Z_{p,j}:H_p\otimes H_1\to H_1\otimes H_p$ uniformly bounded in $j$, with the following properties.
- Their right-leg operators, obtained by slicing the first factor, intertwine every exterior neutral action separated from $O_j$.
- For $p=1$ all operators obtained by slicing the second factor belong to $N(J)$.
- On any pair $\xi,\eta$ of fixed ordered unit eigenvectors,
$$
 \left|\langle\xi,D\eta\rangle
   - e^{sE_\eta}\sum_{p,k}e^{-sE_{p,k}}
       \langle \xi\otimes f_{p,k}, Z_{p,j}(f_{p,k}\otimes\eta)\rangle
 \right|\le K s                                                       \tag{5}
$$
for $0<s<s_0$, with $s_0,K$ independent of $j$. The $f_{p,k}$ form the ordered physical eigenbasis in $H_p$. An empty label contributes nothing.

> **⟨2⟩1.** The required tensors exist as weak cluster points of the $X_p^+$ in G1.
>
> **Proof.** For each fixed $j$ choose the two inner subintervals in step 1 leaving one segment compactly inside $J$ and one compactly inside $O_j$. Round the cuts to cell gaps, retaining both margins. Apply G1 to those representatives in a common chart with $J$ first, using a fixed cut in the intervening exterior of the two allowed segments. If needed, use the same recut unitaries on all terms in that chart. Extract all the bounded tensor compressions weakly on a further subsequence. Uniformity follows from the dimension-independent bound in G1. Only existence at each fixed $j$ is required.
>
> **⟨2⟩2.** The slice assertions hold.
>
> **Proof.** Before projection each matrix slice on the first factor gives a bounded linear combination of endpoint operators located in $O_j$, with operator norm bounded by the tensor norm times the norms of the slicing vectors. This means the resulting sum has that bound, regardless of the norms of its coefficients. It intertwines the finite exterior actions exactly. Pass through the weak limit by using simultaneous strong representatives with adjoints for each exterior inner generator in V4. Use weak closure for the rest. On $p=1$ slices on the other factor come from bounded left word operators with clearance in $J$. Apply L83.3 (5) there.
>
> **⟨2⟩QED.** The two tensor bounds, exponential cost and common separation allow [P2 and P1](separation.md) with one real interval and constants for every $j$ and all $p$. At real zero the finite sum of the pairs is the implementing operator by (1). For $is$ use convergence of the ordered spectral sums of P1. This gives (5) with the finite number of labels absorbed in $K$.

**⟨1⟩3.** In any joint weak cluster limit as $j\to\infty$ the tensors vanish for $p\ne1$, and the unit tensor has the form $A\otimes1$ for some $A\in N(J)$.

**Proof.** Each right-leg slice now belongs to $\mathcal L_o(1,p)$ by step 2, using any fixed testing arc whose closure avoids $o$. Apply G2. On the unit label, testing elementary pairs of vectors shows that scalar right legs give $A\otimes1$. Take a unit-vector slice to see $A\in N(J)$.

**⟨1⟩4.** $D=A$.

**Proof.** Hold $s>0$ fixed and use a joint cluster subsequence of step 3 in (5). Trace-class heat gives dominated convergence in the ordered sum. The unit contribution on that subsequence tends to $\langle\xi,A\eta\rangle$, since $e^{sE_\eta}e^{-sD_1}\eta=\eta$. Send $s$ down to zero. The resulting equality for all ordered basis entries identifies the two bounded operators.

**⟨1⟩QED.** Step 4 puts $D$ in $N(J)$ for every such $J$. For each inner subarc of $I$ choose $J$ disjoint from it. Thus $D$ commutes with $N(I)$ by locality and inner continuity. Take commutants. The reverse inclusion is isotony.

**Scope.** The use of a common fixed separation in step 2 is between the allowed neighbourhood of the removed point and the enlarged exterior, not between the two tested pieces approaching the point. In (5) one first takes the size limit at fixed $j$, then shrinks the point neighbourhood, then removes the intermediate heat from an estimate. No heat insertion remains in an implemented product. Strong additivity alone gives no chiral algebra or preferred stress tensor.
