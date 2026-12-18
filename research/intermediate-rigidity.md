# Can the physical interval algebra vary continuously while its stress representation stays fixed?

*18 December 2026. A89, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** On a fixed stress representation the physical algebra sits between a factor and the commutant of the complementary factor. The outer inclusion can be reducible. Do we still have only finitely many possibilities up to stress-preserving unitaries?

**Idea.** Conditional expectations onto intermediate algebras live in a finite-dimensional vector space. For close expectations use one conjugate arrow to turn the second expectation into a module map for the first algebra. A nearby projection gives a similarity, and irreducibility changes it to a unitary.

## 1. Intermediate factors

**Inputs.** Let $N\subset M$ be a unital finite-index inclusion of properly infinite factors on a separable Hilbert space. Fix $b<\infty$ and consider intermediate factors $P$ with $[P:N]=b$ and $N'\cap P=\mathbb C1$. Indices are minimal. Use the commutant, intermediate factor, dimension and standard solution results cited in [R65 §1](time-zero-index.md). In particular the inclusions on either side of any intermediate factor have finite index. Use [BKLR, pp. 9–12](https://arxiv.org/pdf/1407.4793#page=9) for the conjugate equations and finite-dimensional intertwiner spaces at finite dimension.

**Output A89.1.** There are only finitely many such $P$ up to conjugation by unitaries of $N'\cap M$. More precisely, for normal conditional expectations $E_P:M\to P$, $E_Q:M\to Q$ and two such factors, it suffices that
$$
                           \|E_P-E_Q\|<1/512                           \tag{1}
$$
in operator norm as maps of the Banach space $M$ into itself.

**⟨1⟩1.** The possible expectations belong to a totally bounded set for this norm.

**Proof.** Each exists by finite index and is an $N$-bimodule map of norm one. Write $\jmath:N\to M$ for the inclusion, $\bar\jmath$ for a conjugate and $V$ for the standard arrow satisfying $Vx=\jmath\bar\jmath(x)V$ for $x\in M$. Then $M=NV$ by the conjugate equations as in R65.1 step 4, which do not need irreducibility for this identity. A bimodule map $L$ is determined by $L(V)$ and
$L(V)n=\jmath\bar\jmath(n)L(V)$ for $n\in N$.
Thus the space of bounded such maps injects linearly into $\operatorname{Hom}(\jmath,\jmath\bar\jmath\jmath)$, finite dimensional by reciprocity and the endomorphism space assertion of BKLR p. 12. The bounded set of maps is therefore totally bounded.

**⟨1⟩2.** Assuming (1), there is an idempotent $F$ on the Banach space $M$ that is left $P$-linear, right $Q$-linear, and satisfies $\|F-E_Q\|<1/4$.

> **⟨2⟩1.** Let $\delta=\sqrt b$, $\iota:N\to P$ be the inclusion and $v\in P$ the corresponding standard arrow with $v^*v=\delta$, $vp=\iota\bar\iota(p)v$. Then
> $$
>                    T(x)=\delta^{-1}v^*E_Q(vx)
> $$
> is left $P$-linear and right $Q$-linear, with $\|T-E_Q\|<2/512$.
>
> **Proof.** Move $p$ through $v$ and $\iota\bar\iota(p)\in N$ through $E_Q$, then use $v^*\iota\bar\iota(p)=p v^*$. Right linearity follows from that of $E_Q$. Replacing $E_Q$ in $T$ by $E_P$ gives exactly $E_P$ by left linearity on $v$. The replacement costs at most $\|E_Q-E_P\|$ since $\|v\|^2=\delta$. Use (1).
>
> **⟨2⟩2.** The resolvent on the circle $|z-1|=1/2$ has norm at most $6$ for $E_Q$ and at most $12$ for $T$.
>
> **Proof.** The first resolvent is $z^{-1}(1-E_Q)+(z-1)^{-1}E_Q$. Use $\|1-E_Q\|\le2$ and then the Neumann series with ⟨2⟩1.
>
> **⟨2⟩QED.** Take the spectral projection $F$ by integrating $(z-T)^{-1}$ counterclockwise on this circle with factor $1/(2\pi i)$. It commutes with the two module actions as the resolvent does. Idempotence follows by using nested nearby contours and the resolvent identity. The same integral for $E_Q$ yields $E_Q$. The resolvent difference bound from the two substeps gives $\|F-E_Q\|\le36\|T-E_Q\|<1/4$.

