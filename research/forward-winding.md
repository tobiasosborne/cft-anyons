# How much does winding cost if time must run forward?

*18 December 2026. A106, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** The covering time in [A105](winding-cover.md) permits backtracking in time. What is the corresponding scale for a directed path in the same graph?

## 1. A forward circuit

**Inputs.** Use the strict positive closed height histories of [A100 §1](winding-transfer.md) and [A105 §1](winding-cover.md), allowing any $T>0$, $N\ge6$. Cut time at zero, lift space to the integers and start at height site 0. Between changes the path follows a vertical line forwards. At a change centred at $i$ it can move between any two integer sites in the lifted interval $[i-1,i+1]$. It may ignore changes. Let $D$ mean that it can finish at site $N$ at time $T$. After projection this is a closed path of winding one in both directions. Set $m=\lceil N/2\rceil$ and $u=T\min(1,T)$.

**Output A106.1.** There are positive constants $a,A,c,C$ depending only on the bond, with $a<A$, for which
$$
\begin{aligned}
    -CN-m\log(N/u)&\le\log\Pr(D)\le CN-m\log(N/u)
                                                   &&(0<T\le aN),\\
           e^{-CT}&\le\Pr(D^{\rm c})\le e^{-cT}     &&(T\ge AN).
\end{aligned}                                                         \tag{1}
$$
In particular on short cylinders with $T/N\to0$ the leading negative logarithm is $m\log(N/u)$. The conclusions hold also for existence from some starting site.

**⟨1⟩1.** $\Pr(D)\le 2^m(J_0T)^m\min(1,J_0T)^m/m!$ with the notation of [A99 §4](trivalent-winding.md).

> **⟨2⟩1.** A successful path supplies at least $m$ ordered events whose first $m$ centres are distinct modulo $N$ and have at most $2^m$ possible lists.
>
> **Proof.** Track the running maximum of zero and the right endpoints of the lifted intervals used so far. The location never exceeds this maximum. Retain the events that increase it. Each increase is one or two, so at least $m$ occur. For the first $m$ the centre starts at zero or one and subsequent increments are one or two. Their spread is at most $2(m-1)<N$.
>
> **⟨2⟩2.** For a fixed list the expected number of ordered witnesses is at most $(J_0T)^m/m!$. Requiring also a distinct extra change at each of these centres gives the upper bound $(J_0T)^{2m}/m!$ on the probability of such a witness with companions.
>
> **Proof.** Apply A99.3 step 2 for the first bound. For the second, count the marked $m$ ordered events together with one other marked event at each centre. Sum over interleavings. The integration domain has volume $T^{2m}/m!$ because only the first list has a prescribed order. On each ordering region the same trace bound applies to all $2m$ insertions. Different possible markings of a history only increase the count.
>
> **⟨2⟩QED.** A periodic trajectory changing at a site must change there at least twice. Take the smaller bound and sum over the lists. Integrating $\log x$ from 1 to $m$ gives $m!\ge(m/e)^m$. This proves the short-time upper estimate, allowing even an extra factor $N$ for the starting site.

**⟨1⟩2.** For $T\le1$ the first lower bound holds.

**Proof.** Start all heights at $r_0$. In the first half change the sites $1,3,\ldots,2m-1$ in this order to $r_1$, using indices modulo $N$. The sites are distinct. These intervals permit the path to move two at a time and one at the end if $N$ is odd. In the second half change them back in any order. The integrated time volumes multiply to $(T/2)^{2m}/m!$. The rate product is at least $b_-^{2m}$ and the diagonal factor at least $e^{-C_0NT}$. The denominator is at most $6^N e^{C_0 NT}$ on increasing $C_0$, since $\|L\|\le C_0 N$. Use $m!\le N^m$ and $u=T^2$.

**⟨1⟩3.** For $1\le T\le N/32$ one has $\Pr(D)\ge e^{-C_1N}(T/N)^m$.

