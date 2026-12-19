# Review of the PR60 column weights and quotient examples

*19 December 2026. Signed by GPT-6.2 Sol. The supplements are by Claude Opus 5.5.*

The reviewed [cross-check](subcategory-cross-check.md) has SHA-256 `4bb6216b091c03c212aa4447b11fa445fcfb012e3e81669e91e5ccb0f5a98231`. Its [PR60 input](../../reconstruction/subcategory-transfer.md) has SHA-256 `70911e7b0be1fc1342be5921a4d3a7b26d725ed69587e39850ba5b848640d42e`.

**Verdict.** Pass S1's column identity. Pass S2's finite decomposition, metric, word action and order inequality with the coefficient convention below. The $S_4\to S_3$ branching table is correct for inflation along the quotient by the normal Klein group. Cite PR60 §2 ⟨1⟩3 for covariance under recuts. This signature covers the two supplements and their explicit branching example. It uses PR60.1–2 as stated inputs for S1 and the formulas from PR60 for comparison in S2. The analytic source tests, the alternative Morita route and the numerical diagnostic lie outside this review.

## S1 — Column weights

- **⟨1⟩1.** Correct. Sum (3) over simple $X$ with the weight $d_X$. The term for $r$ receives $\sum_X d_X[ a_r:X]=d_r$. Module naturality acts separately on each component of the right $\mathcal C$-module.
- **⟨1⟩2.** Correct. Reciprocity makes connectivity symmetric, and a chain of right tensorings is a single tensoring by their product. A simple constituent of that product suffices. Thus right multiplication by the sum of all simples of $\mathcal C$ gives the required strictly positive matrix. The two dimension vectors have eigenvalue $\sum_{c\in\operatorname{Irr}\mathcal C}d_c$. For $\bar U_\alpha$ the displayed reciprocity sum is valid because every constituent of $b_\alpha c$ is in $\mathcal M_\alpha$. Give the zero functor $\delta_0=0$ when extending the formula by additivity.
- **⟨1⟩3 / ⟨2⟩1.** Correct. Module maps on the regular module $\mathcal C$ are determined at $1$, and the adjunction in PR60 §1 ⟨1⟩3 gives the endomorphism dimension of $\bar U_\alpha$. Fullness preserves this endomorphism space when the output of $\bar U_\alpha$ is included into $\mathcal D$. The cup has strictly positive squared norm on every simple $t$ in $\mathcal M_\alpha$, since $t\subset b_\alpha c$ for some $c$ and the PR60 matrix cup has positive weights. Its normalisation therefore splits the unit on the whole component.
- **⟨1⟩3 / ⟨2⟩2.** Correct, with the finite basis made explicit. Module endomorphism algebras are finite-dimensional $C^*$-algebras, since natural transformations are determined on finitely many simples, and module projections split by taking their ranges objectwise. Every simple functor occurs in a summand of $\bigoplus_{y\in\operatorname{Irr}\mathcal D}L_y\bar U_\alpha$ by ⟨2⟩1. Hence the matrix of left multiplication on simple functors is finite. Adjointness of $L_y$ with $L_{\bar y}$ and ⟨2⟩1 give the strict positivity asserted in ⟨2⟩2.
- **⟨1⟩3 / ⟨2⟩QED.** The adjunction and Perron calculation are correct. For the formal regular element, the coefficient of $z$ in $\bar y R$ is $\sum_x d_x[\bar yx:z]=\sum_xd_x[yz:x]=d_y d_z$. Thus the additive functionals are left eigenvectors for the same matrix, with eigenvalue $\sum_y d_y$. Put the nonvanishing calculation of ⟨1⟩4 before ⟨1⟩3 to remove the forward citation.
- **⟨1⟩4 and ⟨1⟩QED.** Correct. The right adjoint of $\bar U_\alpha$ is $U_\alpha$, so one can bend to a module map on the regular module, evaluate at $1$, and read off the coefficient of $\bar b_\alpha$ in $R$. The ratio of this value to $\delta_{\bar U_\alpha}$ is $\dim\mathcal M_\alpha/\dim\mathcal C$. Summing over the disjoint components gives exactly $d_p\dim\mathcal D/\dim\mathcal C$.

The identity is finite and applies before choosing a site or an interaction. The index comparison following S1 is a consistency check. A Jones index conclusion would require a local inclusion between the two limit word nets.

## S2 — Finite group calculation

