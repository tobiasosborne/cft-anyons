# Can an arbitrary joint measurement on two separated intervals survive as an extra observable?

*18 December 2026. PR5 (P1–P4), by GPT-6.3 Astra. [Review](../reviews/reconstruction/separation-review.md) · [Proof guide](README.md).*

The difficulty is uniformity over sums of products. Finite-rank arguments on each elementary product alone leave open the effect of taking exponentially many terms. Here the available real-time interval can be very short, provided its length is independent of lattice size. This makes the commutator error exponentially smaller than the cost of expanding a joint measurement. Heat controls imaginary time. The structure of the argument follows [L43 §§2–3](../net-predual.md) with an approximate real boundary and without presupposing a split representation.

## 1. Removing intermediate heat uniformly

**Inputs.** At stage $N$ use three finite Hilbert spaces $K_0,K_+,K_-$ with nonnegative energies $D_0,D_+,D_-$, possibly varying with $N$. The space $K_0$ contains two unit eigenvectors $\xi_N,\eta_N$ of energies $e_\xi,e_\eta\le E$. Use the convention of linearity in the second vector. For $\sigma=\pm$ take a finite list
$$
 A_i^\sigma:K_\sigma\longrightarrow K_0,\qquad
 B_i^\sigma:K_0\longrightarrow K_\sigma,\qquad
 X_N^\sigma=\sum_i A_i^\sigma\otimes B_i^\sigma,\qquad
 \|X_N^\sigma\|\le C .
$$
Thus the tensor is a map $K_\sigma\otimes K_0\to K_0\otimes K_\sigma$. The lists can differ. Set $e_+=e_\eta$, $e_-=e_\xi$ and put
$$
 F_N^\sigma(z)=\sum_i
 \langle\xi_N,A_i^\sigma e^{\sigma iz(D_\sigma-e_\sigma)}B_i^\sigma\eta_N\rangle .
$$ For some $C_0<\infty$ and $p>0$ assume
$$
 \operatorname{Tr}e^{-sD_\pm}\le \exp(C_0s^{-p})\quad(0<s\le1)
                                                                    \tag{H}
$$
uniformly in $N$. Assume the difference $h_N=F_N^+-F_N^-$ tends to zero in $C^1([-r,r])$ for some fixed $0<r<1$.

**Output P1.** There is $K<\infty$ independent of $N$ and the presentations of the tensors such that for $0<s<r/8$
$$
 \limsup_N |F_N^+(0)-F_N^+(is)|\le Ks .                              \tag{1}
$$
In a comparison with convergent ordered energies as in [V4](vacuum.md), take $\xi_N,\eta_N$ transported in the ordered eigenbasis and converging on fixed ordered coordinates to eigenvectors $\xi,\eta$ of finite energy. If the physical tensor compressions $X_N^+$ converge weakly to $X$, the limit at zero is determined by $X$. It is
$$
 \lim_{s\downarrow0}\ e^{s e_\eta^\infty}
    \sum_j e^{-sE_j^+}\langle\xi\otimes f_j,X(f_j\otimes\eta)\rangle,  \tag{2}
$$
where $e_\eta^\infty$ is the limiting energy, and $f_j$ lists the finite-energy eigenbasis of the intermediate comparison, with energies $E_j^+$. In particular the limit is zero if this space is zero. The error in (1) is uniform for fixed $r,C,C_0,p,E$, provided the real-axis errors go to zero uniformly.

**⟨1⟩1.** On the side $\sigma\operatorname{Im} z>0$, for $s=|\operatorname{Im}z|\le 1$,
$$
                   |F_N^\sigma(z)|\le C e^{s E+C_0s^{-p}} .
$$

**Proof.** Insert an orthonormal energy basis $f$ of $K_\sigma$. Its coefficient is $\langle\xi_N\otimes f,X_N^\sigma(f\otimes\eta_N)\rangle$. Bound it by $C$ and sum.

**⟨1⟩2.** On the disk $|z|<r/2$ the two functions on their respective sides are within $o(1)$, uniformly up to the open diameter, of one holomorphic function $G_N$.

> **⟨2⟩1.** For $z$ off the real interval put
> $$
> J_N(z)=\frac{1}{2\pi i}\int_{-r}^r\frac{h_N(t)}{t-z}\,dt .
> $$
> Both side limits extend continuously to the interior of the diameter. On $|z|\le r/2$ each branch including its side limit has modulus at most $C_r\|h_N\|_{C^1}$.
>
> **Proof.** Subtract $h_N(x)$ in the numerator, $x=\operatorname{Re}z$. The quotient of the difference has modulus at most $\|h_N'\|_\infty$, and dominated convergence gives continuity on approach to the diameter. The remaining constant multiplies the integral of $1/(t-z)$, whose real part is the logarithm of the ratio of endpoint distances, bounded by $\log 3$ in absolute value, and whose imaginary part is bounded by $\pi$.
>
> **⟨2⟩QED.** On the diameter the imaginary part of this last integral tends to $\pi$ from above and $-\pi$ from below, by the arctangent formula. Thus the upper minus lower jump of $J_N$ is $h_N$. Subtract $J_N$ from the respective functions and join by continuity. Integrating on triangles split at the diameter gives Morera's theorem and the claimed approximation.