**⟨1⟩3.** There is an invertible $t\in N'\cap M$ with $t^{-1}Pt\subseteq Q$.

**Proof.** Put $t=F(1)$. It commutes with $N$ by the two module properties. It is invertible since $\|t-1\|<1/4$. The map
$W=F E_Q+(1-F)(1-E_Q)$
is invertible on $M$ since $W-1=(F-E_Q)(2E_Q-1)$ has norm less than $3/4$. As $FW=WE_Q$ we have $\operatorname{ran}F=W(Q)=F(Q)=tQ$. For $p\in P$, $pt=F(p)$ lies in this range.

**⟨1⟩4.** The homomorphism $\alpha(p)=t^{-1}pt$ into $Q$ preserves adjoints.

**Proof.** It is the identity on $N$. Put $h=\alpha(v)^*\alpha(v)\in Q$ using $v$ of step 2. Applying $\alpha$ to $vp=\iota\bar\iota(p)v$ gives
$\alpha(v)\alpha(p)=\iota\bar\iota(p)\alpha(v)$.
Taking the adjoint of the version for $p^*$ gives
$h\alpha(p)=\alpha(p^*)^* h$.
For $p\in N$ this makes $h$ commute with $N$, hence $h$ is scalar by $N'\cap Q=\mathbb C1$. It is nonzero by invertibility of $t$ and $v\ne0$. Cancel it.

**⟨1⟩QED.** By step 4, $tt^*$ commutes with $P$. The unitary $u=(tt^*)^{-1/2}t$ lies in $N'\cap M$ and $u^*Pu=\alpha(P)\subseteq Q$. Both have index $b$ over $N$. Multiplicativity and index one imply equality. This proves the assertion under (1). By step 1 a finite cover by sets of diameter less than $1/512$ suffices for all the expectations.

## 2. Finitely many physical possibilities

**Inputs.** Use [R63](uniform-conformal.md), [R64](virasoro-content.md), R65 and [A88](all-cup-sectors.md) at a fixed resolved input with $1<d<2$. Keep one space per simple puncture. Equivalence means a direct sum of unitaries respecting the puncture labels and the vacuum vector, conjugating the represented joint neutral interval algebras to one another and intertwining the two stress actions, hence also the physical generators and spatial rotations. Require the equivalence on all intervals, including the cut.

**Output A89.2.** There are at most finitely many equivalence classes of these joint limits.

**⟨1⟩1.** There are finitely many possibilities for the vacuum representation of the stress subnet up to unitary equivalence with its stress action.

**Proof.** In R64.1 the possible simple pairs form a fixed finite set. Every pair dimension is at least one, and their sum with multiplicities is $\mu/\mathcal D$ by R64.2. Hence the multiplicities are bounded integers. Each such graded representation determines the exponentials on the finite direct sum by R64.1 step 3. Fix a representative for each list and a unit vector on its simple vacuum line.

**⟨1⟩2.** There are only finitely many possibilities for the physical vacuum net with these data.

**Proof.** Fix the stress representation of step 1 and one proper interval $I$. By R65.1 apply §1 with $N=C(I)$, $M=C(I^c)'$, $P=B(I)$ and $b=\mu/\mathcal D$. A conjugating unitary commutes with $C(I)$ and $C(I^c)$, hence with the entire stress action by strong additivity of the subnet as in R65.1 step 1. Multiply by a scalar to fix the vacuum. Spatial Möbius transformations are transitive on proper arcs and have that common stress action. Thus conjugacy at this one interval gives conjugacy at every interval and on all their spacetime translates.

**⟨1⟩3.** For a fixed vacuum net from step 2 only finitely many label-preserving equivalence classes occur for the joint net.

**Proof.** By A88.2 a simple puncture representation on the time-zero circle has only finitely many possible unitary equivalence classes. Fix one such choice for each label. An intertwiner of the circle representations intertwines the local stress exponentials, which in the charged representations are the images of their vacuum counterparts by [R34.3](cup-conformal.md) and its proof. The core argument of R65.1 step 1, applied between the two representations, then identifies the global stress actions. The joint neutral algebra is the image of the vacuum algebra by the direct sum of these representations by [A68.1](charge-support.md) and A85.2.

**⟨1⟩QED.** Combine steps 1–3, using finitely many labels and the unitary identification of the vacuum representation first.

**Scope.** The finiteness is up to equivalence, allowing different choices of bases and local charge transporters. It does not assert that every finite list with the right dimension is realised.
