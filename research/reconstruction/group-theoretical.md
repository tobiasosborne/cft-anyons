# Direct reconstruction for group-theoretical fusion categories

*19 December 2026. PR69, by GPT-6. Proposed theorem.*

A finite group cover lets us use a fixed critical Ising interaction with a permutation action on its layers. Descent puts this interaction on the pointed category with the required associator. A local projection then changes the word chain to the desired Morita representative. The binary preparation estimate is proved on the finite even rings, so this construction requires no buffered crossing hypothesis.

## 1. The theorem

**Input.** Let $\mathcal E$ be a nontrivial unitary fusion category given by its ordered simples, fusion multiplicities, exact unitary associator matrices and unit constraints. Assume it is group-theoretical, meaning that its underlying fusion category is monoidally equivalent to a category of bimodules over a twisted subgroup algebra in $\mathrm{Vec}_G^\omega$. Set $N=\operatorname{FPdim}(\mathcal E)=\sum_i d_i^2$. The group in such a presentation has order $N>1$. [ENO, Definition 8.40 and Remark 8.41, pp. 39–40](https://arxiv.org/pdf/math/0203060#page=39)

**Output PR69.** The prescription below selects a generating site $Y\in\mathcal E$ containing the unit and a Hermitian density $h_{\mathcal E}\in\operatorname{End}(Y^{\otimes3})$. Its translates pass all four [PR1 tests](principle.md#2-a-criterion-for-any-unitary-input) on all sufficiently large even rings. For the prescribed $m=N^N$, the unit ground energy and scaled energy in every puncture $p$ are
$$
 e_n=-2m\csc\!\left(\frac{\pi}{2n}\right),\qquad
 D_{p,n}=n(S_{p,n}-e_n1),\qquad v=4\pi,
$$
where $S_{p,n}$ is the sum of translates of the same $h_{\mathcal E}$. The finite physical time generator in the comparison is $D_{p,n}/v$. The rule uses the finite categorical data and is effective for exactly encoded algebraic coordinates. It takes no Morita presentation, continuum Hamiltonian or target spectrum as input.

Every sequence of even sizes tending to infinity has a joint subsequence with the convergence of PR1. The positive-time heats converge in trace norm in the ordered comparisons, every puncture survives, and the actual word and regular height algebras survive with their inclusion, products and physical time. The resulting cylinder nets $A$ and $B$ share left and right central charges $m/2$. For the common representation $\pi_A$ on the closed vacuum, the inclusion $\pi_A A\subset B$ is irreducible on intervals and
$$
  [B(I):\pi_A A(I)]=N,\qquad \mu_A=N^2,\qquad \mu_B=1.
$$
The finite-statistical-dimension DHR category of $A$ on the cut line and the Minkowski patch is braided equivalent to $Z(\mathcal E)$, with the punctures exhausting the irreducible localised sectors. The oriented inclusion recovers $\mathcal E$ with its original tensor order. This proves [PR0](principle.md#6-the-direct-reconstruction-conjecture) for the stated class. The size threshold is existential. The site has dimension $|L|mr\le Nm2^m$, where $L$ is the selected subgroup and $r$ is the dimension of the multiplicity space below. The prescription allows repeated labels and can require a large finite search.

## 2. Finite prescription

1. Enumerate group tables of order $N$, subgroups $L\le G$, and normalised cochains $\omega:G^3\to\mu_N$ and $\psi:L^2\to\mu_{N|L|}$ with $\delta\omega=1$ and $\delta\psi=\omega|_L$. Here $\mu_s$ is the group of complex $s$th roots of unity and $\delta$ is as in [PR55 §1](twisted-descent.md#1-an-explicit-finite-cover). In $\mathcal C=\mathrm{Vec}_G^\omega$, with associator from $(gh)k$ to $g(hk)$, take $Q=\bigoplus_{g\in L}g$ with multiplication coefficient $\psi(g,h)^{-1}$. Divide the multiplication by $\sqrt{|L|}$ and multiply the unit by $\sqrt{|L|}$ to obtain the Q-system. In the $Q$–$Q$ corner $\mathcal E_0$ use the tensor product over $Q$. Select the first candidate and simple bijection with $\mathcal E$ for which the unitary tensorator equations hold. Choose the tensorator by successive coordinate minima as specified in the proof. Denote the resulting unitary monoidal equivalence by $F:\mathcal E_0\to\mathcal E$.
2. Use the cover $\pi:H\twoheadrightarrow G$ of [PR55.1](twisted-descent.md#1-an-explicit-finite-cover) with $\alpha=\omega$ and $u=1$, since $\omega$ already takes values in $\mu_N$. In that formula the kernel is $\mu_N^G/\mu_N$, with the denominator embedded as constant functions. The extension cocycle is the class of $x\mapsto\omega(x,g,h)$ at $(g,h)$. Take the lift with value one at $1_G$ to obtain $\beta$ as in PR55.1, so $\delta\beta=\pi^*\omega$ and $|H|=N^N$. Let $H$ act by left translation on the $m=|H|$ coordinate labels of the binary cube. Write $\mathcal S=\ell^2(\{\pm1\}^H)$ for its permutation representation. On two spin sites use
   $$
   h_{\rm spin}=-\sum_{c\in H}\left(Z_c\otimes Z_c+\tfrac12(X_c\otimes1+1\otimes X_c)\right),
   $$
   where $X_c$ flips bit $c$ and $Z_c$ reads its sign. Take $R=\mathbb C^r$ with trivial $H$ action, where $r$ is least such that $\mathcal S$ embeds equivariantly into $W=\ell^2(H)\otimes R$. Choose the isometry $U:\mathcal S\to W$ by successive coordinate minima among equivariant isometries and put $P_U=UU^*$. Use the invariant spin density on $W^2$
   $$
   (U\otimes U)h_{\rm spin}(U\otimes U)^*+(4m+1)(1-P_U)\otimes1.
   $$
   In the untwisted graded category $\mathrm{Vec}_H$, the site is $V_H=\bigoplus_{a\in H}a\otimes R$. On three consecutive cells apply the displayed matrix to the two interior heights and their outgoing copy indices, fixing the boundary heights and the first copy index. At incoming height $1_H$ this specifies each total-grade block. This is the word density $h_H$ of [PR52.2](group-transport.md#2-the-two-word-algebras).
3. Send this pair to $\mathcal C$ by the dominant unitary functor $J:\mathrm{Vec}_H\to\mathrm{Vec}_G^\omega$ with grading map $\pi$ and tensorator $\beta^{-1}$. For a unitary tensor functor $T$, write $T_3$ for the nested tensorator from three images to the image of the left-bracketed word. Set $V=J(V_H)$ and $h=J_3^*J(h_H)J_3$.
4. Take $b={}_QQ_1$ and $\bar b={}_1Q_Q$ in the two-object bimodule category of $1,Q$. Suppress balanced tensor symbols and coherent associators. Write $D=\bar b$, $W_0=Db\cong Q$ in $\mathcal C$, and let $i:1\to W_0$ be the normalised unit with $P=ii^*$. Set $Y_0=bVD\in\mathcal E_0$. With $i_3:V^3\to V(W_0V)^2$ inserting $i$ at both joins, use
   $$
    h_0=1_b\otimes(i_3 h i_3^*)\otimes1_D
        +(1+15\|h\|)(1_{bV}\otimes(1_{W_0}-P)\otimes1_{VD})\otimes1_{Y_0}.
   $$
   The last factor pads the two-cell penalty to the third cell. Finally take $Y=F(Y_0)$ and $h_{\mathcal E}=F_3^*F(h_0)F_3$.

## 3. Proof

**Inputs used.** The accepted [S2](../reviews/reconstruction/descent-cross-check.md#s2-a-unitary-two-object-2-category-supplies-the-pr14-context), with its [independent verdict](../reviews/reconstruction/descent-supplements.md#verdict), and the [two accepted repairs of S3](../reviews/reconstruction/descent-supplements.md), as pinned in their [independent review](../reviews/reconstruction/group-theoretical-check.md#reviewed-revisions). Use [PR44 §§1–3](annular-controls.md), [PR52 §§1–3](group-transport.md), [PR54 §§1–3](dominant-descent.md), [PR55 §§1–2](twisted-descent.md), [PR65 §3](free-preparation.md#3-passing-to-signed-permutations-and-the-word-chains) with its [review](../reviews/reconstruction/free-preparation.md), and [PR1 §§2–3](principle.md#2-a-criterion-for-any-unitary-input) with the orientation of [PR8 D5](inclusion.md#5-fixing-the-tensor-order).

**⟨1⟩1.** The finite search selects $Q$, $\mathcal C$, $\mathcal E_0$ and $F$ from the supplied data.

> **⟨2⟩1.** The root bounds and bimodule presentations in the prescription suffice.
>
> **Proof.** The repair of S3 ⟨1⟩1–3 gives the unitary corner in the indicated order, including $\psi^{-1}$ for the multiplication. The finite selection for S3 ⟨1⟩1–3 bounds the roots by $\mu_N$ and $\mu_{N|L|}$ and gives a nonempty equivalence problem for at least one candidate. Its equations are the unit and tensorator coherence equations on simple pairs and triples, with a unitary matrix on each pair multiplicity block.
>
> **⟨2⟩2.** Candidate presentation bases can be fixed using algebraic arithmetic.
>
> **Proof.** In the graded bases compute the finite $C^*$ algebra $\operatorname{End}_{Q-Q}(\bigoplus_{g\in G}QgQ)$ by the action intertwiner equations with ordered elimination. Simultaneously diagonalise the resulting Hermitian basis of its centre and order the matrix blocks by their joint eigenvalues. In a block of size $d$ take the first rational linear combination of the ordered Hermitian basis of the block with $d$ distinct block eigenvalues, ordering rational tuples by height and then lexicographically within each height. Such combinations exist by density and the openness of simple spectrum in a full Hermitian matrix algebra. Use the projection for the lowest eigenvalue as a simple representative. All eigenspaces and projections have algebraic coordinates. Split the balanced tensor product projections and orthonormalise the intertwiner bases by ordered elimination and Gram–Schmidt. These compute the associator matrices and units as in the finite selection for S3 ⟨1⟩2.
>
> **⟨2⟩3. QED.** Use the first feasible candidate and simple bijection in fixed finite orders. By the finite selection for S3 ⟨1⟩3–4 its solution set is compact and nonempty. Coordinatewise minima specify $F$ for exact real input. For algebraic input, real quantifier elimination decides feasibility and root isolation computes the minima. The fixed candidate bases come from ⟨2⟩2. [Basu, Theorem 2.27, p. 16](https://arxiv.org/pdf/1409.1534#page=16)

**⟨1⟩2.** $(V_H,h_H)$ satisfies the four PR1 tests with $v=4\pi$ and common subtraction $e_n$ on all sufficiently large even rings.

**Proof.** The left-regular coordinate action is faithful and the single-bit rates are all one. For each $1\le r\le 2^m$ the equivariance and isometry conditions on $U$ are closed real polynomial equations with rational coefficients on a bounded set. The set at $r=2^m$ contains the explicit embedding $u\mapsto m^{-1/2}\sum_a |a\rangle\otimes a^{-1}u$ of PR52.2 ⟨1⟩1. Use quantifier elimination and successive minima at the least feasible $r$. Now use PR52.2 and PR52.3 ⟨1⟩1–3 and ⟨1⟩5 for the graded site, the penalty, spectral control and the energy modes. For PR52.3 ⟨1⟩4, apply PR65.3 ⟨1⟩1–3 to the finite set of seams given by $H$, including its identity. This is the replacement for the crossing input on this even schedule. PR52.1 gives $e_n=-2m\csc(\pi/(2n))$ and the vacuum mode norms at speed $4\pi$.

**⟨1⟩3.** $(V,h)$ satisfies the same four tests on the same schedule with the same subtraction and speed.

**Proof.** PR55.1 gives the cover and cochain of the prescription. PR55.2 ⟨1⟩1 proves that the tensorator $\beta^{-1}$ gives the dominant unitary functor $J$. Apply PR54.2–3 to ⟨1⟩2. Its local effect estimate on arbitrary target words includes matrices mixing grades upstairs that have the same image. The vacuum line, shifts and mode outputs with their energy multipliers transport by PR54.2–3. The pointed site has $r|\ker\pi|$ copies of every grade by PR55.2.

**⟨1⟩4.** $(Y_0,h_0)$ satisfies the same four tests with the same subtraction and speed.

**Proof.** The repaired S3 supplies the rigid unitary $1,Q$ context with the standard two-sided traces. S2 supplies its crossings in the order of PR14 (7). For $b={}_QQ_1$ one has $Db\cong Q$ by the relative product on the regular modules. The join complement is the sum of the nonidentity grades in $L$, and it embeds in $V^2$ because $V$ contains the unit and every grade by ⟨1⟩3. Thus PR44.2 applies with size step $q=2$, $s_0=1$, $a=2$ and range $k=3$, giving the coefficient $1+(2a+2s_0+3k)\|h\|=1+15\|h\|$. PR44.1 gives generation and the unit summand. PR44.2 identifies the old modes and common subtraction on the sector with every join in $P$, and gives the failed joins a positive energy cost. Apply PR44.3 for all four tests, with the original speed and size schedule.

**⟨1⟩5.** The pair $(Y,h_{\mathcal E})$ meets the claimed size, spectral and locality conclusions and has the stated site dimension.

**Proof.** The equivalence $F$ of ⟨1⟩1 is a dominant unitary tensor functor between nontrivial unitary fusion categories. Apply PR54.2–3 to ⟨1⟩4. Range and translation symmetry follow from the common image density and the transported shifts. Standard dimensions multiply on composable words. By $Db\cong Q$, one has $d_b^2=d_Q=|L|$, and $d_V=Nr|\ker\pi|=mr$. Hence $d_Y=d_{Y_0}=|L|mr$. After selecting the equivalence and isometry, the site and density use finite tables, roots of unity, matrix operations and the finite norm in the join penalty. The crossings enter the verification in ⟨1⟩4.

**⟨1⟩6.** The two limiting nets, their sectors, the central charges and the oriented recovery have the stated scope.

**Proof.** Apply PR1 §2 to ⟨1⟩5 using the regular heights of the presented $\mathcal E$. This gives the common subsequences and the stated sector and index assertions with $\mathcal D=N$. The energy-damped vacuum mode outputs and their common speed are preserved in ⟨1⟩3–5. At the second harmonics PR52.1 ⟨1⟩3–4 and (2) give $\lim_n\|E_{\pm2,n}\Omega_n/v\|^2=(m/24)(2^3-2)=m/4$, with the limiting mass at energy $2v$. Thus the limit of the squared damped norm divided by $v^2$ is $e^{-4av}m/4$. Formula (7) of PR1 §3 gives $c_+=c_-=m/2$. PR8 D5 uses the prescribed exchange and right-module tensor order, so the inclusion recovers $\mathcal E$ in its given order.

**⟨1⟩7. QED.** Combine ⟨1⟩1–6. PR65 replaces the binary crossing input in the only use in ⟨1⟩2, and the later steps invoke PR54, PR44 and the original PR1 reconstruction theorems with their stated scope.

## 4. Scope and prior work

With $\operatorname{Rep}H$ and $\mathrm{Vec}_H$ for all nontrivial finite $H$ as the starting categories, dominant descent and Morita recutting reach exactly the nontrivial unitary group-theoretical categories. Fibonacci, half-$E_8$ and Haagerup require other sources for those transfers. PR0 for arbitrary unitary fusion categories remains open.

**Inputs for the reach assertion.** Use the [accepted S4](../reviews/reconstruction/descent-supplements.md#checks-on-the-submitted-steps) and PR69 above.

**⟨1⟩1.** Every category reached by the two transfers from those sources is group-theoretical.

**Proof.** S4 applies at every step and the transfer theorems require nontrivial targets.

**⟨1⟩2.** Every nontrivial unitary group-theoretical category is reached.

**Proof.** For the output of PR69 ⟨1⟩1, use the three steps in ⟨1⟩3–5 from the nontrivial untwisted $\mathrm{Vec}_H$. The passing starting chain is supplied by ⟨1⟩2.

**⟨1⟩3. QED.** Combine ⟨1⟩1–2. The reach assertion is up to unitary monoidal equivalence.

The finite-cover result in degree three goes back to Jones. Opolka proved the all-degree version with abelian kernel. Evans and Gannon cite both and record Ostrik's categorical descent from the untwisted cover. Their Theorem 3 realises twisted doubles as sectors of completely rational chiral conformal nets. Wang–Wen–Witten and Tachikawa give finite symmetry-extension constructions. PR69 uses a fixed local lattice Hamiltonian with control of the full target word algebras. [Evans–Gannon, Theorem 3, p. 20](https://arxiv.org/pdf/1804.11145#page=20) · [Evans–Gannon, Proposition 3 and Ostrik's argument, p. 36](https://arxiv.org/pdf/1804.11145#page=36) · [Wang–Wen–Witten, §5.1](https://arxiv.org/pdf/1705.06728#page=57) · [Tachikawa, §2.7](https://arxiv.org/pdf/1712.09542#page=16)

**Review provenance.** The Opus review of the S3 repairs at SHA-256 `7062aea1f9acea3070aa1dfa98bf5111ad3142798de0b286f66ded1a459dff06` retains the binary crossing hypothesis for its own verdict. The [PR65 review](../reviews/reconstruction/free-preparation.md) checks its removal at the PR65 study hash `24123b449e2fdf3c7f91b83cec9a48f320a18dce8cc56901ac39c16e50f6592e`. I checked the join parameters and isometry selection of Opus T1 and both implications of Opus T2 independently at the former hash. The proofs above also specify the candidate bases. Signed **GPT-6** (`sol_morita_scope`), 19 December 2026.
