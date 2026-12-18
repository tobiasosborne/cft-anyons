# Can a cluster wind often while its boundary almost never winds?

*18 December 2026. R73, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** On a periodic square at the self-dual point with $Q>4$, how often does an interface wind? Free boundary estimates alone would miss the contribution of rank two.

**Idea.** Orient all essential interfaces together. Their arrow flux can be measured in one of two directions on the medial lattice. For an upper bound we can drop a translation at the seam in that direction. For a lower bound on the denominator we use the positive transfer in the diagonal direction instead.

## 1. Two readings of the arrow model

**Inputs.** Let $\delta=\sqrt Q>2$, $c=\sqrt{2+\delta}$ and take the transfers, $f$ and $\kappa$ of [R72 §§1–2](massive-rows.md). Use $Z(L,H)=\operatorname{Tr}V_L^H$ on the ordinary six-vertex torus, and $Z^\diamond(n,m)$ for the same weights on the square lattice with periods $(n,n)$ and $(m,-m)$. Coordinates here are in steps along the edges of the arrow lattice. Let $S_L$ translate a horizontal row by one. All implied constants may depend on $Q$.

**Output R73.1.** For even $N$ tending to infinity,
$$
 Z^\diamond(N,N)\ge e^{2N^2 f-O(1)} .                                   \tag{1}
$$
For each fixed $R\ge1$ integral, all sufficiently large even $N$ and $0\le r\le N$,
$$
 \left|\operatorname{Tr}(V_{2N,r}^N S_{2N}^N)\right|
 \le e^{2N^2 f+O(\sqrt N)-(\kappa/2)(N-b_N)\min(r,R)},\qquad
 b_N=4\lceil\sqrt N/4\rceil .                                          \tag{2}
$$

**⟨1⟩1.** For $m\ge2$ there is a matrix $T_m$ on $2m$ arrow positions, similar to a positive definite matrix by a similarity commuting with every even translation, such that
$$
          Z^\diamond(n,m)=\operatorname{Tr}T_m^n,\qquad
          Z(2N,2N)=\operatorname{Tr}(T_{2N}^N S_{4N}^{2N}).
$$

