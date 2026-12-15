# The tricritical vacuum space of six complex fermions

*15 December 2026. T1. Developed and written by GPT-6.2 Sol from a proof by GPT-6.3 Astra, checked independently at integration. [Review](reviews/tricritical-currents.md).*

**Question.** Which stress tensor and local net remain after imposing the nonnegative current-mode constraints on two chiralities of six complex NS fermions?

**Result.** Subtracting the Sugawara stresses of the spin, colour and two number currents leaves $c=7/10$ in each chirality. The joint current highest space is exactly the product of the two irreducible $c=7/10$ Virasoro vacuum modules. The corresponding stress exponentials generate a Haag-dual time-zero net. This is a continuum calculation on a Fock space.

## 1. Currents of the six-flavour CAR

Let $V=\mathbb C^2\otimes(\mathbb C^2\oplus\mathbb C)$, with spin the first factor and colour the second. In branch $\varepsilon=\pm$ use the chiral coordinate $t=\varepsilon j\in\mathbb Z+\frac12$, with all $t<0$ filled in the reference sea. Let $\mathcal H_F$ be the two-branch particle–hole Fock space and $\mathcal D_{\rm fin}$ the linear span of finite-flip words. The total free energy $D$ counts $\sum|t|$ over flips. Its branch operators $D^\pm$ have finite-dimensional joint eigenspaces.

Take $T^a=\sigma_a/\sqrt2$ for the three Pauli matrices $\sigma_a$, so $\operatorname{Tr}_2(T^aT^b)=\delta_{ab}$ and $[T^a,T^b]=i\sqrt2\sum_c\epsilon_{abc}T^c$. In the second factor let $P_2$ and $P_1$ project onto the two- and one-dimensional summands. Use the eight Hermitian matrices
$$
X^a=T^a\otimes1_3,\qquad Y^a=1_2\otimes(T^a\oplus0),\qquad
Z=1_2\otimes P_2,\qquad W=1_2\otimes P_1 .
$$
Each triplet closes under brackets, with the displayed structure constants. The two triplets and the two number directions commute across the four families and have zero cross trace. Their traces of squares on $V$ are $3,2,4,2$, respectively.

Suppressing $\varepsilon$ for one branch, use sea normal ordering, which subtracts the sea contraction:
$$
J^A_m=\sum_{t,i,j}A_{ij}:c^*_{t-m,i}c_{t,j}:,\qquad
L_m=\sum_{t,i}(t-m/2):c^*_{t-m,i}c_{t,i}: .
$$
Each sum is finite on a finite-flip word: for $m\ne0$, apart from terms meeting a flip, the Pauli principle leaves only the transitions across the sea boundary. The terms at $m=0$ act only on flips after the scalar subtraction. The operators map $\mathcal D_{\rm fin}$ into itself, with $J_m^{A*}\supset J_{-m}^{A^*}$, $L_m^*\supset L_{-m}$, and $L_0=D^\varepsilon$. Operators of opposite branches commute since their bilinears are even.

Here is the CAR calculation in these conventions. Cut off the one-body indices to a finite interval about zero. For finite matrices $U,V$ the commutator of the normal-ordered second quantisations is the normal-ordered quantisation of $[U,V]$ plus the scalar
$$
\operatorname{Tr}\big(PU(1-P)VP-PV(1-P)UP\big)
$$
with $P$ the filled projection. This follows by the CAR and cancellation of the filled–filled terms in the finite trace. Once the cutoff contains the flips and all the fixed shifts, its commutator artifacts at the ends act as zero after normal ordering, since the incoming and outgoing indices there are both filled or both empty. The surviving scalar only sees the sea crossings. In the one-body current commutator the matrix part is the shift by $-(m+n)$ with matrix $[A,B]$. For $m>0$ the trace at $n=-m$ is $m\operatorname{Tr}_6(AB)$, from the $m$ empty levels $s=\frac12,\ldots,m-\frac12$ with filled $s-m$. Hence
$$
[J^A_m,J^B_n]=J^{[A,B]}_{m+n}+m\operatorname{Tr}_6(AB)\delta_{m+n,0}.
$$
With one free stress mode, the one-body commutator has coefficient $-n$, and the scalar at opposite shifts vanishes by $\sum_s(s-m/2)=0$. With two free stress modes the one-body commutator is $(m-n)$ times the mode $m+n$. Its scalar for $m>0$ and $n=-m$ is $6\sum_s(s-m/2)^2=6(m^3-m)/12$. These trace formulas and their antisymmetric counterparts give
$$
[L_m,J^A_n]=-nJ^A_{m+n},\qquad
[L_m,L_n]=(m-n)L_{m+n}+\frac{6}{12}(m^3-m)\delta_{m+n,0}.
$$
In particular all modes have the stated degree under the nonnegative free energy. The four affine factors have levels $3,2,4,2$ with the above normalisation.