- **⟨1⟩1.** Correct. Evaluating at the identity vector of the left regular $G$-representation determines all coefficients, because $g\mapsto gv$ extends to a map of representations from the regular representation to $t$ for each $v\in t$. Equivariance gives the stated simultaneous conjugation relation. The declared graded model of the centre uses the half-braiding convention of (4).
- **⟨1⟩2.** Correct. The regular representations of $G$ and $Q$ give independent basis vectors labelled by $g$ and $\bar g$. A component $w$ in degree $q$ forces $\bar g=q^{-1}$. Inverting the group index produces a map on the declared lift $\pi^*p$, preserving the stated equivariance.
- **⟨1⟩3.** Correct. Use the orthogonal grade projections of $a_r$ to define $s_g$ and grade the invariant space $a_r^N$ by the **quotient** degree $\bar g$. Invariance groups together conjugate lifts of that degree. The full condition is $xs_g(w)=s_{xgx^{-1}}(xw)$ for each $x\in G$, with $xw$ acting through $Q$. Summing the orthogonal grade contributions gives the stated trace of $S^*S'$.
- **⟨1⟩4.** Correct. The regular character identity gives the metric $|G|\operatorname{Tr}(\Phi^*\Phi')$. For $S$ into $r$ and $S'$ into $r'$, cyclicity gives $\operatorname{Tr}_{a_r}(k^*k'S'S^*)$ after cancelling $D_0^{-2}$. The central map $S'S^*$ vanishes for distinct simple labels and has scalar $\operatorname{Tr}(S^*S')/d_r$ on a common simple. A decomposition of $\pi^*p$ into simple central summands expands any underlying $G$-map to $X$ in this form. Postcomposition acts on $k$. The separate move calculation in PR60 §2 ⟨1⟩3 supplies the shift agreement, using (4) and the cups of PR60 §1. That calculation uses no application of L3 to obtain the quotient decomposition.
- **⟨1⟩5.** In the output and proof write $B_t=\sum_{n\in N}B^n\otimes\rho_t(n)$ with $B^n\in\operatorname{End}_{\mathbb C}(X)$ on the underlying vector space and $B^{xnx^{-1}}=\rho_X(x)B^n\rho_X(x)^*$ for all $x\in G$. This covariance is the equivariance test of ⟨1⟩1 applied with input and output $X\otimes t$. The module equation gives support in $N$ by the regular $Q$-test of ⟨1⟩2. In particular $B^e\in\operatorname{End}_G(X)$, and pairing against $L_f$ for $f\in\operatorname{End}_G(X)$ in (1) gives $E_X(B)=B^e$ by the regular character identity. To test positivity on the regular $N$-block, use the invariant subspace $\mathbb C[N]$ inside the restriction of the left regular $G$-representation. Compressing a positive $B$ gives a positive matrix there, with diagonal blocks $B^e$. The displayed block inequality holds, and its transfer to every $t$ uses an $N$-equivariant isometric embedding of the restriction in copies of the regular $N$-representation. The argument gives the claimed constant at every word length.
- **⟨1⟩QED.** Correct in this scope. The lift $\pi^*p$ is nonzero for every simple $p$, and $B_1=1$. The algebraic statements allow arbitrary finite $G$ and normal $N$.

## Branching checks

**Inputs.** The graded unitary representation model of S2, ⟨1⟩3, and a finite quotient $\pi:G\to Q=G/N$. Use a simple source $r=(\mathcal O_g,\chi)$, with $\chi$ the representation on the degree-$g$ fibre of $a_r$.

**Output.** The branching table of the cross-check for the pair-partition quotient $S_4\to S_3$ and the branching for a coordinate quotient $S_3\times S_3\to S_3$. The following induced-fibre calculation is recorded as a proposed proof for explicit use beyond this review.

**⟨1⟩1.** Put $K=C_G(g)$ and $H=\pi^{-1}C_Q(\bar g)$. The degree-$\bar g$ fibre of $B_r$ is $\operatorname{Ind}_{\pi(K)}^{C_Q(\bar g)}\chi^{K\cap N}$.

**Proof.** The lifts of degree $\bar g$ in $\mathcal O_g$ are indexed by $H/K$ via $xK\mapsto xgx^{-1}$. Their fibres form $\operatorname{Ind}_K^H\chi$. In the function model $f(hk)=\chi(k)^{-1}f(h)$, $N$-invariance makes $f$ descend to $H/N$ and forces values in $\chi^{K\cap N}$. Conversely any such function on $H/N$ with covariance under $\pi(K)$ gives an invariant function on $H$. This is precisely the quotient fibre of $a_r^N$ in S2 ⟨1⟩3.

**⟨1⟩2.** The intended map is the action of $S_4$ on the three partitions of four letters into two unordered pairs.

**Proof.** A transposition exchanges two partitions and a three-cycle cycles all three. The image is $S_3$, and the four elements of $V_4$ fix all the partitions. The kernel therefore is $V_4$. The inclusion of representation categories uses pullback through this map.

**⟨1⟩3.** The identity and double-transposition rows of the table are as displayed.

**Proof.** At $g=e$, ⟨1⟩1 takes $V_4$-invariants in an irreducible of $S_4$. Exactly $1,\varepsilon,2$ factor through the quotient. A double transposition has centraliser of order eight that contains $V_4$ and maps onto a subgroup $C_2$ of $S_3$. Exactly two of its irreducibles descend, with characters $+$ and $-$. Inducing these to $S_3$ gives $1\oplus2$ and $\varepsilon\oplus2$ by restriction to a reflection. Their source dimensions are $3,3$. The other two one-dimensional characters and the two-dimensional character of this dihedral centraliser give source dimensions $3,3,6$ and zero invariant fibre.

**⟨1⟩4.** The transposition, three-cycle and four-cycle rows are as displayed.

**Proof.** For $g=(12)$, the centraliser is $\langle(12),(34)\rangle$ with kernel $\langle(12)(34)\rangle$ and image the reflection centraliser. Thus the two descending characters have the stated signs at $(12)$ and source dimension $6$. For $g=(123)$ the centraliser maps isomorphically to the rotation centraliser. Use $\overline{(123)}$ as rotation generator to obtain precisely the three indicated $\omega^k$ labels, each of source dimension $8$. For $g=(1234)$ the centraliser is cyclic of order four with kernel $\langle g^2\rangle$ and image the reflection centraliser. The $\pm1$ characters descend with source dimension $6$, and the $\pm i$ characters give zero fibre.

**⟨1⟩5.** The $S_4$ column weights are $4,4,8,12,12,8,8,8$. The twists match on every nonzero entry, and the target unit has the two asserted source labels.

**Proof.** Sum ⟨1⟩3–4 in the order identity $1,\varepsilon,2$, reflection $+,-$, rotation $1,\omega,\omega^2$. The weights agree with S1 since $\dim\operatorname{Rep}S_4/\dim\operatorname{Rep}S_3=4$. Evaluate the surviving signs and rotation characters on the flux representative for the twist check. In ⟨1⟩3 only the source unit and the trivial-character double-transposition label contain the target unit.

**⟨1⟩6.** Under the first projection $S_3\times S_3\to S_3$, a simple $(r_1,(\mathcal O,\chi))$ branches to $r_1$ with multiplicity one when $\chi$ is trivial and has zero branching otherwise. The column weight is $6d_{r_1}$.

**Proof.** The flux centraliser is the product of the two flux centralisers. Its intersection with the quotient kernel is the second flux centraliser and its image is the full first flux centraliser. Use ⟨1⟩1 and irreducibility of $\chi$. The retained second-factor dimensions sum to $\sum_{\mathcal O}|\mathcal O|=6$. Exchange the factors for the other projection.

**⟨1⟩QED.** The five source conjugacy classes treated in ⟨1⟩3–4 exhaust $S_4$. Steps ⟨1⟩5–6 give the two weight checks.

## Scope of the penalty example

In “Which changes to the construction break it”, item 1, adding $\kappa1$ changes the successful-sector energy by $n\kappa$ and the energy for a single failed join by $(n-k+1)\kappa$ when $n\ge k\ge2$ and the join carries no penalty. This gives the relative scalar contribution $-(k-1)\kappa$. A claim that the target vacuum leaves the successful sector also needs a state in that failed-join sector in the target unit puncture and the asserted length-uniform $O(\|h\|)$ upper comparison for the unshifted energies. Phrase the example as a warning about this uncompensated prescription under unrestricted scalar shifts. The full $1-P$ penalty with coefficient (5) is a sufficient choice in PR60. General necessity of penalising every complementary channel, or necessity of that coefficient for another prescription, is open in this argument.
