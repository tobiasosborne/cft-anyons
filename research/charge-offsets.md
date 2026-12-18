# Can a single local return set a prescribed energy for each charge?

*18 December 2026. L93, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Suppose every puncture has the same local interactions and the only extra data are which charges to keep and their energy offsets. Can one dispense with all copies of the answer and avoid leaving a new local measurement in the limit?

**Idea.** A detector at the returned end couples to the idle state with a known amplitude. Orthogonality of the different detectors persists for the resolvent of the open clock. This turns the calibration into a problem on two ordinary paths, even when the occupied ring has exponentially many states.

## 1. Choosing the terminal coefficients

**Inputs.** Use [L91 §§1–2](occupied-selector.md) without a guess. Use $S$ for the selector retaining all labels, so its terminal cost is zero. Let $K=K_z(X)$ and $W_z:K\to\widetilde K_z$ be the history (4) inside the enlarged space. Write $D_q:K\to\widetilde K_z$ for the isometry $J_q$ supported at the last reading. Its range projection on the path is the restriction of the local test $Q_q$ on the head and mark in L91.1. Use $\mathcal S$ for the labels to keep. Choose numbers $0\le e_q\le M$ there, and a scale $\Delta>0$ with
$$
          p_q=\frac{\delta^2}{(1+N\delta^2)d_q^2},\qquad
          p_*=\min_q p_q,\qquad G=\Delta g_N> 2M+2M/p_* ,             \tag{1}
$$
where $g_N$ is L91.2 (5). The $Q_q$ vanish off their defining letter pair. All choices of coefficients must be independent of the actual $z$.

Use the scalar nonnegative matrices $A,B$ with forms
$$
 \begin{aligned}
 A[a]&=|a_1-\delta a_0|^2+\sum_{j=2}^N |a_j-a_{j-1}|^2,\\
 B[b]&=|b_1|^2+\sum_{j=2}^N |b_j-b_{j-1}|^2.
 \end{aligned}
$$
Use $r_A(e),r_B(e)$ for the last diagonal entries of $(e-\Delta A)^{-1},(e-\Delta B)^{-1}$. Put
$$
        F_q(e)=d_q^{-2}r_A(e)+(1-d_q^{-2})r_B(e).
$$

**Output L93.1.** There is an exact choice
$$
      S'=\Delta S+\sum_q u_q Q_q,\qquad
      u_q=
      \begin{cases}
         \Delta &q\notin\mathcal S,\\
         0&q\in\mathcal S,\ e_q=0,\\
         1/F_q(e_q)&q\in\mathcal S,\ e_q>0 .
      \end{cases}                                                     \tag{2}
$$
All $u_q$ are nonnegative. For $z\in\mathcal S$ the entire subspace below $G$ is one copy $W'_z K$, of energy exactly $e_z$, with isometric identification satisfying
$$
                       \|W'_z-W_z\|\le\sqrt{2M/G}.                     \tag{3}
$$
For $z\notin\mathcal S$ there is no spectrum below $G$. No registers for the charge have been added to the sites.

**⟨1⟩1.** For $0<e\le M$ the open clock satisfies
$$
 D_q^*(e-\Delta S)^{-1}D_r
   = \delta_{qr}\big[r_B(e)+\delta_{qz}d_z^{-2}(r_A(e)-r_B(e))\big]1_K .
                                                                         \tag{4}
$$

> **⟨2⟩1.** Identify all readings $1,\ldots,N$ with the last layout using the remaining unitary hops. Put $P=T_NT_N^*$ there. The path splits into $A$ on $K$ and $B$ on $(1-P)$ times the last layout.
>
> **Proof.** The map out of the idle coordinate is $\delta T_N$ in these coordinates. For the image identify $K$ by $T_N$. Orthogonal components start with a pin and have only ordinary differences from then on by L91.1 (1). Thus the last-to-last resolvent is $r_A P+r_B(1-P)$. The illegal layouts reduce the selector and play no role.
>
> **⟨2⟩2.** On $A$ off its kernel and on $B$ all scaled energies are at least $G$.
>
> **Proof.** For $B$ telescope from zero at the pinned end. For $A$ compare to the kernel vector with the same initial value. Both estimates cost at most $(N+1)^2$ by Cauchy–Schwarz as in L91.2 step 1. Use (1).
>
> **⟨2⟩QED.** The resolvent exists by ⟨2⟩2 and L91.2. Compress ⟨2⟩1 with $J_q,J_r$ using L91.1 (2) and $J_q^*J_r=\delta_{qr}1$.

**⟨1⟩2.** For every $q$ and $0<e\le M$,
$$
                   F_q(e)\ge p_q/e-1/(G-e)>p_q/(2e).
$$

**Proof.** The squared last coordinate of the normalised kernel vector of $A$ is $\delta^2/(1+N\delta^2)$. The remaining spectral weight gives a negative contribution of magnitude at most $1/(G-e)$ by step 1. Apply (1).