## 2. Sugawara subtraction

For one triplet write $J^a_m$ for its current modes, $k$ for its level, and $f^{abc}=\sqrt2\,\epsilon_{abc}$. For a single number direction use one index and $f=0$. Define
$$
Q_m=\sum_{a,r}:J^a_{m-r}J^a_r:,\qquad S_m=\frac{Q_m}{2(k+h^\vee)},\qquad
h^\vee=2\ \text{for a triplet},\quad h^\vee=0\ \text{for a number direction}.
$$
This normal ordering puts the $r$-mode on the left when $r<0$ and leaves it on the right when $r\ge0$. Since positive modes lower free energy, either the large positive $r$ mode or the large positive $m-r$ mode is on the right in each tail. Thus all sums act finitely on every vector of $\mathcal D_{\rm fin}$. Adjointness follows by $r\mapsto-r$, with the zero-index ordering immaterial because $[J^a_0,J^a_{-m}]=0$.

For clarity, the following verifies the Sugawara constants by finite reordering. In $[J^b_n,Q_m]$ the two central contractions give $2knJ^b_{m+n}$. For the Lie terms, restore normal ordering using the new right index $r+n$ in the term from commuting with $J^a_r$. The normally ordered sums then cancel, by changing variables and interchanging $a,c$ in the factor $if^{bac}$. The ordering correction for $n>0$ occurs at $-n\le r<0$, and each contributes
$$
\sum_{a,c}if^{bac}[J^c_{r+n},J^a_{m-r}]
=4 J^b_{m+n}
$$
for a triplet. Indeed the central term vanishes by antisymmetry, and $-\sum_{a,c}f^{bac}f^{cad}=4\delta_{bd}$ multiplies $J^d_{m+n}$. For $n<0$ there are $|n|$ crossings with the opposite sign. The number directions have no correction. Thus $[J^b_n,S_m]=nJ^b_{m+n}$ for each factor.

