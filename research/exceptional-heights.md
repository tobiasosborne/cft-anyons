# Can local height measurements supply the missing fields of the closed chain?

*17 December 2026. T28, by GPT-6.3 Astra. [Conditional review by Opus 5.5](reviews/exceptional-heights.md).*

**Question.** On [T26](exceptional-closure.md)'s closed half-$E_8$ paths, allow a matrix to read the incoming height of its own interval. Such a matrix need not commute with the puncture projections. Does this give the diagonal $(G_2)_1$ fields?

**Result under the inputs below.** There are two different answers on the same Hamiltonian. For bounded local sequences converging with adjoints on physical inputs in the full output norm, the limit algebra is exactly the original product subnet. With vanishing positive heat between insertions, the accessible algebra grows to the entire commutant of the exterior product subnet. This contains the desired extension strictly. We describe how to select its fields given the continuum algebra and three phase conventions. The heat is global.

## 1. A local height matrix

**Inputs.** Use the site block $D$ and idle letters of [L11](mobile-exceptional.md), the closed ring $H_{\mathbf1}(D^n)$ of [T26 §1](exceptional-closure.md) and its four labels
$$
     \mathcal S=\{0=(0,1),(10,1),(6,t),(12,t)\}.
$$
Each label is its own dual. In particular we may use the same letter $z$ for the central source and its outgoing label after choosing a unitary identification. Write $d_z=\dim Fz$ and $\mathcal D^2=\sum_a d_a^2$ for the sum over **height** labels $a$. Choose $\psi_z:\mathbf1\to Fz$ of norm one in the multiplicity space of [L3](tube-paths.md), so $\psi_z^*\psi_z=d_z$. Fix the vacuum choice $\psi_0=1$.

A window $J$ of $m$ consecutive blocks starts at a gap. Recut there by L3. A height operator in $J$ is postcomposition on cut component $a$ by
$$
             t_a\otimes1_{D^{n-m}},\qquad t_a\in\operatorname{End}(aD^m).
$$
Undo the recut. Equivalently one acts on paths in $J$ with both endpoint heights fixed, independently for each pair of endpoints and identically on the exterior. This includes word operators $t_a=1_a\otimes t$.

Write $D_z(b)$ for the isometric spin embedding with unit envelope, or its weighted version with envelope $b=(b_j)$, as in [L13 §2](mobile-endpoints.md), **followed** by $\Psi(-\otimes\psi_z)$ of L3. Thus
$$
 D_z(b)^*D_z(b')=n^{-1}\sum_j\bar b_j b'_j\,1,\qquad D_z=D_z(1).
$$
Use the actual carriers $p_z$ in L11 and the spin coordinates of L13, including the on-site change of basis. All $p_z^n=1$ here. Extend a weight $h$ on $J$ by zero elsewhere.

**Output T28.1.** For $z,w\in\mathcal S$ and a spin matrix $A$ in $J$ there is a height operator $E_{wz}(h,A)$ of norm at most $\|h\|_\infty\|A\|$ with
$$
 E_{wz}(h,A)D_v(b)=\delta_{zv}D_w(hb)A,\qquad
 E_{wz}(h,A)^*=E_{zw}(\bar h,A^*).                              \tag{1}
$$
In particular for $w\ne z$ the bound $\|D_w^*tD_z\|\le (m/n)\|t\|$ on all height operators is sharp.

**⟨1⟩1.** The window description is independent of the reference cut. Disjoint separated windows commute.

**Proof.** Decompose $aD^m$ into simples $a'$ with multiplicities. Its endomorphisms act as arbitrary matrices on the path copies for $(a,a')$. L3 item 3 at seam $\mathbf1$ cyclically permutes the normalised paths. Indeed the entering vertex $\gamma_1:x_1\to aD$ is selected by $\gamma^*\gamma_1$ in the sum, and $\sqrt{d_a/d_{x_1}}$ turns the input normalisation $1/\sqrt{d_a}$ into $1/\sqrt{d_{x_1}}$. This proves the description, including for a wrapped window. Refining a path at all window ends gives independent tensor factors at fixed boundary heights.

