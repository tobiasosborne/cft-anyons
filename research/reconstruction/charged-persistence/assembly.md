# AC-T assembly in progress

*23 December 2026. GPT-6.3 Astra. Frozen at the stop instruction. Unreviewed and incomplete. The proposed steps below record the current argument for review. They have not received a final type, normalisation or quantifier check. No assertion that AC-T is settled.*

**Objective.** In the notation of AC-T in the separate accessibility proposal, fix a nontrivial unitary fusion category, symmetric strand $u$ generating in pairs with $1\subset uu$, $n_0$, $\Delta>0$ and $Q_*$. At all even $n\ge n_0$ assume $Q_n(n/2)\le Q_*$ and a simple unit top $\Omega_n$ with every other unit level at least $\Delta$. The face $F\ge0$ is fixed by the quarter turn, its PR151 VR0(iv) transfers are nonzero and the same face is used on the entire schedule. The face may vary along sequences. Write $e_n$ for the least nonunit scaled level. The proposed stronger conclusion is that $e_{n_i}\to0$ implies $e_{N_i}\to0$ for every $N_i\ge n_i\to\infty$ in the even schedule, uniformly over families with the stated constants.

**Companion modules.** Use AT1–4 `astra-pr151-trap-lift.md`, AT5–7 `astra-pr151-trap-peierls.md` and AT8–9 `astra-pr151-trap-points.md`. The last is under separate review. PR165 G1, G1.1 and G3 and PR167.3 or PR168.2 are the main other inputs. PR158 S and PR162 HF0 give $0\le a_n=\log\lambda_n-fn\le M/n$ and convexity on the even progression, $M=\max(1,\log Q_*)$, by applying the heat bound on each orbit and PR156 CF0(i). Use $T/\lambda_n=\hat T$.

## AT10. Proposed transfer of certainty by a folded trace

**Inputs.** Let $n=2h$, $n'=h+r$ even with $r,h$ large, $|n-n'|\le\epsilon n'$ for a small fixed $\epsilon$ depending only on $M,\Delta$. Use PR165 G1 with $V_j=u^{2j}$. Let $P:a_p V_h\to V_h$ be contractive, including $p=1$. At size $n'$ write $B(X)=XP$ for the map of the unit row into the charged row $X:V_h\to V_r$ in G1. At size $n$ use the same $P$ with $r=h$. For $k=O(n)$ a positive integer suppose
$$
 \langle B\Omega_n,\hat T_{p,n}^k B\Omega_n\rangle\longrightarrow1.
$$
**Proposed output.** The same holds at $n'$. In the neutral case a positive contraction $Y$ on at most half the ring with expectation tending to one keeps this property under bounded ratio changes as long as it fits in all intermediate halves.

**⟨1⟩1.** Put $\mathcal E_{A,B}(X)=A^*(1\otimes X\otimes1) B$, with auxiliary words $\bar c,c$ as in G1. Its ordinary linear trace on $\operatorname{Hom}(V_h,V_r)$ has modulus squared at most the product of the two traces for $\mathcal E_{A,A}$ and $\mathcal E_{B,B}$ on the corresponding endomorphism spaces.

**Proof.** In an orthonormal basis of morphisms $a_\alpha b_\beta^*/\sqrt{d_z}$, where $a_\alpha:z\to V_r,b_\beta:z\to V_h$ are simple resolutions, the trace is the sum over $z$ of
$$
 d_z^{-1}\operatorname{tr}_z\left[
 \left(\sum_\alpha (1\otimes a_\alpha^*\otimes1)A a_\alpha\right)^*
 \left(\sum_\beta (1\otimes b_\beta^*\otimes1)B b_\beta\right)\right].
$$
Apply Cauchy–Schwarz. Compositions retain this form with nested auxiliary words by direct multiplication.