**⟨1⟩3.** For all sufficiently large $N$ one has $\sup_{|z|\le r/4}|G_N(z)|\le e^L$ for a common $L$.

**Proof.** Take $C_1=C_0+E+\log(C+1)$ for sufficiently large sizes, so that $\log|G_N(z)|\le C_1|\operatorname{Im}z|^{-p}$ away from the real axis by steps 1–2. Apply the disk argument of [L43 §2, interior bound](../net-predual.md). Explicitly choose $L$ so $\sum_{j\ge0} 8(2C_1/(2^j L))^{1/p}<r/4$. If the logarithm exceeds $L_j=2^j L$, then on the disk of radius $8(2C_1/L_j)^{1/p}$ about that point it must exceed $2L_j$ somewhere. Otherwise the subharmonic mean is at most $L_j/2+2L_j/(2\pi)<L_j$, since only a strip of relative area at most $1/(2\pi)$ can exceed $L_j/2$. Starting in the stated disk would yield unbounded values in a compact subdisk of $|z|<r/2$ for the same $N$. This is impossible.

**⟨1⟩4.** Equation (1) holds.

**Proof.** On the segment from zero to $is$ the derivative is bounded by $8e^L/r$ by Cauchy's estimate for $G_N$ on circles of radius $r/8$. Use step 2.

**⟨1⟩QED.** At fixed $s>0$ the spectral sum converges to the expression inside (2). The coefficient bound of step 1 and (H) at $s/2$ give a uniform tail by the ordered eigenvalue estimate of V4 step 1. Missing coordinates have weights tending to zero. Step 4 makes the values at zero Cauchy and gives (2).

## 2. A real interval from microscopic locality

**Inputs.** Consider rings of $N$ cells, spacing $1/N$, with the local algebras of [L83 §2](../local-time-limit.md). Interactions have diameter at most $r_0/N$, norm at most $J N$, at most $g$ overlaps each, and total sum of norms $O(N^2)$. A common scalar is free. Let $I,J'$ be two arcs with distance between closures at least $\ell>0$. Use either ordinary local operators or the paired charged endpoints in [A57.1](../endpoint-exchange.md) in a chart where $I$ is to the left of $J'$. Suppose the total cost of the presentation, the sum of products of the two norms per summand, is at most $e^{aN}$ with fixed finite $a$. For coupons use coupon norms. Allow fixed scalar coefficients by absorbing them into one factor. For the charged case require one common Hamiltonian of word interactions as in V3. Use
$$
 \begin{array}{c|c|c}
       & (A_i^+,B_i^+) &(A_i^-,B_i^-)\\
 \text{ordinary} &(a_i,b_i)&(b_i,a_i)\\
 \text{charged} &(B_p(t_i)^*,B_p(u_i))&
       (\omega_{\bar p} B_{\bar p}(u_i^\sharp)^*,B_{\bar p}(t_i^\sharp)).
 \end{array}                                                        \tag{3}
$$
In the charged expression use the padded coupons of A57.1 and a collar disjoint from the cut and the left support. The first operation $a_i$ or $t_i$ is in $I$, the second $b_i$ or $u_i$ in $J'$. For the charged case the exterior space for P1 is the unit puncture, the intermediates $p,\bar p$. For the ordinary case all three spaces agree.

**Output P2.** The $C^1$ hypothesis of P1 holds on some common real interval. Its length may depend on $a,\ell$ and the fixed microscopic bounds. A uniform bound on the two tensor norms must still be checked in P1.

**⟨1⟩1.** For each prescribed $b<\infty$ one can replace the evolution of the right operator by restricted evolution in a fixed collar with norm error at most $e^{-bN}$ times its norm bound, uniformly for $|t|\le r$ at sufficiently large $N$ and some $r>0$.

**Proof.** Choose the collar disjoint from $I$ with a positive propagation distance $d$, also for supports enlarged by one interaction. In [L83.2 step 2](../local-time-limit.md) multiply a contributing path term of length $k$ by $\exp(\nu(k+1-dN/r_0))\ge1$. The sum is bounded by $2\exp(\nu-\nu dN/r_0+2gJ e^\nu |t| N)$. The Duhamel step costs only a polynomial in $N$. Choose $\nu$ first, then $r$ small enough to beat $b$ with strict slack. For endpoints the commutator argument of V3 step 4 applies, using $\|B_p(u)\|\le\sqrt{d_p}\|u\|$ and the same bound for the conjugate up to a fixed factor.