**⟨1⟩2.** For fixed $a$, there are isometries $u_{z,j,a}:a\otimes S_J\to aD^m$ with mutually orthogonal ranges over $(z,j)$, where $S_J$ denotes the spin copies in the window.

**Proof.** Put
$$
       v_{z,a}=e_a^z(\psi_z/\sqrt{d_z}\otimes1_a):a\to aFz .
$$
Apply $v_{z,a}$ on $a$, pass the copy space next to $Fz$, then apply $1_a\otimes\iota_j^z$ of [L13 §1](mobile-endpoints.md). The half-braiding is unitary. Distinct placements of $B_z^0$ among letters $R$, including $B_0^0$ distinct from $R$, are orthogonal. No choice of a charged arrow at a remote puncture occurs.

**⟨1⟩3.** Formula (1) holds for the height operator with matrices
$$
       t_a=\sum_{j\in J}h_j(p_w/p_z)^j
                     u_{w,j,a}(1_a\otimes A)u_{z,j,a}^*.                 \tag{2}
$$

**Proof.** Orthogonality in ⟨1⟩2 gives the norm and adjoint. For an idle input with the mark at $j\in J$, L3 item 1 inserts $e_a^z(\psi_z\otimes1_a)$ with weight $\sqrt{d_a}/\mathcal D$. The mark carries $1_{Fz}/\sqrt{d_z}$. Their composite gives exactly $u_{z,j,a}$ on the window, with the remaining spin copies outside in $R$. The exterior $R$ copies tensor from the unit. The normalisation $\sqrt{d_a}/\mathcal D$ does not change with $z$. Equation (2) changes the carrier $p_z^j$ to $p_w^j$ and inserts $h_j A$. The lifted index $j$ is unambiguous by $p_z^n=p_w^n=1$, and the spins are read in the recut order as in L13 (1). When the mark lies outside, the window is entirely $R$ and every summand vanishes. Linearity includes entangled spins.

**⟨1⟩4.** For a general height operator $t$ in $J$ and $w\ne z$,
$$
        \|D_w^*t D_z\|\le(m/n)\|t\|,\qquad
        \|D_w^*t D_z\xi\|\le\sqrt{m/n}\,\|tD_z\xi\|.                    \tag{3}
$$

**Proof.** Use the exterior word projection testing for a letter $B_w^0$ outside $J$. It kills every $D_z$ input and commutes with $t$ by the endpoint description in ⟨1⟩1. Thus in the pairing with $D_w$ we may keep only marks in $J$. Their coefficient norm is $\sqrt{m/n}$. Applying the corresponding $B_z^0$ test to the input gives the other factor.

**⟨1⟩QED.** Step ⟨1⟩3 gives (1). Taking $A=1$, $h=1_J$ attains both bounds of ⟨1⟩4.

## 2. What survives without filtering

**Inputs.** Use the direct sum of the four L11 Hilbert towers in T26. Let $J_n$ embed the closed path stage by this identification. Write $W_z(h)\xi=W_z(h\otimes\xi)$ for L11 (2), where $\xi$ is in the whole even NS space $\mathcal E$. Put
$$
     \mathcal K=\bigoplus_{z\in\mathcal S}P_z\mathcal E,\qquad
     W=\bigoplus_z W_z(1)|_{P_z\mathcal E}.
$$
Here $P_z$ are the sector supports of [T22](exceptional-charges.md). Write $N$ for the chiral product subnet in [T26](exceptional-closure.md), acting by $\Pi=\bigoplus_z\pi_z$ on $\mathcal K$. Take an open arc $I$ with proper closure. Use any uniformly bounded sequence $t_n$ of height operators in windows contained in $I$. Put $\widehat t_n=J_nt_nJ_n^*$. A physical limit with no loss means, for every $\xi\in\mathcal K$,
$$
    \widehat t_n W\xi\to Wb\xi,\qquad \widehat t_n^*W\xi\to Wb^*\xi .       \tag{4}
$$
The norms here are those of the **entire** tower. Use the even free interval algebra $\mathcal F$ of [T24](exceptional-transport.md).

