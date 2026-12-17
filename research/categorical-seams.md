# Which lattice operations can carry the defect category?

*17 December 2026. L77, by Gemini 4 Neon. [Conditional review by Opus 5.5 and GPT-6.2 Sol](reviews/categorical-seams.md).*

**Question.** Which part of the full extension can be recovered with a fixed set of loop operators and microscopic word morphisms?

**Result after revision.** A microscopic word operator preserves the puncture. That fact constrains its physical limit only if one identifies what the lattice puncture projection becomes. We give the finite calculation, then a sufficient convergence hypothesis. See the [referee’s counterexample](reviews/categorical-seams.md) to the original unconditional claim. The numbering follows [L75](categorical-full.md).

## 5. The puncture and the physical projection

On the neutral ring of [L75 Theorem 2.3](categorical-full.md) each closed loop acts by $d_c$ because only the trivial puncture is used. The same spin matrices and gates run on qubits after increasing the block length if necessary ([HJ18 §4](haagerup-vector.md)). This property comes from the chosen encoding. The two-interval index says nothing by itself about the action of defects.

Fix the inclusion of the two chiral subnets in $B_\Theta$ and assume $\Theta$ is Lagrangian. Its category of right modules is the algebraic candidate for defects preserving this inclusion. Write
$$
  \mathcal E_\Theta:=\mathcal Z_\Theta=(\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}})_\Theta
  \qquad\big(\text{for }A_L=A_R,\;\Theta=Z(Q):\;\mathcal E_\Theta\simeq{}_Q\mathcal D_Q\big), \tag{5}
