# When does a chiral realisation of the centre suffice?

*16 December 2026. L49, by GPT-6.3 Astra. [Conditional review by Opus 5.5](reviews/chiral-realisation.md).*

**Question.** Suppose a unitary fusion category has a matching chiral conformal net. How much more is needed to put **all** its sectors on local rings, take an operator-algebraic renormalisation limit and identify the interval algebras?

**Result under the inputs below.** For the existence version below, the extra analytic condition is trace-class heat in each sector. One prescription works across this class. It includes a choice of a finite site from the category itself. The choice of chiral net is independent additional data.

## 1. Statement

Let $\mathcal C$ be a unitary fusion category. Give a nontrivial, irreducible, completely rational chiral conformal net $\mathcal A$ on a separable vacuum space and a unitary braided identification
$$
                 Z(\mathcal C)\simeq\mathrm{DHR}(\mathcal A)
$$
in the convention matching positive rotations with the twist. For all simple $X$ write $\pi_X$ for the assigned irreducible sector on $H_X$, and $D_X\ge0$ for its conformal Hamiltonian. Assume
$$
                 \operatorname{Tr}_{H_X} e^{-tD_X}<\infty\qquad(t>0)
$$
and use the usual simple vacuum at zero. Positive-energy covariance of every sector is automatic, by [Kawahigashi, Longo and Müger, Corollary 40, p. 27](https://arxiv.org/pdf/math/9903104v2#page=27). The heat assumption is not known for completely rational nets in general. [Carpi and Hillier, p. 24](https://arxiv.org/pdf/1509.02509#page=24) record it as a conjecture. The rotations have scalar full turns $\theta_X$. These phases have finite order in the application below. One may include rational lifts $t_X$ with $\theta_X=e^{2\pi i t_X}$ among the inputs, with $t_0=0$.

Use the fixed site $Y=FD$ of [L48](universal-site.md), or **any** site satisfying (1) of [L26](central-blocks.md) with its chosen block convention. For a common increasing schedule $N=n_k R_k$, $n_k=2^{k+2}$, there are local Hermitian interactions on the actual rings
$$
       \mathcal K_{X,k}=
          \operatorname{Hom}_{\mathcal C}(F(X^\vee),Y^{\otimes m_N N}) .
$$
Each Hamiltonian is the cyclic sum of a single term on two consecutive blocks of $m_N=O(\log N)$ sites, with polynomial norm bound in $N$. The same term acts at **every** puncture. There are local injective unital $*$-homomorphisms of the full annular algebras of natural families between successive sizes. A proper window of coarse groups maps into the corresponding child groups, with any initial rounding to whole groups costing at most $1/n_k$ at each end.

In each sector take the GNS limit from the states of [L25 §1](net-gns.md), in the vacuum using the actual finite ground rays. There are isometries $J_X$ of $H_X$ into these GNS spaces and comparison isometries $V_{X,k}$ of the finite rings, as in L25 §3, such that the heat of the Hamiltonian $H_{X,k}$ at the observation size satisfies
$$
              V_{X,k}e^{-tH_{X,k}}V_{X,k}^*\longrightarrow J_X e^{-t D_X}J_X^*
$$
in trace norm.
On its support the real times and the sampled **bare block rotations** tend strongly to the conformal actions. With $J=\bigoplus_X J_X$ and $\mathcal M(I)$ the weakly closed local algebra of the inductive limit in these representations,
$$
 J^*\mathcal M(I)J
  =J^*(\mathcal M(I)\cap\{JJ^*\}')J
  =\left\{\bigoplus_X\pi_X(a):a\in\mathcal A(I)\right\}.               \tag{1}
$$
This is one interval observable acting in all sectors. Equation (1) supplies reducing representatives on which products agree. An arbitrary product of nonreducing lifts must be compressed **after** multiplication.

## 2. Why a computable presentation is optional for existence

The net supplies the hypotheses of [L16 §1](net-matrices.md) by complete rationality, covariance, Haag duality and the heat assumption. There are finitely many sectors. In each, finite-rank energy cutoffs exhaust the representation, by compactness of positive-time heat. In each rational arc the diagonal representation is normal, faithful and separable. The unit ball of a von Neumann algebra on a separable space is separable for the strong-star topology. It is a subset of the unit ball of all bounded operators, which is metrisable by a dense sequence of vectors and both actions and is separable. Choose any countable dense list.

Use the **existence** argument in [L22 §2](net-factors.md) on these lists. At each finite stage choose the translated matrix subfactors, test representatives, and the unital maps $\beta_k$ satisfying the two strict tests there. Those choices require only the split inclusions, strong additivity, simultaneous normality on each arc and the rotation law. Choose sufficiently accurate approximants inside the split factors. There is no need to run L22 §1 or to recognise a correct choice from finite observations. Summability of the second test, contractivity and exhaustion give the strong-star representations of the matrix limit exactly as in L22 §3. The first test gives the lower inclusion on any smaller arc and inner continuity gives all of it.

In [L23](net-purification.md) use the actual square roots of the finite positive Gram matrices. This gives exact purifications without even the algebraic approximation error, and the delocalised flag gives the exact cyclic shift rule. The complementary energy of L23 §3 excludes the unused spin space in heat trace. Use [L15](sparse-sweep.md) with $N$ strictly above every program norm, and [L14](mobile-sweep.md) with the common central selector. These require the ordinary multiplicity growth and generating probe given by L48. The trace and rotation assertions on labels follow from [L17](net-annulus.md). In particular the rotation acts eventually as $e^{2\pi i h/N}$ on a fixed label of energy $h$, including the phase from the actual puncture.

The full **central** multiplicity growth supplies the detail inclusions of [L24](net-carriers.md). Enlarging $R_k$ to meet these inequalities is allowed in L15. The compression of each embedded old family then factors through the corresponding matrix maps by L24 (4)–(5). This gives compatible states and (1) by L25. No algorithm was used in this argument. Conversely, if the local lists and joint spectral data of L22 are computable and the categorical tables and identifications are supplied in algebraic unitary bases, the strict searches, polar choices and finite unitary completions give a finite prescription at each requested index. [L19](net-resolvents.md) and [L20](net-algebraic.md) address one source of such lists. They are unnecessary for the existence assertion.

## 3. What the category specifies

The chosen identification sends each outgoing label to an actual sector on its own Hilbert space. Thus the representation category of the recovered net, with its given identifications, has the required fusion and braiding. The lattice selector uses the central morphism condition and the twists. It cannot certify by itself that a supplied permutation preserving the twists and fusion rules also preserves the braiding.

The same chiral target works on any Morita-equivalent unitary fusion category after transporting the centre identification and choosing that category's site by L48. This uses [Etingof, Nikshych and Ostrik, Theorem 3.1, p. 9](https://arxiv.org/pdf/0809.3031#page=9), [Reutter, Theorem 5, p. 2](https://arxiv.org/pdf/1906.09710#page=2) and the twist convention of [L30 §2](net-labelling.md). Tensor products of supplied targets also work. The product heat trace factors, the simple sectors are the outer tensor products by [Kawahigashi, Longo and Müger, Lemma 27, p. 22](https://arxiv.org/pdf/math/9903104v2#page=22) and the centre of a Deligne product is the product of the centres. For the latter, the external half-braidings give a fully faithful functor by resolution of the two variables. The squared global-dimension formula for the centre gives equality of dimensions, hence essential surjectivity.

**Scope.** The conclusion is a chiral inverse construction. It assumes a matching net. It imposes neither a right mover nor equality of the two chiral central charges. It uses size-dependent couplings, growing interaction range in slots and sparse sizes. For this tower the observed Hamiltonian changes with the scale. The embedded older heat as an element of the inductive algebra vanishes on the physical space in the limit, as in L25 §4. The comparison isometries in the GNS spaces are not local refinement maps of vectors.
