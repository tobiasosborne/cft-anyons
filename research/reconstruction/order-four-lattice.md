# Where inside the $E_8$ lattice theory must the candidate lie?

*18 December 2026. PR39, by GPT-6.3 Astra. [Review](../reviews/reconstruction/order-four-lattice.md).*

**The target.** The current traces and the canonical extension specify an explicit ambient lattice and a position for the four currents. Write $\mathbf2_s$ for the defining $\mathfrak{sl}_2$ module on which the commuting current has charge $s$. In the eight-dimensional defining space the answer is
$$
          \mathbf2_{-3/2}\oplus\mathbf2_{-1/2}
                     \oplus\mathbf2_{1/2}\oplus\mathbf2_{3/2}.
$$
Everything below is necessary for the stated chiral realisation. Constructing the remaining fields is open.

## 1. Two conformal extensions

**Inputs.** Take [PR37](order-four-currents.md) and [PR38](order-four-quartic.md) with the full ribbon equivalence $\operatorname{Rep}(V)\simeq Z(\mathcal C)$ to the specified $3^{\mathbb Z_4}$ centre, in the labelling of [PR35](order-four-characters.md). Use $M_i$ for the corresponding simple modules, $V=M_0$. Write $\mathfrak g=V_1$, $H$ for the Hermitian simple Cartan and $J$ for the Hermitian abelian current with $g(J)=10$. Use the following inputs.

