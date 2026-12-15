# Can the category change the limiting CFT at fixed central charge?

*15 December 2026. W50. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/symmetry-hopping.md).*

**Question.** Can a single hopping rule give inequivalent conformal nets, even for two categories with identical fusion coefficients and the same number of fermion flavours?

**Answer in brief.** Yes, for a class of symmetric input categories. Take $\operatorname{Rep}(G)$ and a unitary representation $V$ of a finite group with a central element acting by $-1$. Use $Y=\Lambda^* V$ at each site. The limit in the trivial charge space is the vacuum net of $G$-invariants of $\dim V$ complex Dirac fields. The central charge per chirality is $\dim V$. The weight-one multiplicities already distinguish the dihedral and quaternion examples of dimension two. The one-dimensional cyclic examples retain $c=1$ and differ at weights $(1/2,1/2)$.

## 1. Input and finite system

Choose a faithful irreducible unitary representation $V$ of dimension $d$, with $z\in Z(G)$ an involution acting as $-1_V$. Put $h=\operatorname{ord}(\det V)$ as a character. Take a doubling sequence from a sufficiently large $n_0$ divisible by $4h$. These hypotheses are on the input. The symmetric tensor structure is used to form exterior powers. The chosen site object and its distinguished vacancy are
$$Y=\bigoplus_{r=0}^d\Lambda^r V,\qquad i\colon\mathbb C=\Lambda^0 V\hookrightarrow Y.$$
In particular the extra summands for $d>1$ allow more than one flavour to occupy a site. This is a different choice from the simple hard-core particle of the paired model.

Use the ordered exterior-product identification
$$Y^{\otimes n}=\mathcal F_n=\Lambda^*(\mathbb C^n\otimes V),\qquad
K_{1,n}=\operatorname{Hom}_G(1,Y^{\otimes n})=\mathcal F_n^G.$$
The superscript $G$ denotes invariants. Write $\Gamma$ for exterior second quantisation of a unitary and $d\Gamma$ for the sum of a one-body operator over particles. On two adjacent sites take
$$B=d\Gamma\big(-(|0\rangle\langle1|+|1\rangle\langle0|)\otimes 1_V\big).$$
It is a $G$-intertwiner. Sum cyclic translates of $B$ by the ordinary right site rotation on the neutral ring.

**1. The seam and the sea.** This Hamiltonian is the restriction to $\mathcal F_n^G$ of
$$H_n=d\Gamma\big(-(s_-+s_-^*)\otimes1_V\big),\qquad s_-e_j=e_{j+1},\quad s_-e_{n-1}=-e_0,$$
with the first rule for $j<n-1$. Its unique ground vector is the filled negative sea of energy $E_n=-2d\csc(\pi/n)$.

*Proof.* The element $z$ acts as fermion parity, so invariant vectors are even. Moving $r$ particles from the last site past the other $p-r$ particles gives sign $(-1)^{r(p-r)}$. The antiperiodic shift contributes $(-1)^r$, making the total sign $+1$ for even $p$. This proves the rotation identity and hence the bond identity, since even operators on an interval act there in site order without a string outside it. There are $n/2$ strictly negative momenta per flavour and no zero. Their sum per flavour is $-2\csc(\pi/n)$. The filled sea transforms by $(\det V)^{n/2}=1$ and belongs to the required space. $\square$

## 2. Limit and identification

Let $\mathfrak h_n,p_n,\mathcal E,\Pi$ be as in [W23](fermi-net.md) for a single flavour. Use
$$\mathfrak A_n=\operatorname{CAR}(\mathfrak h_n\otimes V)^G=\operatorname{End}_G(Y^{\otimes n}),\qquad
K_n=\frac n{4\pi}(H_n-E_n).$$
The algebra is taken before restricting the representation to the invariant vectors. For an arc $I$, take the invariant CAR algebra supported there. It is the ordinary local intertwiner algebra on an unwrapped arc because every invariant is even. For arcs through the seam use the antiperiodic shift on the ambient CAR algebra. On $K_{1,n}$ this agrees with the categorical rotation of item 1. The choice on the auxiliary charged blocks makes no assertion about the other punctures.

Use W23 §7, with $G_n$ the orbital circuit of [W22](fermi-routing.md) item 4 and $C_n$ the detail-only cell unitary of its item 5. The latter takes the two filled slots $8X+4,8X+5$ to the occupied detail subspace in each cell. The retained map is $S_n=(G_nC_n)P=G_nP$. Use the unital CAR map induced by $S_n\otimes1_V$. The vector step places the input in the retained slots, wedges the filled details (two fully filled slots per new cell) on the right, and applies $\Gamma((G_nC_n)\otimes1_V)$. The detail has even parity and character $(\det V)^{n/2}=1$, so the vector step is equivariant and intertwines the CAR map. The filled details can be prepared from vacancies by a bounded local invariant unitary on groups of $h$ cells. In each group swap the empty and filled detail vectors, both invariant, acting trivially on their orthogonal complement. There is an integral number of groups and no sign from moving a pair of full slots. The orbital gates are equivariant. This gives local preparation with the shrinking collars of W23.