To compute $[S_m,S_l]$, use $[S_m,J_r]=-rJ_{m+r}$. Commuting through the two factors gives the coefficient $(m-l)$ on the restored normally ordered sum, since the two coefficients at a common index $r$ are $r-l$ and $m-r$. For $m>0$ the correction from changing the sign test from $r$ to $r+m$ in the second factor is the scalar
$$
\sum_{a}\sum_{r=-m}^{-1}(-r)k(r+m)\delta_{m+l,0}
=\frac{k\,d}{6}(m^3-m)\delta_{m+l,0},
$$
where $d$ is the number of directions in the factor. The commutator of two currents of the same direction has only a central term. When $m=0$ there is no crossing, and the negative $m$ formula follows by adjointness from positive $m$. Dividing by $2(k+h^\vee)$ gives the Virasoro bracket for $S_m$ with central charge $kd/(k+h^\vee)$. These manipulations are equalities on the finite span, since every normally ordered sum and each ordering correction acts there by a finite sum. They reproduce the standard simple-factor Sugawara relations. [Frenkel–Ben-Zvi, §§3.1.1–3.1.2, pp. 64–66](https://math.berkeley.edu/~frenkel/loop.pdf#page=78).

The four current stresses commute across factors by the current brackets. Write $S_m$ now for their sum and set $L_m^{\rm cos}=L_m-S_m$. It commutes with each current, hence with the sum of current stresses. Subtracting the two Virasoro brackets gives the Virasoro bracket of $L^{\rm cos}$ with
$$
c_{\rm cos}=6-\left(\frac95+\frac32+1+1\right)=\frac7{10}.
$$
The calculation holds on each branch with the same central charge. The zero modes of the current stresses are
$$
S_0=\sum_A a_A\left((J_0^A)^2+2\sum_{r>0}J_{-r}^AJ_r^A\right),
\qquad
a_A=\frac1{2(k_A+2)}\ \text{on triplets},\quad a_A=\frac1{2k_A}\ \text{on number directions}.
$$

## 3. The joint current highest space

Define $\mathcal D_{\rm phys}$ by imposing $J^A_{\varepsilon,m}\xi=0$ for every $m\ge0$, branch and direction, on $\mathcal D_{\rm fin}$. Let $\mathcal H_{\rm phys}$ be its closure. The constraints respect the joint grading in the sense that any fixed mode shifts one grade by exactly its index with the lowering sign. Thus $\mathcal H_{\rm phys}$ is the orthogonal sum of the joint-degree kernels. Equivalently a Hilbert vector belongs to it if all tests $\langle J^A_{\varepsilon,-m}\eta,\xi\rangle$ vanish for finite $\eta$ and all $m\ge0$. Indeed a test of fixed bidegree sees only one source bidegree of $\xi$, and every source grade is finite-dimensional.

The expression for $S_0^\varepsilon$ shows that $L^{\varepsilon,\rm cos}_0=D^\varepsilon$ on this space. Also, $J^Z_0$ and $J^W_0$ are the relative fermion numbers of the first four and last two flavours in a branch. Their simultaneous vanishing implies zero total relative charge in that branch. The parity of the number of flips equals the parity of that charge, and every flip contributes a half-integer to $D^\varepsilon$. Therefore each physical bidegree lies in $\mathbb N_0^2$, and the space is in the even Fock subspace. The zero bidegree of the full Fock space is just the reference vacuum line $\mathbb C\Omega$.

All $L^{\varepsilon,\rm cos}_m$ preserve the current constraints. The sea vacuum belongs to their joint kernel of positive modes by positivity of the free grading and is of coset weight zero. Thus also $L^{\varepsilon,\rm cos}_{-1}\Omega=0$ by the bracket at $1,-1$ and adjointness. Let $\mathcal W$ be the span of joint negative-mode descendants of $\Omega$ under the coset stresses. It is graded and invariant under all coset modes by their Virasoro brackets. In each finite bidegree its orthogonal complement inside $\mathcal D_{\rm phys}$ is invariant as a graded subspace, by adjointness. If it is nonempty, choose a homogeneous nonzero vector in it of least total grade. It is killed by all positive modes of both branches, as they lower that total grade.

The discrete-series necessity theorem applies to each of the two cyclic highest-weight representations on this vector. One can apply it directly at the level of the Verma form: the map to the cyclic descendant span carries the normalised contravariant form to its positive inner product. Thus a pair $(c,h)$ admitting a negative Verma-form vector cannot occur. For $c=7/10$ the parameter in the theorem is $m=4$, yielding weights
$$
0,\quad\frac1{10},\quad\frac35,\quad\frac32,\quad\frac7{16},\quad\frac3{80}.
$$
Here $h_{p,q}=((5p-4q)^2-1)/80$ with $p,q\ge1$ and $p+q\le4$. The only integer is zero. Both weights of the proposed complement vector would therefore be zero, contradicting uniqueness of the Fock grade $(0,0)$. Hence $\mathcal D_{\rm phys}=\mathcal W$. [Friedan–Qiu–Shenker, Theorem 1 and (4)–(5), p. 535](https://www.physics.rutgers.edu/~friedan/papers/Commun_Math_Phys_107_535_1986.pdf#page=1).

The subtraction is also the diagonal spin coset at the level of stress modes. On the first four flavours let the spin stress be the level-two Sugawara stress for $T^a\otimes P_2$; on the last two let it be the level-one stress for $T^a\otimes P_1$. The sum of the internal spin, colour and number stresses on the first group has charge $3/2+3/2+1=4$. The internal spin and number stresses on the second have charge $1+1=2$. In each group the difference from its free stress is a unitary Virasoro action of charge zero, by the same calculation as §2. It vanishes on the whole group Fock space by a free-grade induction. At the smallest free grade not already killed, take a weight eigenvector of its difference zero mode orthogonal to the common kernel. Its positive modes land in lower grades killed by all modes, and are orthogonal to those grades by adjointness. This makes it highest weight, and the $c=0$ case of the same discrete series forces weight zero. The bracket and adjointness then give zero norm for every negative mode applied to it, a contradiction. So the full free stress equals the sum of these internal stresses. Subtracting $S$ cancels the colour and number stresses and leaves precisely the two spin stresses at levels two and one minus the diagonal spin stress at level three.

## 4. Energy bounds, integration and locality

On $\mathcal D_{\rm phys}$ an elementary energy estimate suffices for integration. Fix one branch and a grade $E$ in it, leaving the opposite grade fixed. For $m>0$ let $M_m(E)$ be the norm of the lowering mode between its grades $E$ and $E-m$, taken as zero if a grade is absent. Adjointness and the Virasoro bracket give
$$
\|L^{\rm cos}_{-m}\xi\|^2
=\|L^{\rm cos}_m\xi\|^2+
\left(2mE+\frac{c_{\rm cos}}{12}(m^3-m)\right)\|\xi\|^2
$$
on grade $E$, and $M_m(E)$ is the norm of $L^{\rm cos}_{-m}$ on grade $E-m$. Iteration, starting with $M_m(E)=0$ for $E<m$, bounds $M_m(E)^2$ by $E^2+(c_{\rm cos}/12)(m^2-1)E$. The raising-mode bound holds with $E+m$ on that right-hand side. Different bidegrees have orthogonal images under a fixed mode, so for a numerical constant $C$ this gives
$$
\|L_m^{\varepsilon,\rm cos}\xi\|\le C(1+|m|)^{3/2}\|(1+D)\xi\|.
$$
The grade shift gives the estimate in graph norm of $(1+D)^a$ with an extra $(1+|m|)^a$ and one additional energy power on the right. Consequently the modes and their brackets extend to the smooth domain $\bigcap_{a\ge1}\operatorname{Dom}(1+D)^a$ in $\mathcal H_{\rm phys}$, using spectral truncations converging in each graph norm.

This verifies (A), (V), (H) and (B) of [R10](chiral-energy.md). For real smooth functions $f$, the smeared stresses $\sum_m\widehat f_m L^{\varepsilon,\rm cos}_m$ are essentially self-adjoint on that domain by R10 B4, with $\mathcal D_{\rm phys}$ also a core by the same energy cutoffs and linear energy bound. This holds for a sum of the two real smearings as well, by [R11](integration.md) I3. R11 gives the projective action of the two diffeomorphism covers and strong commutation between the two chiral smearings. The integral branch spectra give descent to the two circle diffeomorphism groups by R11 I5.

Since the vacuum descendant span exhausts the physical domain, [R12](stress-net.md) identifies $\mathcal H_{\rm phys}$ with the tensor product of the two Hilbert completions of $L(7/10,0)$ and identifies its stress exponentials with the two usual chiral Virasoro nets. The first positive total energy is $2$, with one vector $L^{\varepsilon,\rm cos}_{-2}\Omega$ from each chirality. Their squared norms are $c_{\rm cos}/2$, and the grade-one descendants vanish. In the product net put $a_R=t_{\rm cyl}-x$ and $a_L=t_{\rm cyl}+x$. For a spatial arc $I$, the time-zero algebra generated by the right smearings in $-I$ and left smearings in $I$ is
$$
\mathcal B(I)=\mathcal A_{\mathrm{Vir},\,7/10}(-I)\ \bar\otimes\ \mathcal A_{\mathrm{Vir},\,7/10}(I).
$$
Each chiral algebra is generated by real smooth stress exponentials with support in the indicated open arc, and the chiral net is Haag-dual. This is the vacuum net construction in Carpi §2.4, equation (28), together with §2.1, equation (5). Since reflection takes $I'$ to $(-I)'$, the tensor commutant formula gives $\mathcal B(I)'=\mathcal B(I')$. In particular this is a duality statement on the entire joint current highest space. Spatial rotations are generated with the sign $e^{ix(D^--D^+)}$, and $D=D^++D^-$ generates time translations in the $e^{it_{\rm cyl}D}$ convention. [Virasoro net generation](https://arxiv.org/pdf/math/0306425#page=10), [chiral Haag duality](https://arxiv.org/pdf/math/0306425#page=4).

On a lifted double cone $I_R\times I_L$ the two factors use $I_R$ and $I_L$ separately. Their circle periodicity makes this well defined on the cylinder, where the deck transformation shifts the right and left coordinates by opposite full turns. Locality and covariance follow from the product of the two chiral nets.

## Scope

The continuum target here is the tensor product of the two tricritical chiral vacuum nets. Inclusion of nonvacuum modules as local fields and a diagonal modular invariant require additional input. A lattice construction has to establish the selection of this current highest space and convergence of the local representatives of the coset stress.