$$
Use the right-module tensor convention of [DMNO §3.3, p. 9](https://arxiv.org/pdf/1009.2117v2#page=9). The free-module functor $z\mapsto z\otimes\Theta$ identifies with the central forgetful functor under $Z(\mathcal E_\Theta)\simeq\mathcal Z$. Its right adjoint $I_{\mathcal E}$ sends the unit to $\Theta$. The bimodule tensor product in (5) is over $Q$ and corresponds to module endofunctors of the category of right $Q$-modules, with the order $T_M\circ T_{M'}$ corresponding to $M'\otimes_Q M$ for $T_M=-\otimes_Q M$. [DMNO §§3.4 and 4, pp. 10, 16–17](https://arxiv.org/pdf/1009.2117v2#page=16).

For two full centres with matching chiral sector categories, BKLR identifies the irreducible transparent boundaries with simple bimodules. A classification of general continuum solitons and their composition would require a further argument. [BKLR Theorem 4.44, p. 66 & §§5.4–5.5, pp. 84–86](https://arxiv.org/pdf/1407.4793#page=66).

The following examples concern the module category. References to the Haagerup nets use the chiral hypotheses of [HJ4 §1](haagerup-annulus.md) and the identification of $L_3$ in [HJ29 Proposition 4.1(1)](haagerup-extensions.md).
- For $B_{\mathrm{diag}}$ of Haagerup: $\mathcal E_{\mathrm{diag}}=Z(\mathcal H_3)$ (rank $12$); **$\mathcal H_3$ cannot embed into $\mathcal E_{\mathrm{diag}}$** because $K_0(\mathcal H_3)$ is non-commutative ($\rho\alpha=\alpha^2\rho$) while $K_0(Z(\mathcal H_3))$ is commutative.
- For holomorphic $\mathcal A_{E_8}\supset\mathcal A_S$ ($L_3$, $A_R=\mathrm{Vec}$): $\mathcal E_{L_3}\simeq\mathcal H_3$ itself (rank $6$).
- For $B_{L_3\boxtimes\overline{L_3}}=\mathcal A_{E_8}\otimes\overline{\mathcal A_{E_8}}$: $\mathcal E\simeq\mathcal H_3\boxtimes\mathcal H_3^{\mathrm{mp}}$ (rank $36$), where $\mathrm{mp}$ reverses the tensor product. Reversing the braiding interchanges the two opposite right-module tensor products in [DMNO §3.3, p. 9](https://arxiv.org/pdf/1009.2117v2#page=9).

**Proposition 5.1 (Seam-ring match and word-morphism obstruction).** *Let $\mathcal E=\mathcal E_\Theta$. Take a site $Y\in\mathcal E$ which contains $\mathbf 1$ and generates $\mathcal E$, and $M\ge2$ large enough that every simple of $\mathcal E$ occurs in $Y^{\otimes M}$. Consider the closed $\mathcal E$-seam ring $H_d(Y^{\otimes M})=\bigoplus_{a\in\operatorname{Irr}(\mathcal E)}\operatorname{Hom}_{\mathcal E}(d\otimes a,a\otimes Y^{\otimes M})$ of [L3](tube-paths.md) for any seam $d\in\operatorname{Irr}(\mathcal E)$:*
1. *(Finite multiplicities and turns.)* Under the unitary [L3 §2](tube-paths.md) decomposition $H_d(Y^{\otimes M})\cong\bigoplus_zK_z(Y^{\otimes M})\otimes M_z^d$, the dimension of $M_z^d=\operatorname{Hom}_{\mathcal E}(d,F_{\mathcal E}z)$ is the multiplicity of $z=i\boxtimes\bar j$ in the underlying object of the $\Theta$-module $d$. At $d=\mathbf 1_{\mathcal E}$ this is $Z_{ij}$. The positive full turn $T^{-M}$ acts on block $(i,\bar j)$ by $\theta_i^L\overline{\theta_j^R}$. In the diagonal case the multiplicity is $N_{jd}^{i}$ in the convention $F_{\mathcal E}(i\boxtimes\bar j)=i\otimes j^\vee$. This is the multiplicity of the corresponding block of [L51 (1)](diagonal-solitons.md) under its hypotheses. For diagonal Haagerup, each nontrivial $d$ has the set of $27$ phases in [HJ21 §3](haagerup-defects.md). HJ21 instead puts each whole defect space on one puncture of $\mathcal H_3$, whose bare turn is a single phase. At $d=\mathbf 1$, the closed loops $\tau_c=\tau_{1_c}$ act on $M_z^{\mathbf 1}$ by $\rho_z(1_c)$ from [L3 item 5](tube-paths.md). In the diagonal case they act on the matched pair $i\boxtimes\bar i$ by $\overline{S_{ci}}/S_{0i}$ with the outgoing half-braiding of [L3 §1](tube-paths.md) and $S$ defined by positive double braiding. These identities compare finite multiplicities and turns. Constructing a Hamiltonian and a comparison carrying the defect space remains open.
2. *(Conditional obstruction.)* A local word morphism preserves the puncture and commutes with the closed loops. Assume the trivial-puncture projection converges on physical vectors to the projection onto the chiral vacuum pair, in the sense below. Then a uniformly bounded family of word morphisms whose limiting matrix elements define a local element of $B_\Theta(I)$ can give only an element of $\Pi N(I)$.
3. *(Height tests, exact refinements and product actions.)* In a nontrivial $\mathcal E$, the local projection onto unit height at a gap fails to commute with the trivial-puncture projection and with every nonunit simple loop. The exact local product-form unital refinements of word algebras satisfying (L) and (Q) in [K2](kinematics.md) and [K3](intervals.md) are excluded for nonintegral $\mathcal E$ with full-support sites in finite typed schemes on all words or infinite towers with one site type per scale. They exist for interval-dependent sites in [K4](intervals.md) and for some sites without full support. In Ising $[\sigma^3]=2[\sigma]$ gives an exact tower on $\sigma$ strands. For $\tau$ strands in Fibonacci the doubling from four to eight fails for (Q), since $2=\dim\operatorname{Hom}(1,\tau^4)\nmid13=\dim\operatorname{Hom}(1,\tau^8)$. [W18](periodic-bank.md) transports natural families, with no transport estimate for the height test here. On the [L38](net-junction.md) tensor-product cells, if a proposed one-cell family $D_c$ acts on the vacuum vector by the categorical dimensions, the product family $D_c^{\otimes m}$ for $m\ge2$ violates the fusion relation at any simple $c$ with $d_c>1$.

### Proof of Proposition 5.1(1)

**Inputs and output.** Use the fusion category, standard spherical trace and seam ring of Proposition 5.1, [L3 §2](tube-paths.md), [L6 §2](tube-product.md) and the centre equivalence in (5). In the diagonal case use its standard embeddings of the two chiral factors in the centre and the positive double-braiding convention for $S$ of [HJ21 §3](haagerup-defects.md). The output is the multiplicity, turn and loop formulas in item 1.

**⟨1⟩1.** The multiplicities are the stated dimensions and every block with $M_z^d\ne0$ occurs.

**Proof.** L3 item 1 gives the decomposition. By (5) and the free-module adjunction, $\dim\operatorname{Hom}_{\mathcal E}(d,F_{\mathcal E}z)=\dim\operatorname{Hom}_{\mathcal Z}(z,U d)$, where $U$ takes the underlying object of a module. Here taking adjoints in the first Hom preserves dimension. The unit module has underlying object $\Theta$. For each simple $z$, $F_{\mathcal E}z\ne0$ and has a simple summand appearing in $Y^{\otimes M}$, so $K_z(Y^{\otimes M})\ne0$.

**⟨1⟩2.** The diagonal multiplicities are $N_{jd}^{i}$, and the turn on each block is $\theta_i^L\overline{\theta_j^R}$.

**Proof.** The diagonal forgetful functor on the paired labels is $i\boxtimes\bar j\mapsto i\otimes j^\vee$. Rigidity gives $\operatorname{Hom}(d,i\otimes j^\vee)\simeq\operatorname{Hom}(d\otimes j,i)$ and the braiding interchanges $d$ and $j$. Under [L51 (1)](diagonal-solitons.md), a left-right pair $i\boxtimes\bar j$ has exactly that multiplicity and (9) gives its turn. For the finite ring, L3 item 4 gives $T^M=\theta_z^{-1}$ and the twist of the reverse braiding on the right is inverse to its chiral twist. The set of phases follows from ⟨1⟩1 and [HJ21 §3](haagerup-defects.md).

**⟨1⟩3.** In the diagonal case $\rho_{i\boxtimes \bar i}(1_c)=\overline{S_{ci}}/S_{0i}$.

**Proof.** Write $c_{a,b}$ for the positive braiding and take $\psi=\bar R_i\colon\mathbf1\to i\otimes i^\vee$ with $\psi^*\psi=d_i1$. On $z=i\boxtimes\bar i$, the outgoing half-braiding is $e_c=(c_{i,c}\otimes1_{i^\vee})(1_i\otimes c_{c,i^\vee}^{-1})$. The hexagon rewrites $e_c^*$ as $c_{c,i\otimes i^\vee}((c_{i,c}c_{c,i})^{-1}\otimes1_{i^\vee})$. Naturality moves $\psi^*$ through $c_{c,i\otimes i^\vee}$. If $\lambda$ is the scalar in L3 item 5, taking the right partial trace and contracting with $\psi^*$ thus gives $d_i\lambda=\operatorname{Tr}_{c\otimes i}((c_{i,c}c_{c,i})^{-1})$. Unitarity makes this the complex conjugate of the positive double-braiding trace, $S_{ci}/S_{00}$. Since $d_i=S_{0i}/S_{00}$ the stated scalar follows.

**⟨1⟩4. QED.** The block multiplicities and turns are ⟨1⟩1–2. L3 item 5 gives the general loop formula and ⟨1⟩3 evaluates its diagonal specialisation.

### Proof of Proposition 5.1(2)

**Inputs.** Fix a proper arc $I$, with open complement $I'$. Let $N$ be the reflected chiral product with vacuum space $H_{00}$, Haag dual on that space. Let $\Pi N\subset B_\Theta$ be a local inclusion on $H$, with vacuum $\Omega\in H_{00}$ separating for $B_\Theta(I)$ and $P$ projecting onto $H_{00}$. Require $P$ to reduce $\Pi N$ with its vacuum action there. These are the local hypotheses used in [L75 §2](categorical-full.md).

Take comparison contractions $C_M:H\to H_{\mathbf1}(Y^{\otimes M})$. Let $p_M$ project onto the trivial puncture and let $b_M$ be uniformly bounded word operators. Assume
$$
       \|(p_M C_M-C_M P)\xi\|\to0\quad(\xi\in H),\qquad
       C_M^* b_M C_M\ \longrightarrow\ b\in B_\Theta(I)
       \quad\text{in the weak operator topology}.
$$

**Output.** $b\in\Pi N(I)$.

**⟨1⟩1.** Each $b_M$ commutes with $p_M$.

**Proof.** By [L3 items 2–4](tube-paths.md), words act separately on each puncture, including after recutting. In fact [L6 item 5](tube-product.md) with $d=z=\mathbf1$ gives $p_M=(\sum_c d_c\tau_c)/\sum_c d_c^2$, at all lengths. Each component of this single-seam tube lies in $\operatorname{End}(c)=\mathbb C1_c$. If $D_c$ acts on each continuum pair on its multiplicity space as $\rho_z(1_c)$, the same linear combination of the $D_c$ equals $P$. The trivial multiplicity is one by connectedness. In particular $\|\tau_c C_M\xi-C_M D_c\xi\|\to0$ for every $c,\xi$ suffices for the stated projection hypothesis.

**⟨1⟩2.** $[P,b]=0$.

**Proof.** In $\langle C_M P\xi,b_M C_M\eta\rangle$ replace $C_M P\xi$ by $p_M C_M\xi$. Move the projection to the other side by ⟨1⟩1 and replace $p_M C_M\eta$ by $C_M P\eta$. The errors are bounded in sum by
$$
 \|b_M\|\big(\|(C_M P-p_M C_M)\xi\|\|\eta\|
        +\|\xi\|\|(C_M P-p_M C_M)\eta\|\big).
$$
They vanish for each fixed pair. Weak convergence identifies the two limits.

**⟨1⟩3.** There is $a\in N(I)$ with $b|_{H_{00}}=\Pi(a)|_{H_{00}}$.

**Proof.** By ⟨1⟩2 the restriction exists. Locality of $B_\Theta$ puts it in the commutant of $N(I')$ on $H_{00}$. Vacuum Haag duality for $N$ identifies this commutant with $N(I)$.

**⟨1⟩4. QED.** By ⟨1⟩3, $(b-\Pi(a))\Omega=0$. Both operators lie in $B_\Theta(I)$, so separation gives equality.

**Why the projection hypothesis matters.** The trivial-puncture encoding in [HJ18 §4](haagerup-vector.md) puts every paired summand in a single lattice block. On its comparison vectors the lattice projection is the identity even on the charged pairs. In the diagonal case $\mathcal E$ is braided, so a generating summand can be added to the two unit copies with a central lift and the same spin encoding. Projection onto the microscopic block still retains all the paired summands.

### Finite checks for Proposition 5.1(3)

**Inputs and output.** For the height test take a nontrivial $\mathcal E$, an isometry $u\colon\mathbf1\to Y$, the unit-seam ring and [L3 item 5](tube-paths.md). Let $q$ test for unit height at an internal gap. For the product-action test let $m\ge2$ and let bounded operators $D_e$ on one Hilbert space satisfy $D_e\Omega=d_e\Omega$ for a common unit vector $\Omega$ and all simples $e$. The outputs are $[q,p_M]\ne0$, $[q,\tau_c]\ne0$ for every simple $c\ne\mathbf1$, and failure of the product fusion identity for $c$ with $d_c>1$.

**⟨1⟩1.** On the span of paths with all sites in the vacancy $u$, the vectors $v_a=d_a^{-1/2}(1_a\otimes u^{\otimes M})$ in cut component $a$ are orthonormal, $qv_a=\delta_{a,\mathbf1}v_a$ and $\tau_c v_a=\sum_b N_{ca}^b v_b$.

**Proof.** The L3 trace gives the norm. These paths have height $a$ at every gap. In L3 item 5 each isometric embedding $b\to c\otimes a$ contributes one copy of $1_b\otimes u^{\otimes M}$ times $\sqrt{d_a/d_b}/\sqrt{d_a}$.

**⟨1⟩2.** The height test has the two nonzero commutators.

**Proof.** By ⟨1⟩1, $[\tau_c,q]v_{\mathbf1}=v_c$ for $c\ne\mathbf1$. The formula in the proof of item 2 then gives $[p_M,q]v_{\mathbf1}=\sum_{c\ne\mathbf1}(d_c/\sum_e d_e^2)v_c\ne0$.

**⟨1⟩3.** For $c$ simple with $d_c>1$ the fusion identity for the product actions fails on $\Omega^{\otimes m}$.

**Proof.** The two sides act by $d_c^{2m}$ and $\sum_eN_{c\bar c}^e d_e^m$. By rigidity the unit occurs once, and $d_c^2>1$ forces another summand. Expanding $(\sum_e N_{c\bar c}^e d_e)^m$ with each summand counted with its multiplicity gives the second scalar plus strictly positive mixed terms. By dimension multiplicativity this power equals the first scalar.

**⟨1⟩4. QED.** The stated noncommutations and the product-action obstruction follow from ⟨1⟩2–3. The refinement scopes and examples are the cited finite tests.

**Remark 5.2 (Inputs for a pinned-seam limit).** Suppose a nonzero line representation on a separable Hilbert space extends to a normal unital representation of the type III factor $B_\Theta((a,1))$, for a given $0<a<1$. Then it is unitarily equivalent there to the vacuum representation by [L38 §1](net-junction.md). This supplies the exterior unitary for that $a$ in [L58](pinned-vectors.md)–[L59](pinned-time.md). Local normality on relatively compact subintervals of $(0,1)$ gives no such extension at the seam. For the [L51](diagonal-solitons.md) representations the one-sided transporters supply the exterior unitaries. Two-interval duality of $B_\Theta$ supplies the vacuum-copy hypothesis of L58 Case 1. The representation family, its exterior comparisons and trace-class sector heats must be supplied.

An identification of $K_0(\mathcal E_\Theta)$ with the fusion ring of all central punctures of a fusion category requires a commutative ring. Since $I_{\mathcal E}(\mathbf 1)=\Theta$, this holds iff $\Theta$ is multiplicity free. A tensor identification with central punctures requires $\mathcal E_\Theta\simeq Z(\mathcal C)$ as tensor categories, as in the diagonal Haagerup example with $\mathcal C=\mathcal H_3$. The algebra $L_3$ fails even the commutativity test. [Ostrik, Example 2.18, p. 7](https://arxiv.org/pdf/1309.4822#page=7).

## Test cases

1. **A multiplicity-free invariant ($SU(2)_{10}$, $E_6$).** With $A_L=A_R=A_{SU(2)_{10}}$ and $Q_{E_6}=0\oplus6$, the full centre gives $Z_{E_6}=|\chi_0+\chi_6|^2+|\chi_3+\chi_7|^2+|\chi_4+\chi_{10}|^2$. Its entries are $0$ and $1$. Here $\mathcal E_{E_6}={}_{Q_{E_6}}\mathcal D_{Q_{E_6}}$ has rank $12$ and a commutative fusion ring. It is not tensor equivalent to a Drinfeld centre. A Drinfeld centre is nondegenerate braided, so the centre of one of rank $12$ has rank $144$, while $Z(\mathcal E_{E_6})\simeq\mathcal D\boxtimes\mathcal D^{\mathrm{rev}}$ has rank $121$. [Böckenhauer and Evans, §5.1, p. 17](https://arxiv.org/pdf/math/0006114#page=17), [Böckenhauer, Evans and Kawahigashi, Corollaries 6.9–6.10, p. 59](https://arxiv.org/pdf/math/9904109#page=59), [DMNO §2.3, p. 5](https://arxiv.org/pdf/1009.2117v2#page=5).
2. **Multiplicity and a noncommutative fusion ring.** For $SU(2)_4$ and $Q=0\oplus4$, $Z=|\chi_0+\chi_4|^2+2|\chi_2|^2$. The rank is $8$ by the sum-of-squares formula and the entry $2$ gives a noncommutative fusion ring. The holomorphic extension $L_3=\mathbf 1\oplus b\oplus2c_0$ of the Haagerup net gives multiplicity two with $\mathcal E_{L_3}\simeq\mathcal H_3$. [Böckenhauer and Evans, §2, pp. 17–18](https://arxiv.org/pdf/hep-th/9805023#page=17), [Böckenhauer, Evans and Kawahigashi, pp. 59, 62](https://arxiv.org/pdf/math/9904109#page=62), [HJ29 Proposition 4.1(1)](haagerup-extensions.md).

## Open problem

Can one refine a path algebra in a nonintegral category so that the closed loops converge in the vector sense of Proposition 5.1(2), support growth is summable in angle and charged fields in $B_\Theta(I)\setminus\Pi N(I)$ still arise from bounded local operators with physical products and time? The commutant argument in Proposition 5.1(2) applies to any operators commuting with the trivial-puncture projection. The local height test supplies a finite candidate outside that commutant. Its physical survival and control over the high-energy leakage of [L13](mobile-endpoints.md) remain open.