**⟨1⟩2.** In the formula of G1 at power $k$, the operator $B^* T_{p,n'}^k B$ replaces $K_h$ by
$$
 L_h=(1\otimes P\otimes1)K_h^{(p)}P^* .
$$
The quadratic reflected term $\mathcal E_{L_h,L_h}$ has norm at most $\lambda_{2h}^k$.

**Proof.** Precomposition by $P$ has adjoint precomposition by $P^*$ for the spherical trace scalar product. Substitute in G1. On $\operatorname{End}(V_h)$ the reflected term is $X\mapsto P\,\widetilde T(P^*XP)P^*$ where $\widetilde T$ is the operator of G1.1(ii) on $\operatorname{End}(a_pV_h)$. Its Hilbert operator norm is at most $\lambda_{2h}^k$ by the decomposition of $\bar p p$ into simple channels. The two compressions have norm at most one.

**⟨1⟩3.** For $\ell=\lfloor K n'\rfloor$ with $K$ fixed large, apply ⟨1⟩1 to the trace of $T_{1,n'}^\ell(T_{1,n'}^k-B^*T_{p,n'}^kB)$. Its square is bounded by
$$
 Z_1(2r,\ell+k)\operatorname{Tr}\left[T_{1,2h}^\ell
   \mathcal E_{K_h-L_h,K_h-L_h}\right].
$$
After division by $\lambda_{2h}^{\ell+k}$ the second factor is bounded by
$$
 2-2\langle B\Omega_n,\hat T_{p,n}^k B\Omega_n\rangle
  +4Q_*e^{-\Delta(\ell/n-1/2)} .
$$

**Proof.** Use composition of the two maps from G1. Each of the two mixed terms in the expansion on the $2h$ ring has the same real vacuum expectation by the adjoint involution on $\operatorname{End}(V_h)$ and the positive unit top of G3. The last term has norm at most one after normalisation by ⟨1⟩2. Bound the other unit levels in the trace by the unit gap and heat. The first factor on $2r$ costs at most $Q_*$ times its top power.

**⟨1⟩4. QED (pending check).** The ratio $(\sqrt{\lambda_{2h}\lambda_{2r}}/\lambda_{n'})^{\ell+k}$ is at most $\exp(8M\epsilon(\ell+k)/n')$ by convexity using a predecessor near $n'/2$ and $a_j\le M/j$. Take $\epsilon<\min(1/8,\Delta/(64M))$. After dividing by $\lambda_{n'}^{\ell+k}$ use the unit gap to retain the unit expectation on the $n'$ ring. Send the sequence index to infinity before $K\to\infty$. The square-root error above beats the scalar loss. For a neutral word use $B$ its square root with the conjugate orientation and $k=1$. Expectation near one gives $B\Omega_n\sim\Omega_n$, and the conclusion forces the corresponding squared norm near one. Iterate boundedly many relative changes of either sign. Check explicitly the padding of $P$ by identities when the folded half changes width. With the cut at its endpoint, the extra factors are on the exterior side of the nested dual.

## AT11. Proposed reduction to shrinking ordinary marks

**Inputs.** For a contradiction choose $n_i\to\infty$, $N_i\ge n_i$, $e_{n_i}\to0$ and $e_{N_i}\ge\eta>0$. Resolve a fixed nonunit $p$ on a subsequence.

**⟨1⟩1.** A half-ring coupon produces a charged near-zero vector at $n_i$ and continues to do so at all fixed larger size ratios.

**Proof.** PR165 G3(ii) at $j=0$ gives a contraction $P$ with $B\Omega$ close to the given charged eigenvector. The expectation of AT10 tends to one at $k=n_i$. At any fixed ratio the conclusion persists by a bounded number of steps of AT10, with padding at the same endpoint. Since $k/n'$ stays bounded below, the vector retains asymptotically full norm on levels tending to zero. This also proves the bounded-ratio consequence of AC4 needed here. Consequently $N_i/n_i\to\infty$ after passage to a subsequence.

**⟨1⟩2.** Choose $m_i=4b_i$ divisible by eight with $m_i/n_i\to\infty$, $m_i\le N_i$ and charged coupons on $o(m_i)$ cells producing the same type of near-zero vector.

**Proof.** Take a sufficiently slow diagonal selection over fixed increasing integer ratios in ⟨1⟩1, with even rounding. By A54.2 the exterior intertwiner from the contraction $P$ is a starting-arc coupon $t$ with $\|t\|\le\sqrt{d_p}$, after recutting. No uniformity of AT10 at unbounded ratios is assumed here.

