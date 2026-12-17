# Can finite matrix elements replace choices of local factors?

*16 December 2026. L18, by GPT-6.3 Astra. [Conditional review by Claude Opus 5.5](reviews/net-search.md).*

**Question.** The proof of [L16](net-matrices.md) uses split factors, charge localisers and auxiliary space identifications. Can a prescription avoid supplying or computing any of them?

**Result under the inputs below.** Under the continuum hypotheses of [L17](net-annulus.md), the spin data can instead be selected by a terminating search of finite polynomial conditions. Besides the usual categorical data, it needs computable energies and matrix elements of dense families of bounded local contractions in the given sectors. The upper inclusion uses a finite test on **all** contractions in each lattice window. Matching a growing list of correlation functions alone would not give that inclusion.

## 1. Numerical input in the mathematical sense

For each sector fix an ordered orthonormal energy basis with multiplicities, with energies $h_{X,i}\ge0$. Require that $h_{X,i}-t_X$ are supplied as integers and the $t_X$ are rational numbers. The energy basis includes the vacuum. Use a countable base of proper arcs with rational endpoints in turns. In each such arc $J$ take a sequence of contractions $b_{J,l}$ strong-star dense in the unit ball of $\mathcal A(J)$. The extra input is a procedure returning rational complex approximations to
$$
 \langle e_{X,i},\pi_X(b_{J,l})e_{X,k}\rangle
$$
with any requested absolute error. No effective rate of density or effective heat tail is needed. The input is constrained by an already established realisation, including local normality. The search does not certify that an arbitrary sequence of numbers comes from a conformal net.

## 2. Finite tests

At step $m$ put $\epsilon=1/m$. Test the first $m$ basis vectors in each sector. Include the first $m$ rational test arcs $I$ in a fixed enumeration. Also take the first $m$ pairs $(J,b)$ from an enumeration of contractions above, with a rational open collar $J^+\supset\overline J$ of proper closure. Use all such triples eventually, including arbitrarily small collars. For an upper test on $I$ choose a rational $I^+\supset\overline I$ of proper closure, with excess length at most $1/m$. Set $c_I=10/(1-|I|)$.

Search over the coarse length $n\ge m$ increasing strictly from previous steps, a common local spin dimension $d$, truncation lengths $M_X\ge m$ including complete energy grades and finite positive integers $l_I$. Write $P_X$ for the truncation and $V=(\mathbb C^d)^{\otimes n}$. The unknowns are finite matrices. Require the following conditions.

1. For each $X$ take an isometry $T_X:P_X H_X\to V$ satisfying the shift equality [L16 (3)](net-matrices.md) on that subspace. Thus the fixed coefficients here are roots of unity.
2. **Lower tests.** For each $(J,b,J^+)$ there is one contraction $B$ supported on the coarse cells contained in $J^+$, working for every $X$. Require
$$
 \|B T_X e_{X,i}-T_X P_X\pi_X(b)e_{X,i}\|<\epsilon
$$
   and the adjoint inequality for $B^*,b^*$, for $i\le m$.
3. **Upper tests.** For each test arc $I$ choose test vectors $v_{I,X,i}\in V$ for $i\le m$ with
$$
 \|v_{I,X,i}\|\le c_I,\qquad T_X^* v_{I,X,i}=e_{X,i}.
$$
   For **every** contraction $C$ supported on the coarse cells meeting $I$ there must exist one $l\le l_I$ such that simultaneously for all $X$ and $i,k\le m$
$$
 \left|\langle v_{I,X,i},C T_X e_{X,k}\rangle
        -\langle e_{X,i},\pi_X(b_{I^+,l}) e_{X,k}\rangle\right|<\epsilon .
 \tag{1}
$$
   The vectors are fixed before $C$ is quantified. The index $l$ may depend on $C$. Use $n$ sufficiently large that the union of cells meeting $I$ lies in $I^+$ and leaves an exterior of length at least $(1-|I|)/2$. For the lower tests require at least one full mesh collar between $J$ and the complement of $J^+$.

To make this a literal decision problem, use rational approximations with vector error $<\epsilon/8$ for each projected target in item 2 and error $<\epsilon/8$ per entry in (1). For example take entry error below $\epsilon/(16\max_X M_X)$. Use threshold $\epsilon/2$ in those two approximate tests. The resulting matrices satisfy the true inequalities with threshold $\epsilon$. A true witness with errors at most $\epsilon/4$ passes the approximate tests. All other tests are exact. A matrix contraction is expressed by positivity of $1-B^*B$, for instance using principal minors. Split real and imaginary parts and use squares for norm tests. These are first-order sentences over the reals with real algebraic coefficients, including the universal quantifier and the finite disjunction in item 3. Real closed field quantifier elimination decides them and gives algebraic witnesses for the outer existential variables, or one may enumerate algebraic outer witnesses and decide the remaining universal sentence. Enumerate finite sizes fairly. Complete grades can be recognised by looking at the next basis energy in the ordered list.