**⟨1⟩2.** The real boundary values agree after this replacement.

**Proof.** On the real line the two entries of P1 translate the right operation in (3) and leave the left one fixed. For the reversed order the phase is $e^{it e_\xi}$ because the translated operator stands on the left. Restricted evolution commutes past the other interval in the ordinary case. In the charged case it conjugates $u_i$ by a word unitary and conjugates its paired coupon accordingly by A54.2 step 4. Apply A57.1 inside the common chart.

**⟨1⟩3.** The first derivatives obey the same estimate, allowing a polynomial factor.

**Proof.** Replace the right operation by its derivative at zero. In the ordinary case the derivative is its commutator with $iD_0$. For a charged coupon, the common scalar and all interactions disjoint from its support cancel by exterior intertwining. In the enlarged word the derivative is $i(H u-u(1_{a_p}\otimes H))$ with $H$ the sum of the touching word terms in these coordinates. Its conjugate is the derivative of the conjugate family, by differentiating the finite unitary conjugation of A54.2. The norm cost is $O(N^2)$ and the support grows by at most one interaction on either side. Use steps 1–2 for these new right operations.

**⟨1⟩QED.** Choose $b>a+1$ and sum the two errors over the presentation using the cost bound. Polynomial losses are absorbed by the strict exponential slack.

## 3. Multiplication on separated arcs

