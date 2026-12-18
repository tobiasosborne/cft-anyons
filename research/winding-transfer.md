# Does the Haagerup winding signal decay at every fixed time?

*18 December 2026. A100, by GPT-6.3 Astra. [Review record](reviews/winding-transfer.md).*

**Question.** The short-time estimates of [A99](trivalent-winding.md) become trivial at larger times. Can the positive height process give an asymptotic in the circumference for each fixed duration?

**Idea.** Treat the trajectory at one site as a statistical variable. Two additional trajectories can connect any two boundary pairs. To compare a twisted cylinder to the ordinary one, distinguish their two ends at just one site using the half-time correlation.

## 1. Three transfer radii

**Inputs.** Use the height basis of [A95 §§1–2](positive-heights.md) in gauge (3). Take the sum $L$ of the same bond on a periodic chain of $N\ge4$ heights with **strict** inequalities in A95.2 (2). In particular $b,c>0$. Each allowed single-height change has a strictly positive rate. Indeed at unequal outer heights all three $k_i$ have the required strict signs, and at equal outer heights all three $C_i$ are positive. An invertible outer height allows no change. Denote the imaginary time by $T>0$, held fixed as $N\to\infty$.

Let $C$ add one modulo three to all subscripts of the heights $r_i,g_i$. This preserves the graph, sign convention and all bond entries by A95.1 and the real associator of [HJ10 §2](haagerup-overlap.md). Write
$$
 Z_k(N,T)=\operatorname{Tr}(C^{-k}e^{TL}),\qquad k=0,1,2 .
$$
Thus the final path in the expansion is $C^k$ times the initial path. $Z_1=Z_2$ by transposition. Use the ordinary positive history law of A99 §4 for $Z_0$. Draw all vertical site circles and at every change of height $i$ draw the full horizontal interval from $i-1$ to $i+1$. Let $W$ mean that this graph has a closed path of nonzero spatial winding. Put $Z_{\rm w}=Z_0\Pr(W)$. This uses the maximal support graph irrespective of any particular rule for routing labels through a vertex.

**Output A100.1.** There are positive radii $r_j(T)$ defined by the transfer below for $j=0,1,2,\mathrm w$. For a constant $\eta>0$ depending on $T$ and the bond,
$$
             Z_j(N,T)=r_j(T)^N\big(1+O(e^{-\eta N})\big).              \tag{1}
