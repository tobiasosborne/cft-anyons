# Can a square trace bound the finite-size energy of a turned family?

*23 December 2026. PR158, by GPT-6.3 Astra. [Guide and status](README.md) · [Half-ring maps](fold.md) · [Additions by the referee](additions.md) · [Changes from the reviewed sources](../../reviews/reconstruction/charged-fold/provenance.md)*

**Question.** [PR151 VR5.1](../vacuum-return/limits.md#2-the-joint-test) asks for control of the excess of the logarithm of the top eigenvalue over its bulk term. Can one normalised unit trace on a square give it?

**Answer.** Yes, if the turn holds on a **full arithmetic progression** of sizes, and without a gap hypothesis. If the scaled excess is unbounded, the normalised unit square trace has upper limit at least $1+1/\mathcal D$ (Output S). The proof uses nearby rectangles that do not lie on a doubling orbit, so S must not be quoted for dyadic data.

The constant is sharp for general turned data (Output T). There one local face $F^\sharp$ has $S(F^\sharp)$ equal to a **conjugate** of $F^\sharp$ by a fixed involution, and $S(F^\sharp)\ne F^\sharp$. This face is outside the literal cone $S(F)=F$. T separates two hypotheses on PR151 data (F) and does not refute the PR151 conjecture, which concerns the literal cone.

The strict threshold is a sufficient condition with a real limitation. Under the normalisation stated in [§3](#3-application-and-limits) it excludes ordinary conformal limits when $\mathcal D$ is large. It therefore cannot serve as the heat bound for all categories if such limits are the goal.

## 1. Square test

**Named inputs.** Let $\mathcal C$ be any unitary fusion category with $\mathcal D>1$, in the notation of [PR151 VR0](../vacuum-return/closed.md#1-families-of-transfers). For a fixed integer $b\ge1$ and fixed $j_0\ge1$, let
$$
 \mathcal N=\{bj:j\ge j_0\}.
$$
Assume PR151 data (F) on $\mathcal N$. Thus $T_{p,n}\ge0$ on finite-dimensional spaces for every simple $p\in Z(\mathcal C)$, $T_n=\bigoplus_p T_{p,n}\ne0$ at **every** size in $\mathcal N$ and
$$
 Z_p(n,t)=\operatorname{Tr}T_{p,n}^t,\qquad
 Z(n,m)=C Z(m,n)\quad(n,m\in\mathcal N),
$$
where $C$ is the categorical quarter turn of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace). Write $d_p$ for the dimension of $p$ and use PR151 VR0(i)–(iii):
$$
\begin{gathered}
 \lambda_n=\|T_n\|=\|T_{1,n}\|,\quad \Lambda_n=\log\lambda_n,\quad
 q_n(t)=\lambda_n^{-t} Z_1(n,t),\quad
 Q_n(t)=\lambda_n^{-t}\sum_p d_p Z_p(n,t),\\
 q_n(t)\ge1,\qquad Q_n(n)=\mathcal D\,q_n(n),\qquad
 q_n(m)=\mathcal D^{-1}\exp(n\Lambda_m-m\Lambda_n)\,Q_m(n).
 \tag{1}
\end{gathered}
$$
Traces at real $t>0$ use $0^t=0$. No turn at nonintegral times is assumed.

**Output S.** The limit $f=\lim_{n\in\mathcal N}\Lambda_n/n$ is finite and $p_j=\Lambda_{bj}-fbj$ is nonnegative, nonincreasing and convex as a sequence in $j$. If
$$
 \sup_{n\in\mathcal N} n(\Lambda_n-fn)=\infty,
$$
then
$$
 \limsup_{n\in\mathcal N}q_n(n)\ \ge\ 1+\frac1{\mathcal D}.
 \tag{2}
$$
In particular $\limsup q_n(n)<1+1/\mathcal D$ gives a uniform bound on the scaled excess and PR151 (Heat) on $\mathcal N$. It also gives a simple *unit* top with a uniform lower bound on its next scaled level at late sizes. It supplies no exclusion of charged ground states. These are bounds for one fixed family, uniform in its sizes. No common bound over a set of families is asserted.

**⟨1⟩1.** Put $\ell_j=\Lambda_{bj}$. Then $\ell_j$ is convex and $\ell_j/j$ is nonincreasing.

> **⟨2⟩1.** For $m\in\mathcal N$, the function $j\mapsto\log Z_1(bj,m)$ is convex.
>
> **Proof.** By (1) the unnormalised trace is $\mathcal D^{-1}\sum_p d_p\operatorname{Tr} T_{p,m}^{bj}$ on this progression. This is a positive sum of exponentials in $j$ after dropping zero eigenvalues. Apply Cauchy–Schwarz at successive integers.
>
> **⟨2⟩2.** For $j'\ge j\ge j_0$, $\ell_{j'}/j'\le\ell_j/j$.
>
> **Proof.** The positive eigenvalues $v_i$ of all $T_{p,m}$ have weights $w_i=d_p\ge1$. With $\alpha=j'/j$,
> $$
> \sum_i w_i v_i^{bj'}\le\sum_i(w_i v_i^{bj})^\alpha
>                  \le\left(\sum_i w_i v_i^{bj}\right)^\alpha.
> $$
> Use (1), take logarithms, divide by $m$ and send $m\to\infty$ in $\mathcal N$ at fixed $j,j'$. The factor $\mathcal D$ disappears and $m^{-1}\log Z_1(bj,m)\to\ell_j$ by finite dimension and the unit maximum.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The same limit of the convex functions of ⟨2⟩1 divided by $m$ gives convexity of $\ell$. Combine with ⟨2⟩2.

**⟨1⟩2.** The assertions on $f$ and $p_j$ hold.

**Proof.** By convexity $\ell_j$ lies above the line through its first two entries for $j$ after these entries. Thus the nonincreasing sequence $\ell_j/(bj)$ has finite limit $f$. It follows that $p_j\ge0$, that $p_j$ is convex and that $p_j/j\to0$. A strictly positive increment of $p_j$ would persist at every later index by convexity, contradicting this limit. Hence $p_j$ is nonincreasing.

**⟨1⟩3.** Suppose $j p_j$ is unbounded. Fix any integer $L\ge2$. There are sequences $j\to\infty$ and integers $h\ge1$ with $j-Lh\to\infty$ for which
$$
 B_1\longrightarrow\infty,\qquad
 0\le B_L-LB_1\longrightarrow0,\qquad
 B_t=b[jp_{j-th}-(j-th)p_j]\quad(t=1,L).
 \tag{3}
$$

> **⟨2⟩1.** There are arbitrarily large $N$ with $A=Np_N=\max_{j_0\le i\le N}i p_i\to\infty$. Along these indices let $h=\lfloor N A^{-2/3}\rfloor$. Then $h\to\infty$, $h/N\to0$, $h p_N\to\infty$ and $h^2p_N/N\to0$.
>
> **Proof.** Take successive record highs. By ⟨1⟩2, $A\le Np_{j_0}$, so $N A^{-2/3}\to\infty$ and flooring changes it by a vanishing relative amount. The other three quantities are asymptotic to $A^{-2/3},A^{1/3},A^{-1/3}$, respectively.
>
> **⟨2⟩2.** Write $d_i'=p_{i-1}-p_i$ for $i>j_0$. Then $d_i'\ge d_{i+1}'\ge0$, and $d_{\lceil N/2\rceil}'\le 32p_N/N$ for large $N$.
>
> **Proof.** Monotonicity is ⟨1⟩2. With $k=\lceil N/4\rceil\ge j_0$ the record property gives $p_k\le4p_N$. At least $N/8$ indices from $k+1$ through $\lceil N/2\rceil$ have $d_i'\ge d_{\lceil N/2\rceil}'$ and their sum is at most $p_k$.
>
> **⟨2⟩3.** For large such $N$ there exists $j\in[\lceil3N/4\rceil,N]$ with
> $$
> d_{j-Lh+1}'-d_j'\le 128\,Lh\,p_N/N^2 .
> $$
>
> **Proof.** By ⟨2⟩1 all the displayed indices exceed $N/2$. Sum the left side over the permitted $j$, expanding each difference into nonnegative decrements $d_i'-d_{i+1}'$. Each decrement occurs at most $Lh$ times, and their sum over $i\ge\lceil N/2\rceil$ is at most $32p_N/N$ by ⟨2⟩2. There are at least $N/4$ choices of $j$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Take $j$ as in ⟨2⟩3. Then $B_1\ge b h p_j\ge b h p_N\to\infty$. By convexity,
> $$
> \begin{aligned}
> 0\le B_L-LB_1
> &= b j\big((p_{j-Lh}-p_j)-L(p_{j-h}-p_j)\big)\\
> &\le b j Lh (d_{j-Lh+1}'-d_j')
> \le 128 b L^2 h^2 p_N/N\longrightarrow0
> \end{aligned}
> $$
> by ⟨2⟩1 and ⟨2⟩3. Also $j-Lh\to\infty$.

**⟨1⟩4.** Under the same unboundedness assumption (2) holds.

> **⟨2⟩1.** If $\limsup q_n(n)<\infty$, choose $B<\infty$ bounding $q_n(n)$ over the full progression. At $n=bj$, $m_t=b(j-th)$ from (3), set $r_n(m)=q_n(m)-1$. Then
> $$
> r_n(m_1)\ge \mathcal D^{-1}e^{B_1}-1,\qquad
> r_n(m_L)\le B e^{B_L}.
> $$
>
> **Proof.** The difference $n\Lambda_{m_t}-m_t\Lambda_n$ is $B_t$. Use (1) and $1\le Q_{m_t}(n)\le Q_{m_t}(m_t)=\mathcal D q_{m_t}(m_t)$, since $m_t\le n$.
>
> **⟨2⟩2.** For fixed $L$ one has $\limsup_n r_n(n)\ge \mathcal D^{-L/(L-1)} B^{-1/(L-1)}$.
>
> **Proof.** Remove one unit maximum from the trace, possible by PR151 VR0(ii). Then $r_n(m)$ is a nonnegative sum of powers. As $m_1=((L-1)n+m_L)/L$, Hölder gives
> $$
> r_n(n)^{L-1}r_n(m_L)\ge r_n(m_1)^L.
> $$
> For large indices $r_n(m_1)>0$ by ⟨2⟩1. Hence on the sequence in (3),
> $$
> r_n(n)^{L-1}\ge \mathcal D^{-L} B^{-1}
>       (1-\mathcal D e^{-B_1})^L e^{LB_1-B_L}.
> $$
> Send $N\to\infty$ through the record highs of ⟨1⟩3.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The full $\limsup$ is independent of $L$, even though the chosen sequence may depend on $L$. Send $L\to\infty$ in ⟨2⟩2. An infinite upper limit of $q_n(n)$ already gives (2).

**⟨1⟩5. QED.**

**Proof.** Unbounded $n(\Lambda_n-fn)$ means unbounded $j p_j$, so (2) follows by ⟨1⟩4. If the upper limit is strictly below $1+1/\mathcal D$, write $M_*=\sup n(\Lambda_n-fn)<\infty$. Then $0\le 2n\Lambda_n-n\Lambda_{2n}\le 2 M_*$ by PR151 VR0(iii) and ⟨1⟩2. By [PR151 VR3(i)](../vacuum-return/doubling.md#1-the-inequality),
$$
 1+\varepsilon_{2n}=\exp(2n\Lambda_n-n\Lambda_{2n})\,q_n(2n)
 \le e^{2M_*}\sup_{m\in\mathcal N} q_m(m).
$$
This covers all of $2\mathcal N$. Finally $1+1/\mathcal D<2$. Thus eventually the sum of all normalised $n$th powers in the unit puncture apart from one maximum is at most some fixed $\rho<1$. Every other positive eigenvalue $\mu$ there obeys $n\log(\lambda_n/\mu)\ge-\log\rho$.

**Why a full progression.** The proof needs the sizes $bj$, $b(j-h)$ and $b(j-Lh)$ with $h/j\to0$. A doubling orbit contains no such triples. The restriction is also needed for the statement. The [addition P2](additions.md#p2-the-square-test-fails-on-one-doubling-orbit) gives, for every $\mathcal C$, engineered data (F) on one doubling orbit with $f=0$, $q_n(n)\to1$ and unbounded excess. It comes from no local rule, and it does not show that a progression is the only possible set of sizes. S does not depend on it.

**The converse is not claimed.** An excess that is bounded does not force $\limsup q_n(n)<1+1/\mathcal D$.

## 2. Sharpness when a fixed involution implements the turn

**Named inputs.** As in §1, fix an arbitrary $\mathcal C$. Choose $u$ symmetrically self-dual with $u^2$ generating and containing $1$, as in [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer). Write $d=d_u$ and let $R:1\to u^2$ be the standard cup. Then $d>1$. Indeed $d=1$ and $1\subset u^2$ give $u^2\cong1$, which generates only the trivial category, against $\mathcal D>1$. Use [PR151 VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) for the checkerboard geometry, [A1 §§1–2](../../annulus-lattice.md) for the seam, A52.1 for the turn of a diagram with arbitrary coupons, and the finite multiplicity identity
$$
 \sum_p d_p \dim\operatorname{Hom}(a_p,V)=\mathcal D d_V
 \quad(V\in\mathcal C),
$$
which is [A73.2 ⟨1⟩3 ⟨2⟩2](../../turned-components.md#2-how-many-different-labels-see-the-vacuum) extended by additivity, as used in [PR155.0 ⟨1⟩6](../finite-return-rank/README.md#1-complete-two-way-presentations). Use all even $n,m\ge4$. For an isometry $\iota_j:u\to v=u\oplus u$ onto copy $j=0,1$, let $P_j=\iota_j\iota_j^*$, $R_j=(\iota_j\otimes\iota_j)R$. Use the cup $R_0+R_1$ on $v$, and let $U=\iota_0\iota_1^*+\iota_1\iota_0^*$. Put
$$
 F^\sharp=P_0\otimes P_0+R_1R_1^*\in\operatorname{End}(vv).
$$
Form $T^\sharp_{p,n}$ with this single gate and the same two-layer sandwich as in PR151 VR0(iv), on $\operatorname{Hom}(a_p,v^{2n})$.

**Output T.** $F^\sharp\ge0$, $S(F^\sharp)=(U\otimes U) F^\sharp(U\otimes U)^*\ge0$ and $S(F^\sharp)\ne F^\sharp$. The positive transfers satisfy PR151 data (F) on the even sizes at least four, including the exact turn in all punctures. Their joint maximum is simple, in the unit puncture, with a strictly positive gap in logarithmic units independent of $n$. They satisfy, for every fixed $K=2^J$, $J\ge1$,
$$
\begin{gathered}
 \lambda_n=d^2,\quad f=0,\quad n(\Lambda_n-fn)=2n\log d,\qquad
 q_n(n)\longrightarrow 1+1/\mathcal D,\\
 \pi_n(K)=\frac{Z_1(2Kn,n)}{\mathcal D Z_1(Kn,n)^2}\longrightarrow1,\qquad
 1+\varepsilon_n\sim d^n\quad(n/2\ \text{an allowed size}).
 \tag{4}
\end{gathered}
$$
In particular the ratio alone does not give (Heat) for data (F), even if realised by one local checkerboard with the turn implemented by a fixed involution. This proves sharpness of the constant in (2) in this larger class.

**⟨1⟩1.** The two summands of $F^\sharp$ have the asserted turn properties in combination. The closed traces obey the exact turn without relabelling punctures.

**Proof.** The cup $R_0+R_1$ is symmetric and standard by [PR140.2 ⟨1⟩1](../gap-heat/README.md#3-doubling-the-strand). By PR140.2 ⟨1⟩2 and the values $S(1)=RR^*$, $S(RR^*)=1$ of [A24.1](../../turned-strip.md#1-the-cut), $S(P_j\otimes P_j)=R_jR_j^*$ and $S(R_jR_j^*)=P_j\otimes P_j$. Thus $S(F^\sharp)$ is positive and is the simultaneous conjugate by $U$. On the first homogeneous pair $I$ and $RR^*$ differ because $d>1$ and $(RR^*)^2=dRR^*$. The checkerboard rotation in PR151 VR0(iv) replaces the coupon by its turn at each vertex. Simultaneous conjugation by $U^{\otimes 2m}$ conjugates each layer in the rotated annulus, including the seam by naturality of the crossing and A1 item 2. It acts by postcomposition and preserves $p$. The operator traces are unchanged. Apply A52.1.

**⟨1⟩2.** On the direct sum indexed by the two copies of $u$ at each site, only the two homogeneous words can have nonzero transfer. On them the two gates reduce to $I$ and $RR^*$ respectively.

**Proof.** Insert $P_0+P_1=I$ on each letter. Both local terms preserve the two copy indices, and mixed pairs are killed. The wrapped gate has the same property by A1 §§1–2, the cup transpose identity and naturality at the inclusions, as in PR140.2 ⟨1⟩4. The square roots likewise preserve these summands. A nonzero word must have equal indices across every pair in both matchings. The two sets of matching edges together form one connected circle.

**⟨1⟩3.** Write $h_p(n)=\dim\operatorname{Hom}(a_p,u^{2n})$ and let $B_p(n,m)$ be the trace from the second homogeneous word. Then
$$
 Z_p(n,m)=h_p(n)+B_p(n,m),\quad
 B_1(n,m)=d^{2m},\quad
 \sum_p d_p B_p(n,m)=\mathcal D h_1(m).
 \tag{5}
$$

**Proof.** The first homogeneous transfer is the identity by ⟨1⟩2. A52.1 applied to that checkerboard alone turns the identity gate into $RR^*$, and turning the latter gives back the identity. Use the first row $C_{1p}=d_p/\mathcal D$ in each direction and the finite multiplicity identity. This also proves nonvanishing at each size.

**⟨1⟩4.** There is $0<\theta<1$ with
$$
 h_1(m)=d^{2m}\big(\mathcal D^{-1}+O(\theta^m)\big).
 \tag{6}
$$

> **⟨2⟩1.** The real matrix $N_{ij}=\dim\operatorname{Hom}(j,i u^2)$ on ordinary simples is symmetric with positive eigenvector $\mathbf v=(d_i)_i$ and eigenvalue $d^2$. Some power $N^r$ has strictly positive entries.
>
> **Proof.** Use rigidity and $u^2=\overline{u^2}$ for symmetry, and additivity and multiplicativity of dimension for the eigenvector. Some $(u^2)^r$ contains all simples by generation and the unit summand. In particular it contains a simple summand of $\bar i j$ for every $i,j$, so $j$ occurs in $i(u^2)^r$ by rigidity.
>
> **⟨2⟩2.** Every eigenvalue on $\mathbf v^\perp$ has modulus strictly less than $d^2$.
>
> **Proof.** Conjugate $N^r/d^{2r}$ by the diagonal matrix of $\mathbf v$, with its inverse on the left. The result is a strictly positive row-stochastic matrix. It contracts the maximum norm, and equality on a real vector of norm one requires that all coordinates equal the same sign of one, by taking a maximising row. Since $N$ is real symmetric its eigenvectors can be taken real, giving the assertion.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The unit diagonal entry of $N^m$ is $h_1(m)$. The contribution from $\mathbf v$ is $d^{2m}v_1^2/\|\mathbf v\|^2=d^{2m}/\mathcal D$. Use ⟨2⟩2 on the orthogonal complement, and any $\theta\in(0,1)$ if $N$ vanishes there.

**⟨1⟩5.** The top and gap assertions hold.

**Proof.** Fix $n$. By (5) the second homogeneous transfer in the unit puncture has largest eigenvalue $d^2$, multiplicity one, and no other positive eigenvalue. Indeed take $m$th roots and then divide the trace by $d^{2m}$ as $m\to\infty$ through even integers. The ratio is identically one. By (5) and (6) the entire positive nonunit trace of this word is $O(\theta^m d^{2m})$ with weights $d_p\ge1$. Taking $m$th roots bounds each nonunit maximum by $\theta d^2$ for the same $\theta$ at every $n$. The first word has only eigenvalue one. This gives a common ratio bound $\max(\theta,d^{-2})<1$ for every remaining eigenvalue.

**⟨1⟩6. QED.**

**Proof.** By ⟨1⟩5 the logarithmic top is constant, giving the bulk statements. By (5),
$$
 q_n(n)=1+d^{-2n}h_1(n),\qquad
 Q_n(m)=\mathcal D\,d^{2(n-m)}+\mathcal D\,d^{-2m}h_1(m).
$$
Use (6) at $m=n,Kn,2Kn,n/2$, now sending $n$ to infinity at each fixed aspect. This gives $Q_n(Kn),Q_n(2Kn)\to1$ and $Q_n(n/2)/\mathcal D\sim d^n$ where defined. By PR151 VR0(i) and VR3(i), $\pi_n(K)=Q_n(2Kn)/Q_n(Kn)^2$ and $1+\varepsilon_n=Q_n(n/2)/\mathcal D$. This proves (4).

**Conjugate turn and literal turn.** The two copies of $u$ are exchanged by the turn of $F^\sharp$. The closed traces cannot see the involution $U$, because it cancels on every edge. The literal condition $S(F)=F$ of the PR151 conjecture is a condition on the face, and $F^\sharp$ violates it. T therefore obstructs arguments that use only the exact turn of closed traces, the locality of this more general checkerboard, or even a fixed unscaled joint gap. It does not obstruct an argument that uses $S(F)=F$. The [addition P3](additions.md#p3-the-literal-companion-of-t) absorbs the involution into a literal face. This changes the traces, and the new record has bounded heat, zero excess and $q_n(n)=2$. So T gives no evidence for or against a heat failure in the literal cone.

## 3. Application and limits

These statements are conditional on a supplied candidate.

- **Finite bulk limit.** For the literal local cone of PR151, nonzero transfers at **every** even size at least four already give a finite $f$ by S with $b=2$, $j_0=2$. A late progression also suffices. The PR151 conjecture asks for nonzero transfers on one orbit only.
- **What the threshold leaves.** If a candidate satisfies the strict square threshold on **all** late even sizes, only the charged exclusion remains for the closed conjecture. The two steps use different sets of sizes. The square bound compares sizes on the full progression. For general data (F) the bound on one doubling orbit alone does not give (Heat), by P2. Whether it does for a strict literal face is left open here. The charged exclusion is needed on one doubling orbit only. For a strict face, hypotheses 1 and 2 of [PR157 E](fold.md#5-a-scale-independent-comparison-if-the-unit-vacuum-sees-a-positive-contribution) then hold on each orbit, the first since $q_n(n/2)\le Q_n(n/2)=\mathcal D(1+\varepsilon_n)$ and the second with $K=1$. Its hypothesis 3 would supply the exclusion and stays unproved.
- **No sign of a nontrivial limit.** The contracting rule of [PR151 VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) has $q_n(n)=1$ at every size, for every $\mathcal C$. It passes the strict test with zero excess and has joint ground weight $\mathcal D$. Nothing here shows that a nontrivial literal face passes, for any $\mathcal D$.
- **Not a necessary condition.** A simple joint ground in every limit does not by itself give the square threshold by any argument here.

**The threshold excludes ordinary conformal limits when $\mathcal D$ is large.** This uses an additional hypothesis on the limit, and its normalisation matters. Suppose that along some sizes $n\to\infty$ the unit levels $n\log(\lambda_n/\mu)$ converge rank by rank to a list that contains, with multiplicity, the spectrum of
$$
 2\pi(L_0+\bar L_0)\quad\text{on}\quad V_c\otimes\bar V_{\bar c},\qquad c,\bar c>0,
$$
with $V_c,\bar V_{\bar c}$ the unitary irreducible Virasoro vacuum modules of positive energy. Thus time is measured in units of the circumference with speed one, an additional normalisation of the time unit. The **two** descendants $L_{-2}\Omega$ and $\bar L_{-2}\Omega$ are nonzero since $c,\bar c>0$. They are independent and both sit at level $4\pi$. By [P1](additions.md#p1-conformal-limits-and-the-threshold)
$$
 \limsup q_n(n)\ge1+2e^{-4\pi}.
$$
If $\mathcal D\ge\frac12e^{4\pi}\approx143\,376$, the premise $\limsup q_n(n)<1+1/\mathcal D$ is then false, already for one such subsequence. This holds for a literal face, an involution face or any other data (F). With only one chiral copy the bound is $1+e^{-4\pi}$ and the range is $\mathcal D\ge e^{4\pi}$. Below the range P1 decides nothing. The factor in the exponent changes if the generator carries a speed $v\ne1$. [P1.1](additions.md#p1-conformal-limits-and-the-threshold) gives $v=1$ from **two** turn laws, that of the limit traces and that of the continuum characters, which are separate hypotheses. The number $\mathcal D$ is unbounded over unitary fusion categories, so the strict square test cannot be the step that proves the heat bound for arbitrary $\mathcal C$ if such limits are the goal. S stays correct. It is its premise that fails. No family with such a limit is exhibited here.

T gives no passing face, no construction of critical dynamics, no estimate on a marked return and no obstruction to the literal PR151 conjecture.