**2. The tower.** In the Hilbert limit of the neutral stages, the interval algebra and vacuum are
$$\mathcal B_G(I)=\left.\mathcal F(I)^G\right|_{\mathcal H^G},\qquad \Omega,$$
where $\mathcal H$ is the Fock representation of $\operatorname{CAR}(\mathcal E\otimes V)$ with filled projection $\Pi\otimes1$, $\Omega$ its vacuum and $\mathcal F(I)$ the weak closure of the CAR on $L^2(I;\mathbb C^2)\otimes V$. In the abstract inductive limit the interval algebra is the norm closure of the collared local images and is the invariant CAR on that subspace. Real time with $K_n$ and rotations by multiples of four sites with limiting angle converge strongly on the neutral limit to their Fock implementers. Evolved finite-stage observables converge in norm inside the inductive limit, uniformly on compact time intervals.

*Proof.* Work first on the full CAR and Fock spaces. The one-particle limit and arc identifications in W23 Theorems 1 and 2 tensor with the finite-dimensional $V$ since all one-body maps act identically on every flavour. The quasi-free determinant formula gives the same state limit. For vector convergence the exact orbital unitary takes the enlarged sea to the finer sea up to phase. On exterior degree $p$ the circuit error is at most $p\delta_n$ by telescoping, with $\delta_n$ the one-body error and $p\le 2nd$. This is summable by W22 item 4. Choose the sea phases recursively. The limit vector is cyclic since the full finite matrices act irreducibly at every stage, and compression of a commuting operator gives the same scalar at all stages by [W25](fermi-limit.md) Lemma A. Thus the representation and vector are exactly the quasi-free GNS representation. The argument of W25 Proposition B tensors with $V$, so the one-body motions converge strongly. Norm continuity of $a(f)$ in $f$ gives norm convergence on every finite polynomial. On the cyclic set of polynomials applied to the vacuum this also gives strong convergence of the implementing unitaries as in W25 Theorem C, since the finite vacuum is fixed by the subtracted dynamics and the momenta in the sea sum to zero. Extend by contractivity.

The group acts by the limit of the compatible finite actions and fixes the vacuum, hence acts by the canonical vacuum implementers. Averaging over $G$ is a contraction on the algebras and an orthogonal projection on vectors. It commutes with the embeddings, preserves supports and carries a dense union onto a dense subset of the invariant part. The invariant Hilbert limit is consequently $\mathcal H^G$. Averaging is also normal on the local von Neumann algebras, giving the weak closure in the statement. All motions commute with this projection. $\square$

**3. The net.** Take the two chiral CAR algebras in the coordinates and polarisation of [W24](dirac-net.md) §§1–4, now with multiplicity $d$. For a double cone $O$ let $\mathcal F(O)$ be their graded product on $\mathcal H$ and put
$$\mathcal A_G(O)=\left.\mathcal F(O)^G\right|_{\mathcal H^G}.$$
This is a local, Haag-dual conformal net on the cylinder with $c_R=c_L=d$. It gives item 2 on the time-zero arcs. Every double-cone algebra is generated by time translates of time-zero arcs inside it.

*Proof.* The field representation is the graded product of $d$ copies of the charged free fermion per chirality. W24's sources S1–S4 give the vacua, positive-energy chiral implementers and central charges, which add under tensor products. In particular see [Tener, Propositions 2.23 and 2.26](https://arxiv.org/pdf/1611.01176v2#page=19) and [Carpi, Kawahigashi and Longo, p. 13](https://arxiv.org/pdf/0705.3609v2#page=13). The group commutes with both chiral geometric actions on test functions. The implementer commutator is therefore a scalar by irreducibility of the full CAR. For fixed $g\in G$ it is a root of unity by finiteness of the order of $g$, and is one by continuity from the identity on the connected diffeomorphism covers. Thus all geometric implementers restrict, with the same projective multiplier. Global parity is in $G$, so locality, the spatial turn and pointwise fixers follow as in W24 items 2, 5 and 6. The Möbius translation generators are positive by the argument of W24 item 2 on each factor and restriction to the invariant space. The vacuum is still unique and cyclic on every double cone by averaging the dense orbit of the field vacuum. Locality gives separation.

