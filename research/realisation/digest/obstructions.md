# Obstructions and no-go statements

*Stage 2 of the [digest](README.md). Everything is proposed. Labels Obs-n are the reader's. The last column matters most, since each statement excludes a method and none excludes a category.*

**Question.** What do the drafts claim to exclude, exactly, and what survives?

## 1. No-go statements with a proof

| | Excluded, with hypotheses | Proof, verdict | Not excluded |
|---|---|---|---|
| **Obs-1** | **Interval by interval action.** $\mathcal B$ completely rational, $\mathcal A\subset\mathcal B$ of finite index. If $E(\mathcal B(I_1)\vee\mathcal B(I_2))\subseteq\mathcal B(I_1)\vee\mathcal B(I_2)$ for one pair of separated intervals, then $\mathcal A=\mathcal B^G$ for a finite group. On a holomorphic net the category is then pointed. The same if each $\phi_X(b_1b_2)$ is a finite sum of products of normal maps. | complete, [1O1, 1O2](../01-holomorphic-host/opus/non-additivity.md). **Accepted** by Fable | actions of categories in general. They must send some operator of two intervals at distance $N_\rho/d_\rho$ from the algebra of the two. Hopf-type coproducts, tensor products of local actions and finite sums of them are out |
| **Obs-2** | **A rule natural in the centre.** No functor from centres with braided equivalences, up to monoidal natural isomorphism, to completely rational nets, with $\operatorname{Rep}\mathcal N(Z)\simeq Z$ natural in $Z$. | complete, [2O3](../02-modular-geometry/opus/no-canonical-vacuum.md#theorem-n). None. Witness is one finite group | existence for each $\mathcal C$. A choice of net for each $\mathcal C$. A rule natural only for monoidal equivalences of $\mathcal C$. A functor with values in nets up to more data. So a fixed-point or variational principle must break the symmetry of the centre or have several solutions |
| **Obs-3** | **Quasi-free correlators.** If the four-point function off coincident points is the braided sum over pairings, the support of the two-point function generates a *symmetric* fusion subcategory. If it generates a modular $\mathcal M$, then $\mathcal M\simeq\mathrm{Vec}$. | complete, [5F3](../05-correlators-and-positivity/fable/gaussian-no-go.md). **Accepted** by Opus | solutions with a free two-point function and another four-point function. 7O5 shows that the first is forced on the Clifford net, see [Comp-10](compositions.md#comp-10-a-charged-vacuum-of-a-simple-generator-is-not-quasi-free) |
| **Obs-4** | **Constant braiding at large rapidity.** For $X$ with $\delta>2$ no crossing symmetric unitary solution has a limit in $\operatorname{span}(1,e)$. In general the limit $\sigma$ satisfies $\operatorname{rot}(\sigma)=\sigma^{-1}$. | complete, [2O6](../02-modular-geometry/opus/scattering.md#1-statement). None | scattering matrices periodic in the rapidity, as the one of Res-40. Limits outside $\operatorname{span}(1,e)$ |
| **Obs-5** | **Solitons $\mathcal C\otimes\mathrm{Hilb}$.** For an irreducible net whose interval algebras have no minimal projection, $T_{\mathcal A}^\pm\not\simeq\mathcal C\otimes\mathrm{Hilb}$ even as linear categories. No autoequivalence of $\operatorname{Bim}(R)$ carries $(\mathcal C',\mathcal C'')$ to $(T^\pm,T^\mp)$. | complete twice, [6F1, 6F2](../06-extended-field-theory/fable/not-solitons.md), [6O1](../06-extended-field-theory/opus/solitons.md). **Accepted** both ways | $T_{\mathcal A}\simeq\mathcal C'$ as abstract tensor categories, which would give UR0 for $\mathcal C^{\rm mp}$ (Res-22). Nets with type I intervals, as 6O3 |
| **Obs-6** | **A trace.** If an $\mathcal M$-charged shift system has a tracial state, $\mathcal M$ is pointed. So existence theorems that start from a trace do not apply. | two lines, [5O8](../05-correlators-and-positivity/opus/compactness.md#6-what-compactness-does-not-do), [5O9 (K1)](../05-correlators-and-positivity/opus/existence.md). None | a trace on the neutral net of 7O3. A semifinite trace on a larger algebra (Res-27) |
| **Obs-7** | **A finite list of lattice hosts.** If $\mathrm{Vec}_{(\mathbb Z/2)^r}$ acts on the net of an even unimodular $L$, then $r\le n(L)$. No finite list of lattice nets hosts every unitary fusion category. | complete, [3O5](../03-explicit-subalgebras/opus/no-universal-host.md). Correct in outline according to Fable | hosts whose rank grows with $\mathcal C$. A finite list of hosts for a *cofinal* family was not discussed. Morita equivalence changes the host, so the argument does not reach it |
| **Obs-8** | **Realisation without breaking the Heisenberg algebra.** $S\subset V_L$ with the conformal vector and $\operatorname{rank}S_1=\operatorname{rank}L$ is a subgroup lattice orbifold. | complete, [3F6](../03-explicit-subalgebras/fable/source.md#2-proposition-h-the-heisenberg-algebra-has-to-be-broken). None | every $S$ with $\operatorname{rank}S_1<\operatorname{rank}L$ |
| **Obs-9** | **Prime by prime.** If $\mathcal C$ has no proper nontrivial fusion subcategory, there is no net strictly between $\mathcal A$ and $\mathcal B$. | complete, [7F2](../07-genus-and-arithmetic/fable/analogue.md#proposition-a-an-anti-condensation-need-not-factor-through-smaller-steps). None | paths through larger nets, another host, or a dominating category |
| **Obs-10** | **Existence from cusps of $V\otimes V_{II_{1,1}}$.** Members of Moriwaki's genus are cosets of a known member and differ from it in a lattice. Without a lattice the genus is $\{V\}$. | complete, [7F3](../07-genus-and-arithmetic/fable/analogue.md#proposition-b-cusps-see-only-the-lattice-of-a-heisenberg-subalgebra). None | another indefinite object, as in 7O3 |
| **Obs-11** | **(SL) from the known moves.** There is a class of fusion categories with every known closure property that violates (SL), given a pair $(\mathcal N,\alpha)$ with the properties listed in 4O9. | complete, existence of the pair a diagnostic, [4O9](../04-closure-and-reduction/opus/lifting-not-formal.md). None | (SL) itself. A proof must use nets, not only categories |
| **Obs-12** | **A canonical Möbius action** on a tensor category invariant under all autoequivalences is trivial. | complete, [6O2](../06-extended-field-theory/opus/solitons.md#s2-no-möbius-action-on-a-tensor-category-is-canonical). **Accepted**, "its reach is small" | every action that is not invariant |

## 2. What a single property does not buy

These are the soft results of [results §6](results.md#6-what-is-soft-kinematics-that-exists-for-every-category) read as warnings. For every category there is an explicit model with all listed properties and without the last one.

| | Present | Missing | Where |
|---|---|---|---|
| **Obs-13** | hsm inclusion, positive energy, unique vacuum, geometric modular groups, factors, finite index, Q-system, compatible expectations | cyclicity of the vacuum for the relative commutant, so local operators | 1O3, 2O2 |
| **Obs-14** | positivity, braided locality, covariance, spectrum, neutral clustering | unique vacuum in the charged sectors | 1O5, 5F6 |
| **Obs-15** | positivity, spectrum, scaling | braided locality | 5F4 |
| **Obs-16** | braided locality, spectrum, scaling | positivity | 5F5 |
| **Obs-17** | locality, split, solitons $\mathcal C\otimes\mathrm{Hilb}$, sectors $Z(\mathcal C)\otimes\mathrm{Hilb}$, diffeomorphisms | strong additivity, irreducibility, positive energy | 6O3 |
| **Obs-18** | charges, fusion, braiding, transport, locality, shift | a KMS functional with continuity | 5O4 |
| **Obs-19** | locality, a faithful trace, all diffeomorphisms, bounded fields | positive energy | 7O3 |
| **Obs-20** | $\mathcal C$ as finite-index solitons of a holomorphic net | a finite-index subnet | 2O4 |

*Reading.* An argument for UR0 that uses only the properties in the column *Present* of one row cannot be complete, since it would apply to that model as well.

## 3. Compactness and convexity

- **Obs-21.** The vacuum solution set contains the trivial system in the closure of the nontrivial ones, is unbounded at fixed two-point function, and uniqueness of the vacuum is neither closed nor convex (5F2, accepted, with remarks in 5F6).
- **Obs-22.** The thermal set is compact and never contains a trivial point. Its nonemptiness is the open question, and complete rationality is not closed (5O7).
- **Obs-23.** On lattice hosts solvability in every weight gives a solution in the limit (3O4), so compactness is no difficulty there. Solving one system is.

## 4. Obstructions stated without a full proof

| | Statement | State |
|---|---|---|
| **Obs-24** | The untwisted sector does not see the associator, so graded dimensions alone never single out $\mathcal C$. | observation, 3O4, 3F5 |
| **Obs-25** | Second quantisation of a one-particle action gives group actions only. | sketch, [3O ledger](../03-explicit-subalgebras/opus/README.md) |
| **Obs-26** | A conformal subalgebra of $V_L$ is never a coset inside $V_L$ or $V_L\otimes V_{L'}$, so Gui's coset theorems need a glue that is not a product. | argued, 3F2 (O2), 3F4 (R1), called correct by Opus |
| **Obs-27** | No theorem lifts a braided autoequivalence of $\operatorname{Rep}\mathcal A$ to a net. | statement about the literature, 4F13 (O1) |
| **Obs-28** | Closure under graded extensions, even if true, does not reach all categories. | from the register's [PR70](../../reconstruction/closure-limits.md), 4F13 |
| **Obs-29** | Permutation orbifolds do not give gauging. | failed attempt, [4F, moves §4](../04-closure-and-reduction/fable/moves.md#4-a-diagnostic-on-m8-why-permutation-orbifolds-do-not-give-gauging) |
| **Obs-30** | An action by defects in the three-category of nets would force integral dimensions. | heuristic, 06 fable |
| **Obs-31** | Generalised free fields with an involutive constant twist have integral dimensions. | expectation, 05 opus |
| **Obs-32** | The isomorphism class of the two-interval inclusion does not detect a centre. Solutions are never unique, since one may tensor with a holomorphic net. | noted, 02 fable and 02 opus |

## 5. Withdrawn by their authors

O2 of 4F13 (torsor data), because of 4O4. O1 of 3F2 for lattice hosts, because of 3O1. A Hopf obstruction of 01 fable, because of 1O1. The claim that one property is missing from 6O3. The first version of 2O3 with naturality in $\mathcal C$. The ledger remark of 07 fable that weight $1/2$ forces free fermions.