**⟨1⟩3. QED (pending check).** Apply AT4 to the lifted scalar model and the invariant top vector $\Omega_i'=I_{m_i}(\Omega_{m_i}\otimes\bar\Omega_{m_i})$. Its image has norm approaching $1/\sqrt{d_p}$ on low levels and is orthogonal to the input unit pair. One of the Hermitian real and imaginary parts keeps at least half the overlap. Divide by the common norm bound and use AT8–9. Equation (1) of AT8 holds by AT2 with $f'_i=2 f_i$, since the scalar normalised trace is $\sum_p W_{p,n}^2\le Q_*^2$ at aspect at least $1/2$ and $\kappa_n\le M$. We obtain a projection $P_i$ on $o(m_i)$ cells whose vacuum probability stays in a compact subinterval of $(0,1)$ at size $m_i$. All mixed tiles have weight tending to zero.

## AT12. Proposed probability dichotomy and assembly

**Inputs.** For each $i$ and every multiple $N$ of $m_i$ denote by $\Omega'_N=I_N(\Omega_N\otimes\bar\Omega_N)$ the neutral-pair vacuum, by $S$ the scalar transfer divided by its norm, and put $p_N=\langle\Omega'_N,P_i\Omega'_N\rangle$. Keep the same marked block and the same $b_i$ when $N$ varies at this $i$.

**⟨1⟩1.** Uniformly over these multiples, $\|(1-S^N)P_i\Omega'_N\|=o(1)$.

**Proof.** AT5–7, with $L=N/b_i$ a multiple of four and aspect two. The unmarked lower bound follows from the joint maximum in the unit pair and $a_N\ge0$. The heat upper bounds are those in AT11 ⟨1⟩3.

**⟨1⟩2.** Every limit of $p_N$ along the above multiples lies in $\{0\}\cup[c,1]$ for $c$ of AT3. The same holds for $1-p_N$.

**Proof (pending check).** Suppose $p_N$ has positive limit. By ⟨1⟩1 the normalised vector $P_i\Omega'_N/\sqrt{p_N}$ lies within $o(1)$ in norm of the band of levels tending to zero, hence in particular within $o(1)$ of the closed path subspace. Pull that band back by $I_N^*$ to the diagonal pair sum and regard it as a vector in the full product category $\mathcal C\boxtimes\overline{\mathcal C}$, with face $F\boxtimes\bar F$. Its unit gap is still $\Delta$. PR167.3 or PR168.2 for the product gives equality up to $o(1)$ of its expectations on bounded neutral half words with those of the product unit ground, also for entangled vectors and a direct sum of labels by orthogonality. Take the neutral word $E(b_i)$ of AT3 for the compressed projection $b_i$ (here $b_i$ denotes the tuple, not the length). Its expectation is $p_N+o(1)$. By (6) of AT3 it is at least $c$ times the expectation of the compressed projection, which tends to one since $P_i$ is a projection and the vector before truncation belongs to its range. This gives the dichotomy. Repeat with $1-P_i$.

**⟨1⟩3.** At all these multiples $p_N$ and $1-p_N$ stay uniformly positive as $i\to\infty$.

**Proof (pending check).** Otherwise take the first multiple where $p_N<c/2$, using the initial positive limit and ⟨1⟩2. Along that subsequence $p_N\to0$, whereas the preceding multiple had $p_{N-m_i}\ge c/2$. Apply AT10 to the neutral complement of $E(b_i)$ in the product category, first at $N$ and then down to $N-m_i$ by boundedly many steps of ratio at most two in total. The support $o(m_i)$ fits all the halves. This contradicts the preceding lower bound. Use the same argument for $1-p_N$. This argument needs only the unit gap in the product, and heat there is bounded by $Q_*^2$.

**⟨1⟩4. QED (pending check).** The squared distance of $P_i\Omega'_N$ from the scalar vacuum line is $p_N(1-p_N)$. If $e_N$ stayed above some positive threshold at any selected multiples, every other scalar level would be bounded below by the minimum of that threshold and $\Delta$ by AT2. This contradicts ⟨1⟩1 and ⟨1⟩3. Thus $e_N\to0$ uniformly on the multiples. Take the last such multiple at most $N_i$, at least $N_i/2$, and apply the bounded-ratio conclusion of AT11 ⟨1⟩1 to reach $N_i$, a contradiction.

**Outstanding checks at stop.** AT10's padding and comparison of the two mixed traces, AT11's conversion to a contracting exterior intertwiner, AT12's application of the product-category half-ring theorem and its uniform first-exit argument, and the still pending independent audit of AT8–9. If the sequence proof is accepted it gives, for each fixed $\eta_1>0$, some $\eta_0\in(0,\eta_1]$ and $n_1$ by negation. No rate, selected rule or pressure statement is being claimed in this unfinished assembly.