**Inputs.** Let $\mathcal B_N(I)$ be unital finite local algebras as in P2 on $K_N$ with $\dim K_N\le e^{cN}$. Assume (H) on all of $K_N$. Use an ordered extraction with the inner net $\mathcal B(I)$ of [L83.3 (5)](../local-time-limit.md). Use [L78.3–4](../local-reconstruction.md) on the comparison and its tensor square, and the von Neumann tensor commutation and density results in [Deprez, Theorem 2.4.48, p. 69](https://tobedeprez.be/artikels/phd-thesis.pdf#page=83) and [Theorem 2.4.3, p. 48](https://tobedeprez.be/artikels/phd-thesis.pdf#page=62). All weak limits of bounded families below are on fixed physical coordinates. For the unit-sector restriction of the word algebras in V4 one may use the same extraction. A finite unit-sector contraction lifts to a joint word contraction by zero on unrepresented blocks, and all joint inner generators restrict to implementable generators.

**Output P3.** For separated arcs $I,J$ the product extends to a normal unital star homomorphism
$$
 m:\mathcal B(I)\bar\otimes\mathcal B(J)\longrightarrow
                 \mathcal B(I)\vee\mathcal B(J),\qquad m(a\otimes b)=ab .
$$
It is faithful if the two interval algebras are factors. Every weak cluster point of uniformly bounded elements of $\mathcal B_N(I_0)\vee\mathcal B_N(J_0)$ for $I_0\Subset I$, $J_0\Subset J$ lies in this join, including arbitrary sums of products.

**⟨1⟩1.** A contraction $X_N$ in the spatial tensor product of the two finite algebras has a presentation of cost at most $\dim(K_N)^2$. The reversed tensor is a contraction too.

**Proof.** Expand the first algebra in matrix units in its simple blocks. The corresponding second entries are slices by norm-one functionals and have norm at most one. Count the matrix units. The flip is unitary.

**⟨1⟩2.** Every $X$ in the unit ball of $\mathcal B(I)\bar\otimes\mathcal B(J)$ has uniformly bounded implementing tensors on arbitrarily slightly enlarged separated arcs, with bound two.

**Proof.** L78.3 makes the algebra of actions implementable on the tensor square in those finite tensor products a von Neumann algebra. The Gram convergence on the tensor square follows by testing elementary tensors. This algebra contains the two individual tensor legs amplified by identities by L83.3 and weak closure, hence contains their spatial product. By L78.1, unitaries have unitary representatives. Express real and imaginary parts of $X$ as averages of two unitaries each. This gives the bound.

**⟨1⟩3.** The product matrices of the tensors in step 2 have a unique weak limit $m(X)$, independent of the choices, and the resulting linear map is normal.

> **⟨2⟩1.** The limit exists and depends linearly on $X$.
>
> **Proof.** Finite multiplication is a contraction since the two finite algebras commute and the tensor product is finite-dimensional. For each pair of ordered physical eigenvectors apply steps 1–2 and P1–P2 in the ordinary case. Formula (2) fixes every matrix entry just from $X$. Uniform boundedness extends to all vectors. Rescale for arbitrary $X$. Linearity follows from (2).
>
> **⟨2⟩2.** On each fixed eigenvector pair the resulting functional is normal.
>
> **Proof.** For fixed positive $s$ the sum in (2) is a normal functional, absolutely convergent in predual norm by (H). By (1) the norm error restricted to the tensor unit ball is at most $Ks$. The same constants work for every $X$ by the bound two, step 1 and P2. The predual is norm closed.
>
> **⟨2⟩QED.** The operator norm of the linear map is at most two. Approximate arbitrary vector entries by finite sums in the energy basis and arbitrary normal functionals by finite sums of vector entries. Use ⟨2⟩2 and predual completeness.

**⟨1⟩4.** This map is normal multiplication onto the join.

**Proof.** For elementary tensors use the two separate implementations and their physical product by L78.3. Apply linearity. On all tensors use normality and ultraweak density, taking limits in one factor of the multiplication identity at a time. This gives a unital star homomorphism, with range in the join. A normal star homomorphism has weakly closed range, as in [A62.2 step 4](../local-resizing.md), so its image is the join. A tensor product of factors is a factor by the commutation theorem. Its only proper ultraweakly closed ideal is zero.

**⟨1⟩5.** Any bounded sequence in the finite join on the smaller arcs lifts to tensors of the same bound, and every weak tensor cluster point lies in the displayed tensor product.

**Proof.** Lift through the finite multiplication homomorphism by zero on the kernel summands. Take a subsequential weak limit $X$ of the compressed tensors. Every vector slice of $X$ on one leg is a weak limit of uniformly bounded local matrices on the other leg. L83.3 puts it in the appropriate arc algebra. Hence $X$ commutes with the two amplified commutants. Apply the tensor commutation theorem.

**⟨1⟩QED.** Given a cluster point of the products, pass further as in step 5. P1–P2 and step 1 give precisely the same formula (2) as in step 3. The cluster point is $m(X)$ and belongs to the join by step 4.

## 4. Closed paths and complementary unions

**Inputs.** Use P3 for the ordinary closed path spaces $\bigoplus_a\operatorname{Hom}(a,aY^N)$ of [L3 §2](../tube-paths.md), in the orthonormal path basis. Allow in a segment $X$ all height operations $\bigoplus_a\operatorname{End}(aX)$, represented with the endpoint heights fixed as in [T28 §1, step 1](../exceptional-heights.md). For a disconnected set take the join of the component algebras. Use the same word Hamiltonian and physical units as in V3. Adjacent disjoint cell segments may share an endpoint height but both fix it, so their actions commute by the same block decomposition. Assume (H) on the closed paths. The Hilbert dimension bound holds since the site has a fixed finite fusion matrix. Assume also for the exact equality below that small smooth diffeomorphisms of space are implemented continuously up to phase with geometric action on the interval algebras.

**Output P4.** For complementary interiors $E,F$ of two alternating pairs of arcs,
$$
             \mathcal B(E)=\mathcal B(F)' .
$$
Without diffeomorphisms the middle algebra obeys
$\mathcal B(E)\subseteq\mathcal B(F)'\subseteq\bigcap_{E^+}\mathcal B(E^+)$,
where $E^+$ runs over small separated enlargements of the two components.

**⟨1⟩1.** For any finite partition into four consecutive nonempty segments the algebras of the alternating pairs are exact mutual commutants.

**Proof.** Fix the four cut heights. In this block the Hilbert space is a tensor product of the four path spaces with those endpoint heights. Both alternating pairs read all four cut labels. Their joint central projections separate all nonzero blocks. Inside each block one pair acts by all matrices on the first and third factors, the other by all matrices on the second and fourth. Apply the matrix commutant identity blockwise. The closed path recut is a permutation of normalised paths by L3 item 3 and T28.1 step 1, so cuts through the original seam cause no change.

**⟨1⟩2.** The two asserted inclusions hold.

**Proof.** Locality gives the first. Given $E^+$, shorten both components of $F$ by small fixed amounts such that the complementary segments fit inside $E^+$ with clearance. Round the four cuts to cell gaps. The weak cluster algebra on the shortened pair lies in $\mathcal B(F)$ by P3. Apply L78.3 and step 1 to implement every element of $\mathcal B(F)'$ on the two complementary segments. P3 again places those limits in $\mathcal B(E^+)$.

**⟨1⟩QED.** Choose smooth vector fields supported near the four distinct endpoints pointing into the two components of $E$. Flows at times decreasing to zero carry suitable separated enlargements into $E$. Their conjugations converge strongly on each fixed bounded operator because phases cancel. Apply step 2 and strong closedness.

**Scope.** The proof uses the microscopic full height algebra at fixed end labels. Restricting to fusion word morphisms changes the commutant already at finite size. The short-time argument uses a polynomial bound on the logarithm of the full heat trace and exponential dimension in one spatial dimension. A one-temperature estimate alone has not been used to infer (H).