**Output T28.2.** The set of $b$ satisfying (4) for some such sequence is exactly $\Pi N(I)$. Every weak limit of $W^*\widehat t_n W$ belongs to $\Pi N(I')'$.

**⟨1⟩1.** A height operator tested with a bra mark in a fixed exterior interval gives one common spin matrix for all four labels.

> **⟨2⟩1.** Choose a nonempty interval $K\Subset I'$ with endpoints on a fixed stage grid. For all later stages use $h=1_K/|K|$ on the grid, with arc lengths in turns. Then
> $$
>        D_w(h)^*t_nD_z=\delta_{wz}F_n,\qquad
>        D_w^*t_nD_z(h)=\delta_{wz}F_n,\qquad
>        F_n=\sum_a\frac{d_a^2}{\mathcal D^2}F_{n,a}.                       \tag{5}
> $$
> Here $F_{n,a}$ is the spin matrix obtained by restricting $t_a$ to the all-$R$ window in component $a$, tensored with identity outside and in the original spin order.
>
> **Proof.** Exterior on-site letter tests force identical mark and position in the bra and ket. At the cut immediately before the window, all its letters are copies of $1$, so by simplicity of $a$ the restricted local matrix is $1_a\otimes F_{n,a}$ on the window spins. On the rest of the path $v_{z,a}^*v_{z,a}=1_a$. The L3 cut weights square to $d_a/\mathcal D^2$ and the path trace supplies another $d_a$. The position phases cancel and the mean of $h$ is one. The same calculation works on either side. It gives $\|F_n\|\le\|t_n\|$.
>
> **⟨2⟩2.** Along a subsequence there is $F\in\mathcal F(I)$ with $W_w(h)^*\widehat t_n W_z(1)\to\delta_{wz} F$ weakly, and the same assertion when the envelopes are interchanged.
>
> **Proof.** Take a weak cluster subsequence on the separable tower. Compare fixed finite NS words with their common spin representatives in L11 (2). Equation (5) gives the equalities on the words, and uniform boundedness extends them. To see the asserted locality, use the common spin matrices for an exterior free observable $Y$ from [L12 §1](mobile-observables.md), with adjoints. Their limits on the packet vectors act by $Y$ on the NS coordinate for both envelopes. They commute at every sufficiently late stage with $t_n$ by ⟨1⟩1 of §1, first taking compact exterior supports. Moving them through $t_n$ between the two packet vectors gives $FY=YF$. Inner continuity and even free duality in T24 §1 give $F\in\mathcal F(I)$.
>
> **⟨2⟩QED.** The common spin test and its limit are ⟨2⟩1–2. Interchanging the envelopes and taking adjoints gives $F^*$ for $t_n^*$.

**⟨1⟩2.** Under (4), $b$ has no off-diagonal entries and $F$ restricts on each $P_z\mathcal E$ to $b_{zz}$, with the same assertion for adjoints.

**Proof.** In ⟨1⟩1 apply $W_w(h)^*$ to (4) on a sector $z$. The overlap of $h$ with the constant function is one. This yields $b_{wz}=0$ for $w\ne z$ and $F\xi=b_{zz}\xi$ for every $\xi\in P_z\mathcal E$, as an equality in $\mathcal E$. Use the adjoint assertion for the reverse action.

**⟨1⟩3.** The no-loss limits are exactly $\Pi N(I)$.

**Proof.** By ⟨1⟩2, $F$ reduces $P_0$. Apply [T24 §2, (1)–(2)](exceptional-transport.md) to identify it with the unique free lift of its vacuum restriction. Conversely [L12 §1](mobile-observables.md) supplies sequences of common local spin matrices acting with adjoints on the packet spaces. For a given element of $N(I)$ use its unique lift and compactly supported approximants inside $I$ as in T24. They have (4).

**⟨1⟩QED.** The first equality is ⟨1⟩3. For weak compressions, move the sequences from ⟨1⟩3 for the exterior subnet through $t_n$ at finite size, testing on physical vectors. Their full output convergence in both directions passes the identity to the limit. This gives the asserted commutant bound without (4).

## 3. What common heat makes accessible

**Inputs.** Use the same height windows and the **one** T26 Hamiltonian $\mathsf H_n$, with its common minimum subtracted. For $s>0$ form finite sequences of letters
$$
     e^{-s\mathsf H_n}t_n e^{-s\mathsf H_n}.                               \tag{6}
$$
For each letter use a uniformly bounded family as in §2 with a weak limit of its physical compressions. Allow adjoints and finite sums and products, first taking $n\to\infty$ at fixed $s$ and then $s\downarrow0$. Include the identity of the physical space by taking $t_n=1$. Take the von Neumann algebra on $\mathcal K$ generated by the results.

**Output T28.3.** This algebra is $\Pi N(I')'$. Each of its contractions is a strong-star limit of finite contractions on the closed rings, extended by zero off their stage, with limit zero off $W\mathcal K$. The finite contractions may use the common positive heats and continuous clipping. Once the T26 Q-system and a sector identification are supplied, every interval contraction of $B_\Theta$ is obtainable. This prescription includes products with physical time.

**⟨1⟩1.** A letter with weak compression limit $b$ yields $WbW^*$ in the successive limits, strongly with its adjoint.

**Proof.** By T26.1 each extended heat tends in trace norm to $We^{-sH}W^*$, with $H$ the nonnegative continuum energy on $\mathcal K$. Replace both heats using the uniform bound. Sandwiched between the two continuum heats the weak convergence gives trace-norm convergence by finite-rank approximation. Let $s\downarrow0$ and use the same argument for the adjoint. Finite products work by uniform boundedness. The upper inclusion follows from §2 and weak closure of the commutant. This last assertion concerns the limit **after** removing the heats.

**⟨1⟩2.** The obtainable operators on $\mathcal K$ include $\Pi N(I)$, the four block units and a nonzero matrix from the vacuum to every other block.

> **⟨2⟩1.** Use (4) for the subnet. In a smaller arc of fixed positive length take $J$ made of whole blocks and $h=(n/m)1_J$. Then (2) with $z=w$ and $A=1$ gives the block unit after compression.
>
> **Proof.** Equation (1) on two constant waves gives the factor $n^{-1}\sum_j h_j=1$. All other input blocks vanish. The spin comparisons converge by L11 (2), and $n/m$ stays bounded.
>
> **⟨2⟩2.** Take $z=0$, $w\ne0$, with the same $h$ and with $A=A_n$ the even spin packet of [T25 §1](exceptional-endpoints.md) for $w$, supported strictly inside $J$ including its buffers.
>
> **Proof.** In the constant waves (1) gives just the input-output spin matrix $A_n$. The spin limit of [T24 §1](exceptional-transport.md) therefore yields $P_wF_wP_0$ with all other blocks zero. Its matrix element from the sea to the specified top vector is one by the determinant calculation in T25. This gives a bounded family and a nonzero vacuum column.
>
> **⟨2⟩QED.** Apply ⟨1⟩1 to these weak limits.

**⟨1⟩3.** These generators have commutant $\Pi N(I')$.

**Proof.** A commuting operator is block diagonal. Its vacuum entry belongs to $N(I')$ by vacuum duality. Subtract the action of that element in all four sectors, which still commutes by §2. The remainder kills each vacuum column of ⟨1⟩2 and commutes with the inside algebra. It therefore kills the closed span of the orbit of the column's range under that algebra. This span is nonzero and invariant under both the inside and the outside, since the column intertwines the exterior. Strong additivity and irreducibility make it the entire sector as in [T25 §2](exceptional-endpoints.md). The remainder therefore vanishes. This proves equality by taking commutants.

**⟨1⟩4.** Every contraction in the commutant of the exterior admits the claimed simultaneous bounded approximation, with adjoints and fixed products.

**Proof.** Use Kaplansky density and norm approximation by polynomials in ⟨1⟩2 and adjoints, of limiting norm at most $1+o(1)$. At fixed polynomial use (6), representing also its constant term with a heat sandwich. At finite size apply $B\mapsto B f(B^*B)$ with $f(u)=1/\sqrt{\max(1,u)}$. This operation commutes with zero extension and preserves strong-star convergence on bounded sets by polynomial approximation of $f$. It changes a norm-$1+\epsilon$ limit by at most $\epsilon$. Diagonalise on dense vector lists as in [T25 §3](exceptional-endpoints.md). Contraction bounds then suffice for telescoping fixed products, also with actual real times on physical inputs by T26.1. This argument uses neither sharp projections at finite size nor uniform rates in the word length.

**⟨1⟩5.** The full extension gives a strict intermediate algebra
$$
       \Pi N(I)\ \subsetneq\ B_\Theta(I)\ \subsetneq\ \Pi N(I')' .        \tag{7}
$$

**Proof.** Use T26.2 to represent the extension on $\mathcal K$. Locality gives the second inclusion. Its vacuum is cyclic and separating for $B_\Theta(I)$ by [L75 Proposition 2.2](categorical-full.md). The product subnet cannot be cyclic on the four summands from the vacuum. Conversely the vacuum block projection fixes the vacuum, is not the identity and belongs to the exterior commutant. Separation excludes it from $B_\Theta(I)$.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give equality and the bounded comparison. Step ⟨1⟩5 identifies its reach and its excess.

## 4. Fixing the phases

**Inputs.** In addition to T26.2 choose one realisation of the extension with its embedding of $N$. In each of its three nonvacuum summands choose a unit vector in the ray corresponding to the specified T25 top vector $v_z$. The ray is well defined by sector equivalence. The choice of vector on that ray is extra data.

**Output.** The identification used in (7) is now unique. The uniform closed-path Hamiltonian, the height algebra and the common heat alone do not pick the three phases.

**⟨1⟩1.** There is a unique unitary intertwining the four subnet representations and sending the vacuum and the three chosen vectors to the sea and the $v_z$ respectively.

**Proof.** The multiplicities are one by T26.1. The four sector representations are irreducible and pairwise inequivalent, so each unitary identification is unique up to a scalar of modulus one. The four specified vectors fix those scalars.

**⟨1⟩2.** The procedure in §3 works for every such choice.

**Proof.** The block scalars commute with the subnet, time and rotations. They preserve the entire exterior commutant by conjugation. Thus (7) and the approximation of each chosen field hold for all the choices. In particular no uniqueness of a concrete subalgebra follows from the approximation criterion.

**⟨1⟩QED.** Step ⟨1⟩1 gives the prescription with the extra data. Step ⟨1⟩2 gives the freedom left by the two limit tests. For the finite data, [S1](reviews/exceptional-heights.md#supplements) implements the three phases by counting marked letters of each label. This symmetry preserves every window algebra as a set, commutes with the Hamiltonian and rotation and intertwines the vector refinements. By [S2](reviews/exceptional-heights.md#supplements) any phase-invariant von Neumann algebra between $B_\Theta(I)$ and $\Pi N(I')'$ already equals $\Pi N(I')'$. Thus a prescription covariant under the symmetries of these finite data cannot select $B_\Theta(I)$. For the separate issue of the stabiliser of the extension see [T26 review, R1](reviews/exceptional-closure.md).

**Scope.** This calculation uses the logarithmic-range mobile interaction. It does not construct an exact refinement of the entire height algebra. The operations in (6) use global heat, and the larger algebra in (7) is not itself a local net. It contains the same noncentral block projections in every interval. Finding a local prescription for the intermediate algebra, with charged representatives obeying (4), requires changing at least one hypothesis of §2. By [S3](reviews/exceptional-heights.md#supplements), even unbounded norms cannot give a different label in a physical norm limit from an exact idle input $D_zs_n$. This last assertion does not cover approximate inputs with uncontrolled amplification of their errors.

**Diagnostic.** The [packet tests](../tests/test_exceptional_heights.py) use two marks with the same underlying unit and distinct Ising grading characters. They check a wrapped window, the cut weights, the exterior detector and the difference between bare and compressed products. They do not test half-$E_8$ crossings.