For duality write $E$ for the group average on vectors, $U_g$ for the group and $M=\mathcal F(O)$. Since $E$ commutes with $M^G$, the commutant on $E\mathcal H$ is
$$E(M^G)'E=E(M'\vee\{U_g\}'')E=EM'E.$$
The last equality follows by moving the group elements of every word to the right, using $U_gE=E$, then taking weak closures. The compression of $M'$ is weakly closed since it equals the restriction of $(M')^G$ by averaging. Twisted duality of the CAR, [Baumgärtel, Jurke and Lledó, Theorem 7.1](https://arxiv.org/pdf/math-ph/0204029#page=27), gives $M'$ as the parity twist of $\mathcal F(O')$ as in W24 item 7. The twist is scalar on $E\mathcal H$, so the result equals $\mathcal A_G(O')$.

For generation, the smaller equal-sided diamonds inside $O$ contain all invariant operators in one chiral factor supported in a sufficiently short subarc. In particular they contain the sums
$$D(f,g)=\sum_{b=1}^d a^*(f\otimes e_b)a(g\otimes e_b)$$
for $f,g$ on such a subarc and an orthonormal flavour basis $e_b$. They generate these operators for the whole chiral arc. Subdivide into short pieces such that neighbours still fit a short arc. For disjoint pieces use a chain of intermediate unit vectors $h$ on successive pieces and the identity $[D(f,h),D(h,g)]=D(f,g)$ when $\langle g,f\rangle=0$. Sum over the pieces. The exponentials of skew combinations therefore implement, by the CAR, any finite-dimensional unitary of the scalar test functions tensored with $1_V$ and equal to the identity off their span. In each branch move the finitely many scalar functions of an averaged local polynomial into an arbitrarily short subarc by such a unitary, extending the isometry of their span on the sum of the initial and target spans. These moves commute with $G$. Choose the target subarcs to fit one equal-sided diamond inside $O$. Its invariant algebra contains the moved polynomial. Conjugate back and take weak closures. The same argument globally, or approximation on the circle minus a point, shows irreducibility since the global field algebra is $B(\mathcal H)$ and averaging and compression give $B(\mathcal H^G)$. $\square$

## 3. Distinguishing the theories

**4. The first chiral shell.** At weight $(1,0)$ the multiplicity is
$$\dim(\Lambda^2(V\oplus V^*))^G
=1+2\dim(\Lambda^2 V)^G.$$
Indeed a single chirality has one particle and one hole mode of energy $1/2$ per flavour, transforming as $V$ and $V^*$. At energy one take two of these modes. The cross term is $\operatorname{End}_G(V)$, a line by irreducibility. Every such vector is Virasoro primary. Modes with index at least two lower the energy below zero, and $L_1$ has no vacuum component because $L_{-1}\Omega=0$. The opposite chirality is in its vacuum. The dimension of $(\Lambda^2 V)^G$ is one for an irreducible of quaternionic type and zero for real or complex type.

Take the two-dimensional representations of the dihedral group $D_8$ of order eight and the quaternion group $Q_8$. Use the symmetries of a square and the defining matrices in $SU(2)$, respectively. Their centres act by parity. Both have four one-dimensional characters forming the Klein group and one two-dimensional simple. Its square is the sum of the four characters in both cases, as follows by squaring the character with values $2,-2,0$ on $1,-1$ and the remaining elements. But the determinant is the reflection sign in the first case and trivial in the second. Thus the two vacuum nets have the same $c_R=c_L=2$ and different $(1,0)$ multiplicities, **one and three**. Both have four states at $(1/2,1/2)$ by self-duality, so the first energy multiplicities are six and ten.

For the generating characters of $\mathbb Z_2$ and $\mathbb Z_4$ take a common initial size divisible by sixteen as above. Neutrality of the sea alone needs divisibility by eight for the latter group. Both sites have the form $1\oplus V$ and both theories have $c_R=c_L=1$. At $(1/2,1/2)$ count singlets in $(V\oplus V^*)^{\otimes2}$. There are **four and two** respectively, since equal-sign pairs are neutral only in the first example. These are also primary since both chiral weights are below one. Each theory has one state at each chiral weight one, so even the multiplicity at total energy one differs, six versus four. The comparisons use the vacuum net with its time translations.

## 4. Scope and diagnostics

The category enters via allowed local intertwiners and neutral states. The kinematics and the local rule are uniform in the specified symmetric input. An arbitrary unitary fusion category need not have this structure. No claim is made for half-$E_8$, a full system of twisted sectors, recovery of the original category or novelty of the continuum fixed-point construction.

The [finite checks](../tests/test_symmetry_hopping.py) use explicit representations at four sites for the dihedral and quaternion examples. They check the seam and the local bond and find first-shell ranks $6$ and $10$. The cyclic checks include the non-neutral four-site sea for $\mathbb Z_4$. The calculations test finite identities only.