$$
In particular the leading coefficients are one. Use the positive power-compact operator result of [Delmas, Lefki and Zitt, Theorem 4.2 (i)–(iii), p. 21](https://cermics.gitlab.enpc.fr/delmas/Publi/atoms.pdf#page=21).

**⟨1⟩1.** $W$ holds precisely when no adjacent pair of sites is unchanged throughout the interval.

**Proof.** The spatial edge between adjacent sites can be traversed only using one of their two changes. Conversely, when every edge is covered, use one of its occurrences for each edge in cyclic order. The vertical circles join the successive occurrences, giving spatial winding one. Time reversals along this curve are allowed.

**⟨1⟩2.** A transfer acting on pairs of trajectories gives $Z_j$ exactly.

> **⟨2⟩1.** Use piecewise constant trajectories on $[0,T]$ with finitely many strictly interior changes and final value $C^k$ of the initial value, now with $C$ acting on one height. Exclude direct changes between two different invertible heights. Give a list of $m$ changes and its specified colours measure $b_*^m\,dt_1\cdots dt_m$ on the ordered simplex, including counting measure at $m=0$. Here $b_*>0$ bounds all the rates. The measure $\nu_k$ is finite.
>
> **Proof.** The total is bounded by $6\exp(6b_*T)$. A direct change between different invertibles is impossible since they lack a common neighbour. Simultaneous changes at distinct sites are null.
>
> **⟨2⟩2.** Take pair space $\mathcal P_k$ of adjacent trajectories with compatible heights at every time, with restricted product measure. For $j=\mathrm w$ take $k=0$ and delete pairs of two constant trajectories. Define $w(x,y,z)$ to be zero for incompatible adjacent pairs. Otherwise take the exponential of the integral of the diagonal bond centred at $y$, multiplied at every jump of $y$ by the rate of that change with neighbours $x,z$, divided by $b_*$ per jump. Define on $L^2(\mathcal P_j)$
> $$
>       (R_j f)(x,y)=\int w(x,y,z) f(y,z)\,d\nu_k(z),                   \tag{2}
> $$
> extending $f$ by zero. The weight is bounded and strictly positive on compatible triples up to null sets. The operator is bounded and its square is Hilbert–Schmidt.
>
> **Proof.** Compatibility across a jump of $y$ requires both of its neighbours to be noninvertible. They admit precisely the changes with positive rates specified in the inputs. The diagonal is bounded and every rate factor is at most one. Boundedness follows by Cauchy–Schwarz and finiteness of the measure. The square has kernel $w(x,y,z)w(y,z,u)$ from $(x,y)$ to $(z,u)$, with the additional restriction $(y,z)\in\mathcal P_j$, hence is Hilbert–Schmidt.
>
> **⟨2⟩QED.** The trace of $R_j^N$ is the integral of the cyclic product with each trajectory measured once. Use the Hilbert–Schmidt trace pairing of $R_j^2$ with $R_j^{N-2}$. Sorting all changes into one time order gives the continuous-time expansion of $Z_k$ with the diagonal integrated exactly. The reference factors $b_*$ cancel. The pair restriction gives $Z_{\rm w}$ by step 1.

**⟨1⟩3.** The kernel of $R_j^4$ is strictly positive almost everywhere on the square of the pair space.

> **⟨2⟩1.** For almost every pair $(x,y)$ there is positive measure of trajectories $u$ taking only values $r_i$ and compatible with $y$. They may be required to jump at least once in case $j=\mathrm w$.
>
> **Proof.** On intervals where $y=g_i$ prescribe $u=r_i$. Between different prescribed values there is an interval of positive length with $y$ noninvertible, since direct jumps between invertibles were excluded. Choose jumps in its interior. Work across the time seam with the same shift of indices as $y$, so the prescribed values at the seam match the required twist. With no prescribed values one can choose any initial index and finish with the shifted one. In case $j=\mathrm w$ a constant invertible $y$ is impossible since it would force its neighbour $x$ constant as well. There is a noninvertible interval in which one may add an excursion and its return. Every choice can use open intervals of jump times.
>
> **⟨2⟩QED.** Between $(x,y)$ and $(z,u')$ choose two intervening noninvertible trajectories, the first compatible with $y$, the second with $z$. They are mutually compatible since all $r_i$ are neighbours. The extra pair restrictions hold by ⟨2⟩1. The integral of the four positive weights is positive.

**⟨1⟩4.** For each $R=R_j$ its spectral radius $r>0$ is algebraically simple with no other peripheral spectrum.

**Proof.** Apply the cited theorem to the compact $R^4$ and its adjoint, irreducible by step 3. Their positive eigenfunctions are strictly positive. If $R^4 f=\lambda f$ with $|\lambda|=r^4$, then $R^4|f|\ge r^4|f|$ with equality by pairing with the positive left eigenfunction. Strict positivity of the kernel forces constant phase of $f$ by equality in the triangle inequality. Hence $\lambda=r^4$. The positive one-dimensional eigenspace is preserved by $R$, on which it acts by $r$. Any other peripheral eigenvector or a generalised vector for $R$ would contradict this or simplicity for $R^4$. Nonzero spectrum is discrete since the square is compact.

**⟨1⟩QED.** Subtract $r$ times the rank-one spectral projection. The remainder has spectral radius strictly less than $r$ and its fourth power is trace class. Bound the trace of the $N$th power by the trace norm of that fourth power times the norm of the remaining power. The spectral radius formula and step 2 give (1).

## 2. Strict loss for winding and for the twist

**Inputs.** Keep §1. The rates below are defined at fixed $T$. They may depend on $T$.

**Output A100.2.** There are strictly positive numbers
$$
       \sigma_{\rm w}(T)=\log(r_0/r_{\rm w}),\qquad
       \sigma_{\rm t}(T)=\log(r_0/r_1)
$$
such that
$$
 \Pr(W)=e^{-N\sigma_{\rm w}(T)}(1+O(e^{-\eta N})),\qquad
 \frac{Z_1(N,T)}{Z_0(N,T)}
       =e^{-N\sigma_{\rm t}(T)}(1+O(e^{-\eta N})).                     \tag{3}
$$
In particular the first estimate bounds any subgraph winding in A99.2 from above. The second is a twisted partition ratio.

**⟨1⟩1.** $r_{\rm w}<r_0$.

**Proof.** Extend the nonnegative right eigenfunction of $R_{\rm w}$ by zero on the deleted pairs. Applying $R_0$ gives $r_{\rm w}$ times that function on the retained pairs and a nonnegative function elsewhere. It is positive on pairs of two constant noninvertible trajectories, since the next trajectory can be noninvertible with jumps. Pair with the strictly positive left eigenfunction of $R_0$.

**⟨1⟩2.** In ordinary closure the subscripts at one site at times $0,T/2$ retain a positive correlation bounded below independently of $N$.

> **⟨2⟩1.** Let $D$ be the diagonal unitary with value $\omega^i$ on a selected site's $g_i$ or $r_i$, $\omega=\exp(2\pi i/3)$. Set $K=e^{TL/2}$. On pairs of paths $s,u$ at the two times put $P(s,u)=K_{su}^2/Z_0$. Then
> $$
>            \mathbb E_P[\overline{D(s)}D(u)]
>                   = Z_0^{-1}\operatorname{Tr}(K D K D^*) .
> $$
>
> **Proof.** $L$ is real symmetric with nonnegative off-diagonal entries. Thus $K$ is symmetric and entrywise nonnegative. Expand the trace.
>
> **⟨2⟩2.** This real correlation is at least $e^{-T J_0}$ for $J_0$ from A99 §4.
>
> **Proof.** In an orthonormal eigenbasis of $L$ with eigenvalues $\ell_a$ take the probability weights $e^{T\ell_a}|D_{ab}|^2/Z_0$. The correlation is the mean of $\exp(T(\ell_b-\ell_a)/2)$. The mean of $\ell_b-\ell_a$ is the Gibbs expectation of $DLD^*-L$. Only the off-diagonal changes at the selected site contribute, hence its norm is at most $2J_0$. Apply Jensen.
>
> **⟨2⟩QED.** The lower bound is independent of the number of sites.

**⟨1⟩3.** $Z_1/Z_0$ is bounded strictly below one at this $T$, uniformly in $N$.

**Proof.** Put $P'(s,u)=P(Cs,u)$. The expectation of the observable in step 2 is multiplied by $\omega$ on changing $P$ to $P'$. Its modulus as a function is one. Thus $\|P-P'\|_1\ge\sqrt3 e^{-TJ_0}$. On the other hand Cauchy–Schwarz applied to the difference and sum of square roots gives
$$
 \|P-P'\|_1\le 2\sqrt{1-F^2},\qquad
 F=\sum_{s,u}\sqrt{P(s,u)P'(s,u)}
     =\frac{\operatorname{Tr}(C^{-1}K^2)}{Z_0}.
$$
The last equality uses positivity of the entries and symmetry. This gives $F\le\sqrt{1-3e^{-2TJ_0}/4}$.

**⟨1⟩QED.** By (1) equality of $r_1$ and $r_0$ would force $Z_1/Z_0\to1$, while a larger $r_1$ would force divergence. Step 3 excludes both. Use step 1 and (1) for the other ratio.

**Scope.** The radii are those of explicit integral operators on trajectory pairs. They need no extrapolation in the circumference. There is no claim of uniform mixing as $T\to\infty$, equality of the two rates, or identification of the support graph with the fusion diagrams. These results do not settle the aspect-ratio regime $T$ proportional to $N$.