> **⟨2⟩1.** At a vertex use increasing $x+y$ as time and increasing $x-y$ as space. The local matrix, with bit one for an arrow travelling forward and both pairs ordered by space, is
> $$
>        D=\begin{pmatrix}
>             1&0&0&0\\0&c&1&0\\0&1&c&0\\0&0&0&1
>           \end{pmatrix}.
> $$
>
> **Proof.** The input edges are west, south and the output edges north, east. Arrow conservation preserves the number of forward arrows. The two diagonal entries in the mixed block have west and east both incoming or both outgoing, of weight $c$. The other four allowed choices have weight one by [DGHMT Figure 2 and (1.4), pp. 4–5](https://arxiv.org/pdf/1611.09877#page=4).
>
> **⟨2⟩2.** On a transverse circle of length $2m$ a pair of rows has transfer $T_m=E_m O_m$ with $E_m,O_m$ products of $D$ on alternate disjoint bonds.
>
> **Proof.** Between two successive integer values of $x+y$ the edges have the $2m$ half-integer coordinates $x-y$ modulo $2m$. Vertices lie at every second integer, switching parity at each step. The two products are positive definite since $c>1$. Both commute with translation by two and $E_m^{-1/2}T_m E_m^{1/2}=E_m^{1/2}O_m E_m^{1/2}$ is positive definite.
>
> **⟨2⟩QED.** The diagonal periods have increments $(2n,0),(0,2m)$ in the new coordinates. For the ordinary $2N$ square these increments instead generate the lattice spanned by $(2N,2N),(0,4N)$. Closing the layers gives the two traces in step 1.

**⟨1⟩2.** One has $Z(2N,2N)\le Z^\diamond(N,2N)=Z^\diamond(2N,N)\le Z^\diamond(N,N)^2$.

**Proof.** In the second trace of step 1 apply the indicated similarity. The translation is unitary so dropping it gives an upper bound by positivity. Reflection in the horizontal axis interchanges the diagonal periods up to signs and preserves these weights. The last inequality follows by bounding the sum of squares of the positive eigenvalues of $T_N^N$ by the square of their sum.

**⟨1⟩3.** Equation (1) holds.

**Proof.** Symmetry of $V_{2N}$ and the even power give $Z(2N,2N)\ge\Lambda_0(2N)^{2N}$. Since $2N$ is divisible by four use R72.1 and step 2.

**⟨1⟩4.** Write $b=b_N$. Then
$$
       \Lambda_0(2N)^{N-b}Z(2N,b)\le e^{2N^2f+O(\sqrt N)}.
$$

**Proof.** Turn the ordinary rectangle. Since a quarter turn preserves these weights, $Z(2N,b)=Z(b,2N)\le 2^b\Lambda_0(b)^{2N}$ by R72.2 and reversal of arrows. Apply R72.1 to $b$ and $2N$. The errors in the exponent are bounded even after multiplication by $2N$ and $N$, respectively. The factor $2^b$ costs $O(\sqrt N)$ in the logarithm.

**⟨1⟩QED.** For large $N$, $b<N$. In the absolute trace in (2) drop the unitary shift using positivity of the even power. Bound the resulting sector trace by $\Lambda_r(2N)^{N-b}Z(2N,b)$ by the spectral theorem. Apply step 4 and R72.2 (4) with $r_*=R$.

## 2. Rank one costs an exponential

**Inputs.** Take the ordinary periodic random-cluster law on $N$ by $N$ squares at both edge odds $\delta=\sqrt Q>2$, $N$ even. Use the ranks $B_i$, $p_i=\Pr(B_i)$, and the spatial winding $W$ of [A103 §2](vertex-winding.md). Use the local oriented loop correspondence of R72 §2.

**Output R73.2.** There are $C,\epsilon>0$ depending only on $Q$ such that for every sufficiently large even $N$,
$$
       e^{-CN}\le p_1\le e^{-\epsilon N},\qquad
       p_0=\frac{1-p_1}{1+Q},\qquad p_2=Q p_0.                         \tag{3}
$$
Consequently $\Pr(W)=Q/(1+Q)+O(e^{-\epsilon N})$. The probability of any essential interface is $p_1$. The probability of an interface with spatial winding is also $e^{-\Theta(N)}$.

**⟨1⟩1.** The normalising sum divided by $Q^{N^2/2}$ is at least $Z^\diamond(N,N)$.

> **⟨2⟩1.** The rescaled weight of a graph with $\ell$ interface loops and genus $g$ of the thickened occupied graph is $\delta^\ell Q^g$.
>
> **Proof.** Use the Euler count of A103.2 step 2.
>
> **⟨2⟩2.** Its interfaces form a resolution on the arrow lattice of periods $(N,N),(N,-N)$.
>
> **Proof.** The medial vertices are the edge midpoints. Each midpoint has two adjacent-edge pairings according to occupation of that edge. The transformation from original coordinates $(i,j)$ to $(i+j,i-j)$, followed by a fixed translation, carries these midpoints to the integer lattice with the indicated periods. Consecutive midpoints around a face become nearest neighbours. The two pairings give a bijection of graphs and resolutions.
>
> **⟨2⟩QED.** Orient the loops and sum local turn weights. The resulting product per resolution has factor $\delta$ for a disk loop and two for an essential loop by R72 §2. Both are at most $\delta$. Sum using substeps 1–2.

**⟨1⟩2.** The rescaled weight restricted to $B_1$ is at most
$$
        2\sum_{r=1}^N \delta^{2r}
                    \left|\operatorname{Tr}(V_{2N,r}^N S_{2N}^N)\right|.    \tag{4}
$$

> **⟨2⟩1.** For each rank-one graph choose one of the two arrow axes as time so the common essential slope has nonzero time displacement. Orient every essential loop towards the same sign of that displacement, choosing the sign for excess down arrows.
>
> **Proof.** A103.2 step 1 gives an even positive number $e$ of parallel essential loops and $g=0$. A primitive slope with original components $(i,j)$ has arrow displacement $(N(i+j),N(i-j))$, at least one entry nonzero.
>
> **⟨2⟩2.** The chosen orientations have excess $2r\ge e$ across an ordinary horizontal cut in this reading.
>
> **Proof.** The periods in either reading are generated by $(2N,0),(N,N)$. A loop contributes its signed time displacement divided by $N$ to the excess, counting all intersections with their signs. A disk loop contributes zero. Thus $2r$ is $e$ times a positive integer by substep 1 and is at most the $2N$ edges of the cut.
>
> **⟨2⟩QED.** Sum over orientations of disk loops and keep the chosen orientation on the others. This recovers $\delta^{\ell-e}$ of the weight in step 1. The missing $\delta^e$ is at most $\delta^{2r}$. In each reading the seam translates by $N$ over $N$ steps. The full positive sum of resolved arrows in that sector is the shifted trace in (4), since summing resolutions at each vertex gives the six-vertex weight. Sum over the two readings, allowing overcount.

**⟨1⟩3.** The upper bound on $p_1$ in (3) follows.

**Proof.** Choose $R$ fixed so $(\kappa/2)R>2\log\delta+1$. For $r\ge R$, (2) in (4) absorbs $\delta^{2r}\le\delta^{2N}$ with a negative term of order $N$ to spare. For $1\le r<R$ the factor is bounded and the exponent loses at least $(\kappa/2)(N-b_N)$ before the $O(\sqrt N)$ error. Divide by the lower bound (1) of step 1. The sum over $N$ terms is absorbed by reducing the exponent.

**⟨1⟩4.** An occupied horizontal winding and a parallel dual winding have joint probability at least $(1+\delta)^{-2N}$.

**Proof.** Force the $N$ horizontal edges along one row open and the $N$ vertical edges crossed by a horizontal dual row closed. At each step the conditional odds of occupation given all other edges are either $\delta$ or $\delta/Q=1/\delta$, by whether the ends are already connected. Hence each prescription has conditional probability at least $1/(1+\delta)$ also under partial conditioning. Multiply. Both ranks are positive, so A103.2 step 1 forces rank one with horizontal interfaces.

**⟨1⟩QED.** Steps 3–4 give both bounds. Apply the duality identity of A103.2, use $p_0+p_1+p_2=1$ and sandwich $\Pr(W)$ between $p_2$ and $p_2+p_1$. A103.2 step 1 identifies the essential-interface event and step 4 gives a spatial lower bound.

**Scope.** These bounds concern the balanced square with ordinary periodic weights. They give no exact decay exponent and do not by themselves imply an energy gap in a periodic quantum chain.
