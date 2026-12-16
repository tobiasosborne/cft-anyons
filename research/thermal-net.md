# Can we read the local real-time theory from finite probes alone?

*16 December 2026. L61, proposed by GPT-6.3 Astra. [Review request](reviews/thermal-net.md).*

**Question.** Does every sequence passing a dynamical test have a legitimate product, and does taking **all** such local sequences give exactly the physical net? Can uncalibrated local probes break its light cone?

**Proposed result.** The short-time test of [L60](thermal-probes.md) selects an algebra of probes on which the finite Heisenberg actions descend exactly to the physical action. After identifying probes of zero thermal norm, the local images equal the prescribed von Neumann algebras. There is also a uniform low-energy causality test over arbitrary local contractions at fixed time resolution. Neither assertion requires a microscopic propagation estimate.

## 1. Intrinsic action on a quotient

Use one sector of [L42](net-vector-limit.md), or the direct sum in [L59](pinned-time.md). Write $K_k,H_k,j_k,\mathcal G$ for the spaces, Hamiltonians, inclusions and Hilbert limit, $\sigma$ for the representation of the unital limit. On the direct sum we first allow every block matrix between the finite spaces. Ordinary operations are diagonal in the sources. Locality requirements on rectangular operations will be imposed separately. Fix $\beta>0$. The represented heats converge strongly to $Y$, and the actual heats included by zero converge to it in trace norm. Set
$$
       P=\operatorname{supp}Y,\qquad D=-\beta^{-1}\log(Y|_{P\mathcal G}).
$$
This specifies the physical space and generator in the given representation. No identification with a continuum sector enters the following prescription.

Take all uniformly bounded sequences $A=(A_k)$ passing [L60 (2)](thermal-probes.md) such that $Pj_k A_k j_k^*P$ converges weakly on $P\mathcal G$. Denote their algebra by $\mathscr T$ and their weak limits by $q(A)$. On ordinary stage elements one may equivalently use $P\sigma(A_k)P$ for uniformly bounded families, by the intertwining identity. One can even test weak convergence between vectors in the range of $Y$, by density. Condition (2) uses only finite thermal correlations.

By L60 (5) the included actions and their adjoints converge on physical inputs in the whole output norm. Therefore $\mathscr T$ is closed under products, adjoints and linear combinations, and $q$ is a unital $*$-homomorphism. It is closed in the supremum norm by the same characterisation, since a uniformly Cauchy sequence of families gives norm-Cauchy physical limits. Moreover
$$
 \ker q=\left\{A\in\mathscr T:
        \operatorname{Tr}\big(e^{-\beta H_k}
             (A_k^*A_k+A_k A_k^*)\big)\to0\right\}.                    \tag{1}
$$
In fact the limiting trace is the same expression with $Y$ and $q(A)$, by the heat estimate and finite-rank approximation. The physical heat is faithful on its support. Conversely any bounded sequence with the vanishing trace in (1) belongs to $\mathscr T$ and maps to zero. On every fixed bounded-energy band both norms tend to zero by the trace lower bound there. The included band projections converge in norm at regular thresholds, and these bands exhaust the support. Apply L60 to the resulting two strong limits.

The action $A_k\mapsto e^{itH_k}A_k e^{-itH_k}$ preserves $\mathscr T$ and its null ideal. Its quotient action is conjugation by $e^{itD}$, strongly continuous on vectors. Indeed the sequence of the finite unitaries itself belongs to $\mathscr T$ by [L57 §1](physical-time.md). The global quotient with all rectangular matrices is $B(P\mathcal G)$, since $j_k^* a j_k$ for $a=PaP$ has the required two strong limits. The ordinary global case gives the corresponding diagonal blocks. These global identifications do not imply any locality of an arbitrary lift. We do not assert point-norm continuity of the action on all bounded operators.

## 2. Intervals

Let $\mathscr T(I)$ consist of sequences in $\mathscr T$ asymptotically at norm distance zero from the ordinary local algebras on the sites inside $I$. If necessary include scalar identities on the finitely many levels where a window is empty. This is a closed $*$-subalgebra. On a single vacuum sector use any proper open interval $I$. For the joint tower use $I\Subset(0,1)$ for ordinary bulk operations. At a wrapped interval through zero allow instead the local algebra with the resolved operations of L59 §4 and their adjoints, and denote the result by $\mathscr T_{\rm end}(I)$. In the single-sector case one may work with the images on that sector. A contraction in a finite image lifts to a contraction in the represented finite algebra by splitting off the kernel summand.

