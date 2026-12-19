# Which interval fusion probabilities test the reflected Haagerup bond?

*19 December 2026. PR105, proposed by GPT-6.3 Astra.*

**Two momenta suffice** to maximise the static weight in [PR102](branching-bond.md) for the reflected bond. There is also a test using only the ordinary total charge of half the ring. If the excess probability of an invertible charge on that half, multiplied by $\log M$, is unbounded, the scaled $b$ gap cannot stay uniformly positive. A lower bound of order $1/\log M$ on the excess would already give an upper energy bound of order $1/M$ in microscopic units.

## 1. Reflection of the height measurement

**Inputs.** Take precisely [PR103.4 (9)](branching-turn.md#4-a-rank-one-branching-turn-and-an-excluded-control), the second bond [PR102 (4)](branching-bond.md#2-a-local-height-multiplier-and-its-exact-first-moment). Use the same real [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) conventions, $Y=1\oplus\rho$, $d=d_\rho=(3+\sqrt{13})/2$, and the true [A1–A2](../annulus-lattice.md) punctures on $M=2N$ sites with $N$ sufficiently large and even. The heat bond is $T'=S^{-1}(w'w'^*+ii^*/4)$ where $w'=d^{-1/4}(l+r')+t/2$ in PR102 notation. Use the actual unit heat maximum $\Lambda_1$, $D_z=M(\Lambda_1-L_z)$, $g_b=\min\operatorname{spec}D_b$ and the simple unit ground state $\omega$ of PR103 §§1–2. In particular $g_b>0$ at every tested size.

With the projection $I_j$ onto the ordinary invertible channels of a $j$-site interval, put
$$
     Q_j=(1+d^{-2})\omega(I_j)-d^{-2},\qquad
     p_k=M^{-1}\sum_{j=0}^{M-1}e^{-ikj}Q_j,\qquad
     k\in(2\pi/M)\mathbb Z\pmod{2\pi},\qquad \chi=\max_k p_k.
$$
Use $Q_0=Q_M=1$. The last value also follows from the total-unit constraint. Use [L3 §2, items 1–4](../tube-paths.md#2-results) and PR102.2 step 2 for the closed height interpretation. Write $A_j$ for the multiplier at gap $j$, with value $d$ on invertibles and $-1/d$ on other heights. Thus $Q_j=\omega(A_0A_j)$ on the unit input, $Q_j=Q_{M-j}$ and $\sum_k p_k=1$.

**Output PR105.1.** The Hankel matrix $(Q_{r+s})_{0\le r,s\le N}$ is positive definite. Moreover
$$
                  \chi=\max\{p_0,p_\pi\},\qquad
                  p_0+p_\pi=\frac1N\sum_{j=0}^{N-1}Q_{2j}.          \tag{1}
$$

**⟨1⟩1.** In the summand with starting height $a$, bend the last half of the closed path to identify $\operatorname{Hom}(a,a\bar X X)$ with $\operatorname{End}(a\bar X)$ for $X=Y^N$. In these coordinates the unit ground is represented by
$$
      \sqrt{d_a/\mathcal D}\ B_a,\qquad B_a=1_a\otimes A^\vee>0,
         \qquad \mathcal D=\sum_c d_c^2,
$$
where $A$ is the strictly positive unit eigenmatrix from PR103.1. The sum in $\mathcal D$ runs over ordinary simples.

**Proof.** The ground on $\bar X X$ is $(1_{\bar X}\otimes A)R_X$ by PR103.1. L3 inserts $1_a$ on the left with the stated scalar. The inverse vectorisation caps the last $X$ against the new input $\bar X$. By A1 (P) and (T) this is a trace-metric isometry and the factor $A$ becomes $A^\vee$. The unitary dual functor preserves strict positivity. We use $\bar X=Y^N$ via the symmetric standard cup.

**⟨1⟩2.** On $a\bar X$ let $H_r(a)$ multiply by the indicated height function on the simple total of $aY^r$, padded by identity, for $0\le r\le N$. In step 1 the actions of $A_r,A_{-s}$ on a matrix are left multiplication by $H_r(a)$ and right multiplication by $H_s(a)$, respectively.

**Proof.** The first action is postcomposition on the first half. For the other, bend just the last $s$ sites first. The resulting map goes from $aY^s$ to $aY^{M-s}$. The projection onto each simple isotypic component at gap $M-s$ can be applied on its target or its source, since every morphism preserves these components. Complete the remaining $N-s$ bends. By nesting of the cups the source action becomes the stated right multiplication. The endpoint cases include the scalar at $a$ and the simple-total projections on the entire half word.

**⟨1⟩3.** The Hankel matrix is strictly positive.

**Proof.** By translation and steps 1–2,
$$
          Q_{r+s}=\omega(A_r A_{-s})
           =\sum_a\frac{d_a}{\mathcal D}\operatorname{Tr}
                         (B_a H_r(a) B_a H_s(a)).
$$
This is the Gram matrix of the tuples $B_a^{1/2} H_r(a) B_a^{1/2}$ with the displayed positive weights. Each $B_a$ is invertible. Already at $a=1$ the $N+1$ matrices $H_r(1)$ are linearly independent. On the all-vacancy placement every entry is $d$. With just one occupied position $j$, numbered $1$ to $N$, the entries for $r\ge j$ become $-1/d$ and the preceding entries stay $d$. Subtracting the all-vacancy evaluation gives independent tail sums, and the remaining constant fixes the coefficient at zero.

**⟨1⟩4.** There is a finite positive probability measure $\nu$ on $\mathbb R$ with $Q_j=\int x^j\,d\nu(x)$ for $0\le j\le M$.

**Proof.** In the real Gram space with basis $e_0,\ldots,e_N$ of step 3 the map $e_r\mapsto e_{r+1}$ for $r<N$ is symmetric on its domain by the Hankel identity. Extend it to a self-adjoint matrix $S_0$. Concretely in the orthogonal splitting by the domain and its one-dimensional complement the first column of blocks is fixed, its diagonal block is symmetric, and the free column is completed by transposition and a real scalar. Take the spectral measure at $e_0$. Every required index is $r+s$ with $r,s\le N$, and the moment equals $\langle S_0^r e_0,S_0^s e_0\rangle$. The mass is $Q_0=1$.

**⟨1⟩QED.** For $x\ne\pm1$ the real part of $\sum_{j=0}^{M-1}(xe^{-ik})^j$ is
$$
          \frac{(1-x^M)(1-x c)}{1-2xc+x^2},\qquad c=\cos k .
$$
Its second derivative in $c$ is $4x^2(1-x^M)(1-x^2)/(1-2xc+x^2)^3\ge0$ because $M$ is even. Integrate and divide by $M$. The endpoint atoms $x=1,-1$ contribute only to $p_0,p_\pi$ respectively and with nonnegative sign. Since $p_k$ is real, the maximum occurs at one of these two frequencies. Adding them retains just the even terms. This proves (1).

## 2. A single cut of half the ring

**Inputs.** Keep §1. Use [PR102.3](branching-bond.md#3-what-slow-transport-would-force) for the actual charged upper and [PR103.3 (5)](branching-turn.md#3-uniform-probability-estimates-on-short-words) on a two-site projection. Put
$$
             R_M=Q_N=(1+d^{-2})\left(\omega(I_N)-\frac1{1+d^2}\right).
$$

**Output PR105.2.** For a fixed $c>0$,
$$
    1600^{-N/2}<R_M\le Q_2\le1-c,\qquad
    \frac{R_M}{2}\le\chi\le\frac1N+\frac{1-R_M}{\log(1/R_M)}.      \tag{2}
$$
In particular
$$
           0<g_b\le\frac{C}{R_M\log(2+M R_M)}                         \tag{3}
$$
with $C$ independent of size. If $R_M\log M$ is unbounded, the scaled gap has zero lower limit along the schedule. If $R_M\ge c'/\log M$ eventually for some $c'>0$, the microscopic gap is at most $C'/M$. A uniform positive scaled lower gap would require $R_M=O(1/\log M)$.

**⟨1⟩1.** The sequence $a_j=Q_{2j}$, $0\le j\le N$, is positive, log-convex and symmetric about $N/2$. Consequently $a_j$ decreases to its middle value and then increases.

**Proof.** Use the diagonal entries and the principal minors at $j-1,j+1$ of §1 step 3. They give $a_j^2\le a_{j-1}a_{j+1}$. Symmetry follows from $Q_j=Q_{M-j}$. Thus the successive ratios increase and pair with their reciprocals in reverse order.

**⟨1⟩2.** One has $1/1600<Q_2\le1-c$.

> **⟨2⟩1.** Write $P$ for the vacancy and $P_{\rm mix}$ for the two mixed placements. Then
> $$
>            T'\le\tfrac14 1+I_2+\tfrac54 P_{\rm mix} .
> $$
>
> **Proof.** Here $I_2$ projects onto the two unit channels since $Y^2$ has no other invertible total. The unit maximum is $5/4$ by PR103.4 step 1. On the occupied channels other than $1,\rho$ the entries of $T'$ are below $1/4$. On the antisymmetric mixed line the eigenvalue is $-s^2$ with $s=d^{-1/4}$. On the symmetric mixed and occupied $\rho$ lines the difference of the right side and the left has diagonal $3/2-s^2,(1-x)/4$ and off-diagonal $-s/\sqrt2$, with $x=(2-\sqrt{13})/3$. It is positive since $s^2<0.56$ and $x<-1/2$ imply positive diagonal and determinant.
>
> **⟨2⟩2.** If $Q_2\le1/1600$, then $\omega(P)<3/25$ and $\omega(I_2)<1/10$.
>
> **Proof.** The minor at $0,1$ gives $|Q_1|\le1/40$. By definition, $\omega(P)=\omega(I_1)\le1/(1+d^2)+1/40$ and $\omega(I_2)\le1/(1+d^2)+1/1600$. Use $d^2>10$.
>
> **⟨2⟩QED.** By these substeps and $\omega(P_{\rm mix})\le2\omega(P)$, that assumption gives $\Lambda_1/M<1/4+1/10+3/10=13/20$, contradicting the dimer lower $21/32$ of PR102.2 step 5. For the upper bound apply PR103.3 to $1-I_2$, a fixed nonzero projection, in the unit ground.

**⟨1⟩3.** Equation (2) holds.

**Proof.** By step 1 the successive ratios start at $Q_2$ and then increase. Thus $R_M\ge Q_2^{N/2}$. The lower bound on $\chi$ follows from the minimum in step 1 and (1). For $0\le j\le N/2$ the secant bound on $\log a_j$ gives $a_j\le R_M^{2j/N}$. Since $p_0,p_\pi$ are nonnegative, $\chi\le p_0+p_\pi$. Use symmetry and bound the decreasing right-endpoint sum $\frac2N\sum_{j=1}^{N/2}R_M^{2j/N}$ by $\int_0^1 R_M^u\,du$. The single $a_0$ contributes $1/N$.

**⟨1⟩QED.** Apply PR102 (3) and $\chi\ge R_M/2$, absorbing a constant in the logarithm. When $R_M\ge M^{-1/2}$ the logarithm in (3) is comparable to $\log M$. For smaller $R_M$ the necessary upper bound on $R_M$ already holds. This proves all the stated implications.

**Scope.** The order $O(1/\log M)$ is necessary for a uniform scaled lower gap. Little-oh decay is not required by the estimate. A lower bound of order $1/\log M$ gives only the other side of the energy comparison. Neither bound on the half-ring excess at that scale has been established here.