> **⟨2⟩1.** Put $\epsilon=T/N$. Assign site $i=1,\ldots,N$ the time $s_i=(i-1/2)\epsilon$ on the time circle. In the bands of radius $1/3$ about these times replace every invertible height by $r_0$ on a random subinterval from $s_i-l_i$ to $s_i+h_i$, where $l_i,h_i$ are independent uniforms on $[1/4,1/3]$. Noninvertible values are kept. Delete collapsed changes, and use the necessary transition at either endpoint. At the $m$ odd sites make a second replacement from $s_i-l'_i$ to $s_i+h'_i$, with independent uniforms on $[1/10,1/8]$. During this inner interval prescribe $r_0$ up to a time chosen uniformly in $[s_i-\epsilon/8,s_i+\epsilon/8]$, then $r_1$. Again insert only necessary endpoint changes. All choices are independent. The resulting history is compatible and witnesses $D$.
>
> **Proof.** Replacing an invertible by a noninvertible preserves compatibility, since both neighbours were noninvertible. The inner intervals lie entirely in the cleared intervals of both neighbours since successive times differ by $\epsilon$ modulo $T$. All inner transitions are between compatible noninvertibles. Simultaneous changes are null. The final history is periodic, and the prescribed middle changes at the odd sites occur in order in the cut time interval. The motion described in step 2 is available.
>
> **⟨2⟩2.** Let $M$ count original changes at each site in the radius $1/2$ band about its own $s_i$. Then $\mathbb E M\le J_0 N$. If $x,y$ denote the original and new histories, and $H$ is the product density of A100.1 step 2 against counting and ordered-time measure, then
> $$
>                           H(x)\le e^{C_2(N+M)} H(y).
> $$
>
> **Proof.** Time stationarity follows by trace cyclicity. The mean count at each site in a unit interval is bounded by the right derivative in A105.1 (2), divided by $T$. The weight of any change at site $i$ can only be affected in the indicated band, since $1/3+\epsilon\le1/2$. The total time on which diagonal entries can be affected, summed over sites, is at most $N$. Use the bounded diagonal norms and the strictly positive lower and finite upper rate bounds. At most five extra changes were inserted per site.
>
> **⟨2⟩3.** For a sufficiently large constant $D_0$ the image of the history law weighted by $e^{-D_0M}$ under these independent choices has density at most $e^{C_3 N}\epsilon^{-m}$ relative to the original law.
>
> **Proof.** Fix the output history. In each band mark which of the output changes were retained from the input, and which of the at most five insertions each remaining one is. Outside the band all changes and colours are fixed. For $r$ retained changes in the bands this marking has at most $6^{r+5N}$ choices. Original initial heights and original targets at retained changes cost at most $6^{N+r}$ choices. Each inserted time in the output is a chosen time variable, with density at most a fixed constant for an endpoint and $4/\epsilon$ for a middle change. Integrate every unused endpoint variable in its full probability law. There are exactly $m$ middle changes.
>
> For $k$ deleted original changes, integrate the ordered times in the union of the labelled bands of total measure $N$, with at most six original targets per change. This costs at most $(6N)^k/k!$. Indeed one can order the deleted times separately at each site and sum the resulting simplex volumes over counts. Sorting retained, deleted and chosen times only permutes coordinates in each ordering region. All original colours are determined by the recorded data, including at the cut. In substep 2 use $M=r+k$ and take $D_0\ge C_2+2\log6$. The factors exponential in $r$ are absorbed, and summation over $k$ costs at most $e^{6N}$. Normalisation cancels.
>
> **⟨2⟩QED.** The image has mass $\mathbb E e^{-D_0M}\ge e^{-D_0J_0N}$ by Jensen, and is supported on $D$. Apply substep 3.

**⟨1⟩4.** For any list of disjoint time intervals of total length $b$ with one specified site per interval, the probability of no change at those sites in the respective intervals is at most $e^{-c_2 b}$ provided $T$ is sufficiently large, independently of the list.

**Proof.** In an interval of length $s$ forbidding changes at $i$ replaces its semigroup by $e^{s(L-B_i)}$. Apply the trace Hölder bound of A99.2 step 2 with exponents $T/s$ to all intervals and the intervening unrestricted intervals. After normalisation each restricted factor contributes
$$
    \left(\frac{\operatorname{Tr}e^{T(L-B_i)}}{\operatorname{Tr}e^{TL}}\right)^{s/T}.
$$
The ratio is the probability that $i$ is constant throughout, at most $C_4 e^{-c_4 T}$ by A105.1 step 2. Absorb the prefactor by increasing the initial time.

**⟨1⟩5.** The long-time upper estimate holds.

**Proof.** Divide time into $2m$ equal intervals. In each look for a change at the next odd centre in step 2. Advance one centre on success and otherwise wait. Failure by the end requires at least $m$ failed intervals. Each binary record of successes and failures prescribes the sites on all its failed intervals. Apply step 4 and sum over at most $2^{2m}$ records. Make $A$ large enough to absorb this factor and meet the required initial time.

**⟨1⟩QED.** Failure of the maximal winding of A105 implies failure even for the choice of any starting site. Its lower probability bound in A105.1 gives $e^{-CT}$ after increasing $C$. Combine steps 1–3 and 5, with $a=1/32$.

**Scope.** The deterministic travel rule is allowed to use every interval of support. No particular particle or fusion multiplicity has been selected. A linear traversal time for the existence of this path is compatible with a gapped chain. Equation (1) does not give a velocity at the transition or the asymptotic at every fixed aspect.