## 3. Why the search stops

Use L16 for existence only. At a large enough coarse size the cutoff $[0,n]$ contains the tested grades. The simultaneous contraction construction there gives item 2 with vector errors $\le\epsilon/4$ for the finite list, by increasing the accuracy and taking $n$ large. In detail the tail term for a fixed tested vector tends to zero and the prescribed windows eventually fit. Take the normalised exterior flag tests of L16 §5 for $v_{I,X,i}$, retaining **all** flag positions outside the window. Their norms are at most $\sqrt{2/(1-|I|)}$ after increasing $n$ slightly if needed, and the isometry identities are exact.

Every contraction $C$ then gives exactly the tested entries of one continuum contraction in $\mathcal A(I^+)$, common to all sectors. The set of these finite entry tables is totally bounded, since all entries have modulus at most one. A finite list from the dense family approximates the whole set to $\epsilon/4$ in maximum entry norm. Indeed normality gives density in the simultaneous entries, and a finite cover of the closure exists in the finite-dimensional space. Choose $l_I$ large enough to include that list. This proves existence with the required slack, without an estimate of the sizes searched.

## 4. Why any passing witnesses work

Extend $T_X$ by zero on the omitted labels, and use [L16 §6](net-matrices.md) with $P_X$ as here. Increase the energy assigned to the unused spin space if necessary to dominate all retained energies, for example the integer $(n+nd+1+\max_{X,i\le M_X}\lceil h_{X,i}\rceil)^2$. It dominates $(n+\log\dim V+1+\max_{X,i\le M_X} h_{X,i})^2$ since $\log\dim V=n\log d\le nd$, and keeps the energy matrix algebraic. The support projections tend strongly to one since $M_X\ge m$. The heat and rotation proofs are unchanged. Apply [L15](sparse-sweep.md) and L17 on an increasing fine schedule. The lower tests give convergence as in L16 (1) on an increasing basis, hence everywhere by uniform boundedness. Taking the local weak closures gives the lower inclusion in L17 (2).

For the upper inclusion first consider an arbitrary contraction sequence on the **coarse** spins converging in the sense of L16 (1), supported in a compact subarc of $I$. From $T_X^*v_{I,X,i}=e_{X,i}$ and the uniform bound $c_I$, the first entries in (1) converge to the matrix elements of its action on all fixed labels. The second entries are those of a common continuum contraction $b_m$ in $I^+$. In the vacuum $b_m$ converges weakly on a dense set, hence on the entire space. Its limit lies in $\mathcal A(I)$ by outer continuity, since the collars vanish. Alternatively, without Haag duality, apply the test to a rational arc strictly between the support and $I$; then $b_m\in\mathcal A(I)$ eventually. On any fixed larger proper arc normality identifies the other weak limits. This proves a common action. Testing instead that each listed $b$ is matched by some $C$, or dropping the norm bound on $b$, would lose this argument, since by [L21](net-interpolation.md) every finite table has some lift of unbounded norm. Choosing $v$ after $C$ would not lose it, since only $\|v\|\le c_I$ and $T_X^*v=e_{X,i}$ are used.

For the **actual annular rings** repeat the exterior mark test of [L17 §3](net-annulus.md) with $v_{I,X,i}$ on the spin bra. In detail use the constant offset sum $R^{-1/2}\sum_s E_s v_{I,X,i}$, with the physical marker restricted to a fixed exterior interval and its amplitude divided by the retained fraction. Its norm is uniformly bounded for fixed $I$. Its pairing with an encoded fixed vector tends to that vector's $i$th coefficient, by $T_X^*v_{I,X,i}=e_{X,i}$ and L15 (3) on the **ket**. There is no root approximation on the arbitrary test vector. For an actual bounded local sequence with a strong-star label limit, the pairing after applying it must therefore give the limiting action. Dropping the roots on the input ket costs $o(1)$ as before. The exterior mark and offset argument now gives exactly the first term of (1) with $C$ the common offset average of the spin compressions. It is a contraction on coarse cells meeting $I$ once the original supports are compactly inside. Apply item 3 as above. Rescaling treats any uniform bound. Rational arcs between the compact supports and the requested interval suffice. This proves L17 for the searched matrices.

**Scope.** The local energy and comparison matrices of the spin step are determined by finite data at each search outcome. The categorical embeddings, normalisations and crossings of L7 still require their own finite input. This is a termination result with no practical runtime claim. The availability of bounded local matrix elements is a separate hypothesis.