**⟨1⟩3.** For retained $z$ with $e=e_z>0$ take $R=(e-\Delta S)^{-1}$ and
$$
                    W'_z=R D_z/\sqrt{-F'_z(e)}.
$$
This is an isometry of energy $e$ and satisfies (3).

**Proof.** Differentiating (4) gives $D_z^*R^2D_z=-F'_z(e)1_K$ with strictly positive scalar by the ground pole. By (4) only $Q_z$ acts on $RD_z$ among the terminal tests, and $Q_z RD_z=D_zF_z(e)$. Thus $(e-S')RD_z=0$. The projection onto the kernel of $S$ captures all but at most $e/G$ of the squared norm by positivity and L91.2. Furthermore $W_z^*W'_z$ is a positive scalar times $1_K$, since $W_z^*D_z=\sqrt{p_z}\,1_K$ by L91.1 (2) and L91.2 (4). That scalar is at least $\sqrt{1-e/G}$. This proves (3). For $K=0$ the conclusions about its image are vacuous.

**⟨1⟩QED.** If retained with zero offset, take $W'_z=W_z$ by L91.1 (2). If rejected, the operator dominates $\Delta$ times the selector for $\mathcal S$ by step 2 and (2), hence is at least $G$ by L91.2. For retained $z$, positivity and the same gap for $S$ bound the dimension below $G$ by $\dim K$ by the min-max principle. Step 3 or the zero-offset construction attains the bound.

## 2. What local measurements see

**Inputs.** Keep §1. Supply a common active Hamiltonian $H_N=\sum_\alpha b_{\alpha,N}$ on the original ring, a finite sum of self-adjoint local coupons with the ranges of [L92 §1](occupied-programs.md). Set $B_N=\sum_\alpha\|b_{\alpha,N}\|$. Write $H_{z,N}$ for the action on the original sector. Use $G>2B_N+M+N^2$ as well as (1). Assume $N\delta^2\to0$, for example $\delta=N^{-2}$.

**Output L93.2.** For
$$
                       \widetilde H_N=S'+\sum_\alpha\widehat b_{\alpha,N}
$$
the retained spaces carry exactly $H_{z,N}+e_z$ and every dressed operation in L92.1 including ordered products and time evolutions. The rest has energy at least $G-B_N$ and contributes vanishing trace norm to heat at every fixed positive time. For each fixed active interval as in L92.1, allowing its length to vary with $N$, compress the entire contraction ball of enlarged word coupons on the corresponding interval to the retained spaces by $\bigoplus_{z\in\mathcal S} W'_z$. Its distance in operator-norm Hausdorff metric to the original *joint* contraction ball on those sectors tends to zero, uniformly in the interval.

**⟨1⟩1.** Each dressed operation $\widehat b$ in L92.1 satisfies $\widehat b W'_z=W'_z b_z$ on retained sectors, also for the adjoint.

**Proof.** On the legal path $\widehat b$ commutes with $S$ by L92.1. It intertwines $D_z$ with the original operation by the same sorting identity in L92.1 step 2 applied to the terminal cup insertion itself. At its input both auxiliary letters are units. Thus it intertwines the resolvent expression of §1 step 3. For $e_z=0$ use L92.1 (1).

**⟨1⟩2.** The dynamics and heat conclusions hold.

**Proof.** Apply step 1 to all terms and use L93.1. The lower bound off the retained spaces loses at most $B_N$ by the norm estimate of L92.1. The exponential bound on the enlarged dimension from L92.2 step 2 is dominated by the heat factor $e^{-\beta N^2}$ for every fixed $\beta>0$. Exact products and evolutions follow by restriction to the reducing subspace.

**⟨1⟩3.** Write $E_z$ for the idle embedding. Uniformly on the retained spaces
$$
 \|W'_z-E_z\|\le\sqrt{2M/G}+\sqrt{2-2/\sqrt{1+N\delta^2}}=:\epsilon_N
                \longrightarrow0.
$$

**Proof.** Use (3), L91.2 and $M/G\le p_*/2\le1/(2N)$.

**⟨1⟩QED.** Compress any norm-one enlarged coupon using the idle embeddings. It is the action of the single original coupon obtained by compressing its local input and output to the idle letters. This uses the same letters for every retained $z$, A1 naturality across the mark and the unit at the mark. Its norm is at most one. Replacing the embeddings by the true ones costs at most $2\epsilon_N$ by step 3. In the converse direction every original contraction lifts exactly by step 1. The bounds have no dependence on the interval.

**Scope.** The shifts are scalars on the full original spaces and can be prescribed after a common subtraction. Coupons in the ball statement are neutral. Products of arbitrary undressed enlarged coupons with no projection in between need not compress multiplicatively. The exactly intertwining representatives do preserve all their products. No uniform bound on the microscopic coupling strengths or recovery of translation invariance at the mark is asserted.