* [DMNO Lemma 3.5 and (13)–(14), pp. 8–9](https://arxiv.org/pdf/1009.2117#page=8) for the canonical algebra of a central functor and [Corollary 3.32, p. 15](https://arxiv.org/pdf/1009.2117#page=15) for the local module dimension.
* [Huang–Kirillov–Lepowsky, Theorems 3.2 and 3.4, pp. 10–16](https://arxiv.org/pdf/1406.3420#page=10) for extensions and local modules, [McRae, Theorem 1.2(1), p. 3](https://arxiv.org/pdf/2103.07657#page=3) for strong rationality and [Dong–Mason, Theorem 1, p. 2](https://arxiv.org/pdf/math/0203005#page=2) for the holomorphic VOA of charge eight. Use Huang's vertex tensor category with its usual correspondence between multiplications and vertex operators as in the proof of HKL Theorem 3.2.
* [Grossman–Izumi, Lemmas 3.2 and 3.4, pp. 17 and 20–21](https://arxiv.org/pdf/1501.07679#page=20), [PR28.2](seven-punctures.md#2-a-table-for-the-order-four-system) and [PR29.2](fewer-seams.md#2-the-order-two-seam-suffices) for the forgetful summands and signs.
* Möller, [§5.2 pp. 149–151](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=149) for the lattice VOA, its momentum action, modules and weights, [§6 p. 167](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=167) for levels and [Appendix B, especially Theorem B.2.9 pp. 255–256](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=256) for Lie algebra automorphisms. Use the usual ADE root systems of simply laced Lie algebras with roots of square two.

**Output PR39.1.** There is a chain of conformal inclusions
$$
             V\subset V_L\subset V_{E_8},\qquad
       L=\{m\in\mathbb Z^8:\ \textstyle\sum_i m_i=0\bmod4\}.
                                                                        \tag{1}
$$
The intermediate vacuum restricts to $M_0\oplus M_2$. Here $V_L$ is the fixed algebra for an order-four automorphism of the holomorphic extension. A **separate** conformal extension $W=M_0\oplus M_1$ has weight-one algebra $\mathfrak{sl}_3$ at level one and two abelian currents. The $\mathfrak{sl}_2$ inside that $\mathfrak{sl}_3$ is principal.

**⟨1⟩1.** The right adjoint of the forgetful functor applied to the unit gives a conformal extension $E\cong V_{E_8}$ with
$$
                 E=M_0\oplus M_2\oplus M_4\oplus M_5\oplus2M_8 .
$$

**Proof.** By DMNO the algebra is connected étale. Its simple multiplicities are the unit multiplicities of PR28 by adjunction. All have trivial twist. Its dimension is $\mathcal D$ by PR24.2, hence the local modules have dimension one as a category by Corollary 3.32 and $\dim Z(\mathcal C)=\mathcal D^2$. HKL gives a conformal VOA extension of CFT type by positivity and connectedness. Any ideal is a submodule of the regular algebra module, which is simple by separability and connectedness since its endomorphisms are the maps from the tensor unit into the algebra. Thus the extension is simple. Its dimension is positive, so McRae gives strong rationality. HKL Theorem 3.4 and the local module count give holomorphicity. Apply Dong–Mason.

**⟨1⟩2.** There is an automorphism $s$ fixing $V$ pointwise, with order four, fixed space $M_0\oplus M_2$ and square fixing exactly $M_0\oplus M_2\oplus M_4\oplus M_5$.

> **⟨2⟩1.** For an invertible $a$ of $\mathcal C$ the following rule on the representing functor preserves the algebra product. For $f:Fp\to1$ set
> $$
>            f^{(a)}\otimes1_a=(1_a\otimes f)e_a^p .
> $$
>
> **Proof.** Tensoring by $a$ is an equivalence, so the equation defines $f^{(a)}$. It is natural in $p$. In the crossing of $pq$ with $a$ first use $e_a^q$ and then $e_a^p$. Contract with $1_a\otimes f\otimes g$. The result is $(f^{(a)}\otimes g^{(a)})\otimes1_a$. The unit is fixed. The same hexagon in the crossed variable gives the group action up to order, immaterial here for the cyclic group. Apply DMNO (13)–(14) and representability to obtain an algebra automorphism. It preserves the corresponding vertex operator by the HKL multiplication correspondence.
>
> **⟨2⟩QED.** Use $a=\alpha_1$. Grossman–Izumi Lemma 3.4 gives eigenvalue one on the first two multiplicities and minus one on each $\varphi$ multiplicity. On the two-dimensional space at position 8, the square is minus the identity by the sign of the central lift of $\alpha_2$ in PR29.2 step 5, or by the displayed formula at $\alpha_2$ and unitarity. Thus there are no fixed vectors there. The square acts nontrivially already in weight one by PR35.

**⟨1⟩3.** The fixed lattice is $L$.

> **⟨2⟩1.** After conjugation $s$ acts by a torus character on $E_8$ momenta. Its square fixes the lattice $D_8$ in suitable orthonormal coordinates.
>
> **Proof.** The lattice VOA is generated by its weight-one Lie algebra of type $E_8$. Indeed it has the Heisenberg currents and the norm-two exponentials, and the leading coefficient of the product on two lattice momenta gives their sum up to a nonzero scalar by Möller §5.2. Roots generate the lattice. The finite-order Lie automorphism has fixed rank eight by the untwisted $E_8$ case of Kac's classification, since there is no diagram automorphism. Conjugate a fixed Cartan to the lattice Cartan by an inner automorphism, lifted by products of exponentials of weight-one zero modes. The automorphism then fixes the Heisenberg space and acts by a character on momenta, by the same product formula. From steps 1–2 and PR35 the fixed Lie dimensions for $s,s^2$ are $4+60=64$ and $64+2\cdot28=120$. The latter gives 112 roots. Among simply laced root systems of rank at most eight only $D_8$ has 112 roots. Indeed $E_7$ and $E_8$ already have more, $E_6$ leaves at most two ranks, and the $A,D$ counts are $r(r+1),2r(r-1)$ with any proper decomposition giving less. The $D_8$ root lattice has determinant four and hence index two in $E_8$. It exhausts the kernel of the nontrivial square.
>
> **⟨2⟩2.** On $D_8=\{m\in\mathbb Z^8:\sum_i m_i\text{ even}\}$ the character is $m\mapsto i^{\sum_j m_j}$ after independent coordinate signs.
>
> **Proof.** Write the character as $\prod\xi_j^{m_j}$ by extending it to the index-two overgroup $\mathbb Z^8$ using a square root. Its square is trivial on $D_8$, so $\xi_j^2$ are all the same sign by testing $e_i-e_j$ and $2e_i$ in the standard basis. If the sign were positive and $p$ of the $\xi_j$ were one, the number of fixed roots would be $2p(p-1)+2(8-p)(7-p)=4(p-4)^2+48$, never the required $64-8=56$. Thus all $\xi_j=\pm i$ and sign changes give the assertion.
>
> **⟨2⟩QED.** A fixed vector of $s$ is fixed by its square. The fixed lattice inside $D_8$ is precisely (1). The lattice Fock spaces are scalar for the character, so the fixed VOA is $V_L$. Coordinate sign changes are choices of the lattice coordinates, without requiring each to preserve the original $E_8$ gluing.

**⟨1⟩4.** The separate extension by $M_1$ exists and has the stated current algebra.

> **⟨2⟩1.** $1\oplus k$ has the usual order-two group algebra multiplication in the centre.
>
> **Proof.** The lift $k$ has underlying object $\alpha_2$, a strict order-two endomorphism in Grossman–Izumi. Its self-crossing and twist are one. Multiplying its crossing signs twice gives the unit crossing on every simple by Lemma 3.2, with $\alpha_2$ commuting with $\rho$. Thus the multiplication is central, associative and commutative. Averaging over the two group elements gives the bimodule section of multiplication, so the algebra is separable. Apply the extension and rationality argument of step 1.
>
> **⟨2⟩2.** The derived Lie algebra in $W_1$ is $\mathfrak{sl}_3$.
>
> **Proof.** By PR37–38 the restriction to $\mathfrak{sl}_2$ is a triplet, a five-dimensional simple and two singlets. The current $J$ is central by PR38. The other singlet in $M_1$ commutes with the triplet and $J$. Its bracket with the five-dimensional module lies in $V_1$ by the order-two multiplication and is equivariant, hence zero. Thus both singlets are central. The derived algebra contains the other two summands by their nontrivial simple action. Reductivity and dimension eight force $\mathfrak{sl}_3$.
>
> **⟨2⟩QED.** Its defining three-dimensional module must restrict irreducibly, since $2\oplus1$ would give doublets and no five-dimensional module in its adjoint. This is the principal embedding. The defining trace of $H^2$ is eight, equal to $g(H)$ by PR37, so the affine level is one.

**⟨1⟩QED.** Steps 1–3 give the lattice chain and its restrictions. Step 4 gives $W$. No inclusion of $W$ in this particular holomorphic extension is asserted.

## 2. Locating the abelian direction

**Inputs.** Keep §1 and the fourth moments of PR38. Put $D_i(X)=F_i(X)$ in the notation of that study, and write $R_i=D_i(H+J)-D_i(H)-D_i(J)$. Use [the same rational elimination](../../scripts/order_four_quartic.py), including its function $solve$.

**Output PR39.2.** Inside the weight-one $\mathfrak{gl}_8$ of $V_L$, the defining module for $\mathfrak g$ is
$$
        \mathbb C^8\cong
        \mathbb C^2\otimes\mathbb C^4,\qquad
        \mathfrak{sl}_2\mapsto\mathfrak{sl}_2\otimes1,\qquad
        J\mapsto1\otimes\operatorname{diag}(-3,-1,1,3)/2 .            \tag{2}
$$
This specifies the embedding up to change of basis. Equivalently $2J$ is the Cartan of the irreducibly acting $\mathfrak{sl}_2$ in the commuting $\mathfrak{sl}_4$. The latter $\mathfrak{sl}_2$ has affine level twenty in the ambient theory. Its raising and lowering currents need not belong to $V$.

**⟨1⟩1.** The eight-dimensional defining module is four doublets and the charges of $J$ on its multiplicity space come in opposite pairs.

**Proof.** The norm-two roots of $L$ are $e_i-e_j$, giving $\mathfrak{sl}_8$ and the remaining abelian Cartan line. The lattice module $V_{e_1+L}$ exists since $e_1\in L^*$. Its lowest momenta are just the eight $e_i$ of weight $1/2$. By the lattice action these span the defining representation, with its diagonal Cartan in the standard momentum coordinates. On restriction to $V$, any irreducible contributing there must have lowest weight $1/2$, by positivity and integral increments. By PR35 it is at position 9 or 12, each contributing eight states. Apply PR38 and the invariant bilinear form of PR37. In particular $J$ commutes with the simple action and has trace zero, so lies in $\mathfrak{sl}_8$. Its eigenvalues on the four-dimensional multiplicity space are $p,-p,q,-q$ for some real $p,q$. They are real and the action is diagonalisable since the restricted modules are unitarisable.

**⟨1⟩2.** $R_{24}=336$ and $R_{20}=96$.

> **⟨2⟩1.** The rows of PR38 (2) give the following three expressions, with the three numbers on each line in the order $X=H,J,H+J$:
> $$
> \begin{split}
> D_9(X)+D_{12}(X)&=(-28,\ 65/4,\ 265/4)_X+D_{24}(X)/8,\\
> D_{20}(X)&=(272,\ 107,\ 643)_X-D_{24}(X)/2,\\
> D_2(X)&=(128,\ 730,\ 2442)_X+D_{24}(X).
> \end{split}
> $$
>
> **Proof.** For $H,J$ these are the two consistent systems in PR38. For $H+J$ use metric 18, $t=8,k'=40$ by orthogonality of centre and simple ideal. The known positions $0,1,11,14,16,18,19,23,25$ have fourth moments $32,544,0,0,0,34,2,0,41/4$. Indeed at 18 and 19 the simple action vanishes, and at 25 sum the fourth powers of the weights $\pm1\pm1/2$ of the two doublets. The other entries follow from PR38. Substituting these into the same sixteen rational rows gives rank fifteen in the remaining seventeen columns. Take $D_{12},D_{24}$ free. The first, second and third displayed equations are the reduced rows at 9, 20 and 2, respectively.
>
> **⟨2⟩QED.** Since $H$ and $J$ commute, odd powers of $H$ have zero trace on each $J$ eigenspace by $\mathfrak{sl}_2$ symmetry. Thus $R_i=6\operatorname{Tr}H_0^2J_0^2$ on the tested grade. At 9 and 12 the Cartan square is the identity by PR38 and $B_i(J)=10$ by PR37. Hence $120=78+R_{24}/8$. Use the second line to get $R_{20}=643-272-107-R_{24}/2=96$.

**⟨1⟩3.** $D_{20}(J)=8$ and $D_2(J)=928$.

> **⟨2⟩1.** At position 20 the twelve states at weight $3/5$ form three triplets and three singlets.
>
> **Proof.** The quadratic row in PR37 gives $B_{20}(H)=24$. The fourth row in step 2 gives $D_{20}(H)=96$ using $D_{24}(H)=352$ from PR38 step 4 and its displayed equations. An irreducible of dimension at least five costs at least forty in the second moment. One of dimension four already contributes 164 in the fourth. With dimensions one through three, equality $D_{20}(H)=4B_{20}(H)$ excludes doublets. Each triplet contributes eight to $B_{20}(H)$, proving the assertion.
>
> **⟨2⟩QED.** The two multiplicity spaces have dimension three with opposite-paired charges, hence charges $0,\pm u$ and $0,\pm v$, respectively. This follows by the invariant symmetric forms since triplets and singlets are inequivalent real types. By step 2, $16=\operatorname{Tr}H_0^2J_0^2=16u^2$. The quadratic row gives $B_{20}(J)=8=6u^2+2v^2$. Therefore $D_{20}(J)=6u^4+2v^4=8$. Step 2 gives $D_{24}(J)=198$ and then $D_2(J)=928$.

**⟨1⟩4.** The squares of $p,q$ are $1/4,9/4$ in some order.

**Proof.** On the defining space in step 1 the second moment of $J$ is ten by PR37, so $p^2+q^2=5/2$. The fourth moment on $\mathfrak{gl}_8$ is $D_2(J)+D_0(J)=928$ by §1 and step 3. If $\lambda_j$ are the defining weights then $\sum_j\lambda_j=0$. Expanding the differences gives
$$
  928=\sum_{i,j}(\lambda_i-\lambda_j)^4
             =16\sum_i\lambda_i^4+6\left(\sum_i\lambda_i^2\right)^2 .
$$
Thus $4(p^4+q^4)=41/2$. Solving gives the two squares.

**⟨1⟩QED.** Step 4 gives (2). The Cartan of the irreducible four-dimensional $\mathfrak{sl}_2$ representation has weights $-3,-1,1,3$. Its image $2J$ has squared length forty, giving level twenty by the long-root normalisation in §1. The equality is inside the ambient weight-one algebra only.

**Open.** Construct the weight-two complement of the prescribed currents in (1), close its products and check the ribbon category. A compatible ambient lattice and an embedding of the currents are necessary conditions. Neither gives the new local fields by itself.