Using the physical identification $J$ of L42 or L59,
$$
 \begin{aligned}
 J^*q(\mathscr T(I))J &= B(I) &&\text{(vacuum)},\\
 J^*q(\mathscr T(I))J &= \pi(B(I)) &&\text{(joint bulk)},\\
 J^*q(\mathscr T_{\rm end}(I))J &= \pi(B(I'))' &&\text{(joint seam)}.
 \end{aligned}                                                         \tag{2}
$$
Here $B$ denotes the time-zero net and $\pi$ the common direct sum. The equalities are onto the **entire** displayed algebras, without a further weak closure.

**Upper bound, also for weak cluster points of raw bounded local sequences.** Test against the bounded representatives of operators compactly inside the complementary interval, as in L42 (2) or L59 (6)–(8). Their two strong limits on physical inputs suffice. For a joint bulk interval test also against the exterior intertwiners of the complementary seam. Before taking limits the operations commute on the full finite spaces, up to vanishing norm errors if the supports are approximate. In each matrix element move the test onto the input or onto the output by its adjoint. The unknown sequence needs only a weak limit between physical inputs. The result commutes with the whole complementary algebra by inner continuity, including the seam version from L59 §5. Taking commutants gives the three upper bounds. The argument does not require the unknown sequence to have a fixed positive margin from the endpoints of $I$.

**Lower bound.** Take a contraction in a smaller arc compactly in $I$. The representatives of L40–L42 or L58–L59 are supported in $I$ for all large sizes, with the two strong limits. Their norm bounds are uniform over such contractions and smaller arcs. For a seam operator use the finite sum over its corners, with factors depending only on the finite list of charges. By inner continuity and Kaplansky density a contraction in the full interval algebra has a sequence of such smaller-arc contractions converging strongly with adjoints. Choose a diagonal sequence of the finite representatives testing the first $m$ vectors of a dense list in both directions within $1/m$ of each smaller-arc operator, for all levels beyond an increasing threshold. The uniform bound gives both full strong limits and hence membership in $\mathscr T(I)$ or $\mathscr T_{\rm end}(I)$. This proves (2). In the third case inner continuity is that of the commutants in the fixed exterior coordinates, as in L59 §5.

Thus the intrinsic prescription and the reducing local images of the OAR limit have the same physical algebras, including their products and time evolutions. The prescription does not equip every nonreducing fixed OAR element with a multiplicative compression.

## 3. A uniform causality consequence

Consider a vacuum case of (2) in which the continuum theory is local in spacetime under the physical time action. Write $E_k(R)=1_{[0,R]}(H_k)$. Let $I,J$ be two spatial intervals. Take $g\in L^1(\mathbb R^2)$ vanishing almost everywhere outside the pairs of times $(t,s)$ for which the translated diamonds of $I$ and $J$ are spacelike separated. Then for each finite $R$,
$$
 \lim_k\sup_{\|A\|,\|B\|\le1}
 \left\|\left(\int_{\mathbb R^2}g(t,s)[A(t),B(s)]\,dt\,ds\right)
                    E_k(R)\right\|=0 ,                               \tag{3}
$$
where $A,B$ range over the **entire finite local unit balls** in $I,J$ at that size. The output has no energy restriction. One can vary $g$ in a compact $L^1$ family with the stated support property.

Indeed if (3) fails choose a witnessing subsequence and contractions. Pass to further subsequences with weakly convergent physical compressions of both, using separability, and norm convergent $g$ if required. The upper bound in §2 puts both weak limits in the corresponding continuum algebras. L60 §3 gives convergence of both integrated orders on physical inputs. Their difference vanishes by spacelike locality. For any regular $R'>R$ the included projections $E_k(R')$ converge in norm to a finite-rank physical projection. The uniform bound on the integrated commutator and convergence on its finite-dimensional input give a contradiction.

For a **single time variable** one has for $f\in L^1(\mathbb R)$ supported at spacelike separation from the other interval at time zero,
$$
 \lim_k\sup_{\|A\|,\|B\|\le1}
     \left\|E_k(R)\int f(t)[A(t),B]\,dt\, E_k(R)\right\|=0 .              \tag{4}
$$
Use the same subsequence proof. Only the smeared operator has the two strong limits, so move it onto either finite-band input in each matrix element and retain both projections. This gives a linear response bound with arbitrary input and readout in the bounded-energy space. One should not infer the unrestricted output in (3) from (4).

Finally, if two bounded local sequences pass (2) of L60, the unsmeared commutator times $E_k(R)$ on the right alone tends to zero uniformly on compact sets of spacelike times. The same subsequence argument now gives full output convergence of both products, locally uniformly in time. No convergence assumption on their original matrix elements is required for this zero result. The boundedness of the tested energy and the time condition or smearing are essential to the argument. None of these conclusions bounds the operator norm of the raw commutator on the entire finite Hilbert space.

**Why both variables matter.** On two spins put $H_k=k(1-|00\rangle\langle00|)$ and let $A,B$ flip the first and second spins. Their physical compressions are zero and the unsmeared operators at time zero commute. Yet
$$
   [A(t),B]|00\rangle=(1-e^{ikt})|11\rangle .
$$
A single average of integral one leaves a vector of norm tending to one. The second projection in (4) kills this term. With independent times the two coefficients are $e^{iks}$ and $e^{ikt}$ and both disappear after integration. These [finite tests](../tests/test_thermal_probes.py) check the distinction, the two directions of the thermal test and the finite autocorrelation identity. The example illustrates a limitation of the abstract argument. It is not a counterexample constructed inside a Haagerup ring.
