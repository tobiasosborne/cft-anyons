# Can the last light charge leave the vacuum at a much larger size?

*Assignment 06A, 25 December 2026. Proposed proof of AC-T, pending review by a different model. Base revision 9a40c10. All new lemmas and consequences below are proposals.*

The key quantity on the large ring will be the probability $p$ of one ordinary local projection in a specified top vector. We obtain a uniform inequality $p(c-p)\le o(1)$ and the same inequality for $1-p$. A comparison of **neutral** words on adjacent multiples rules out the first jump down to zero. This uses the unit gap in the original problem and its tensor square. The ordinary lifted model need have no gap.

## 1. Statement and inputs

Fix an arbitrary nontrivial unitary fusion category $\mathcal C$, a symmetrically self-dual strand $u$ such that $Y=uu$ contains the unit and generates, an even $n_0\ge4$, $1\le Q_*<\infty$ and $\Delta>0$. Use the spherical conventions of A1 §1. A bar on a categorical word denotes the dual, a bar on a Hilbert space, operator or vector its complex conjugate. Write $a_p$ for the underlying object of a central charge $p$, $d_p$ for its dimension, $V_j=u^{2j}$, $K_{p,n}=\operatorname{Hom}(a_p,V_n)$ with inner product $\operatorname{tr}(X^*Y)$, $\operatorname{tr}$ for spherical trace and $\operatorname{Tr}$ for Hilbert space trace. Suppress unitary associators and the standard identifications of the dual words.

Use one $F\in\operatorname{End}(uu)$, $F\ge0$, $S(F)=F$, and its PR151 VR0(iv) transfers $T_{p,n}=A^{1/2}BA^{1/2}$ with $A$ the layer inside cells, $B$ across cells. Write
$$
 \lambda_n=\max_p\|T_{p,n}\|,\quad \Lambda_n=\log\lambda_n,\quad
 \hat T_{p,n}=T_{p,n}/\lambda_n,\quad
 Q_n(t)=\sum_p d_p\operatorname{Tr}\hat T_{p,n}^{\,t}\quad(t>0)
$$
over simple central charges. Levels are $-n\log\mu$ for eigenvalues $\mu$ of $\hat T$, with infinity for zero or absent levels. Let $e_n$ be the least level among all $p\ne1$.

**Hypotheses (H).** At every even $n\ge n_0$, $\lambda_n>0$, $Q_n(n/2)\le Q_*$ and the unit top is simple, with every other unit level at least $\Delta$. Write $\Omega_n$ for any unit vector on that line.

**Proposed output AC-T.** For every $\eta_1>0$ there exist $0<\eta_0\le\eta_1$ and $n_1\ge n_0$ depending only on the fixed data and $\eta_1$, such that for every such $F$ and every even $N\ge n\ge n_1$,
$$
 e_n(F)\le\eta_0\quad\Longrightarrow\quad e_N(F)\le\eta_1 .
$$
No label is prescribed at $N$. The face may vary along sequences and must stay the same between the two sizes of each comparison.

**Imports.** These are the only repository results needed.

- [A1 §§1–3, A2 item 1](../../../research/annulus-lattice.md) for bends, traces, cyclic motion and words. [A54 §2, A54.2 steps 1–2](../../../research/arc-fields.md) for the finite exterior intertwiner formula.
- [PR151 VR0, §1](../../../research/reconstruction/vacuum-return/closed.md) for the local turn, maximum and doubling. [PR165 §2, G1, G1.1 and G2](../../../research/reconstruction/charged-windows/gap.md) for the two-sided formula, the puncture $\bar p\otimes p$ and the reflected inequality. We derive the needed equal-half polar estimate below without G3's past heat hypothesis.
- [PR155 §1](../../../research/reconstruction/finite-return-rank/README.md) for the convention for $S$.
- [PR181 provenance](../../../research/reviews/reconstruction/charged-persistence/provenance.md), only the accepted parts at the specified SHA-256 hashes. [AT1–4](../../../research/reconstruction/charged-persistence/lift.md) at `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e`, including [AT2 addition R1](../../../research/reviews/reconstruction/charged-persistence/lift-review.md). [AT5–7](../../../research/reconstruction/charged-persistence/contour.md) at `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc`, only on ordinary checkerboards. [AT8–9](../../../research/reconstruction/charged-persistence/points.md) at `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c`, only for the specified small torus and top vector. Section 6 below checks the strip conventions directly. No supplement to AT5–9 or proposed assembly is taken as a theorem.

## 2. Scalar bounds on the full schedule

**Inputs.** (H). Put $M=\max(1,\log Q_*)$, and $Z_p(n,t)=\operatorname{Tr}T_{p,n}^t$.

**Output A.** The top is attained in the unit. There is a finite $f$ for the face with
$$
 a_s=\Lambda_s-fs\ \text{convex and nonincreasing on even }s\ge n_0,\qquad
 0\le a_s\le M/s .
 \tag{1}
$$
For $t$ even, $t\ge\max(32,2n_0)$, $s=2h$ even, $|s-t|\le\epsilon t$, $0<\epsilon\le1/8$, and $2r=2t-s$,
$$
 0\le\log\frac{\sqrt{\lambda_s\lambda_{2r}}}{\lambda_t}
 \le 8M\epsilon/t .
 \tag{2}
$$

**⟨1⟩1.** The turn holds and $\lambda_j=\|T_{1,j}\|$ at every even $j\ge4$.

**Proof.** The local trace identity in PR151 VR0(iv) ⟨1⟩4 and the first row in VR0(i) hold before assuming nonvanishing. A zero direct sum at any such $j$ would imply $\sum_p d_p Z_p(n,j)=\mathcal D Z_1(j,n)=0$ for every even $n\ge4$, contrary to (H), where $\mathcal D=\sum_{x\in\operatorname{Irr}\mathcal C}d_x^2$. Apply VR0(ii).

**⟨1⟩2.** $\Lambda_s$ is convex and its successive slopes tend to a finite $f$ with $\Lambda_s/s\to f$.

**Proof.** For fixed even $l$ the logarithm of $\sum_p d_p Z_p(s,l)=\mathcal D Z_1(l,s)$ is convex in even $s$ by Cauchy–Schwarz on the powers of the positive eigenvalues. Divide by $l$ and let $l\to\infty$ at fixed sizes to obtain convexity. PR151 VR0(iii) bounds $\Lambda_{2^j s}/(2^j s)$ above by $\Lambda_s/s$. Any successive slope is a lower bound for all subsequent slopes, hence bounded above by that same bound by going out along this subsequence. The increasing slopes therefore have a finite limit, as do their Cesàro means.

**⟨1⟩3.** Equation (1) holds for even $s\ge n_0$.

**Proof.** Subtracting $fs$ leaves a convex nonincreasing sequence. By VR0(iii) the ratios along doublings decrease to $f$. Also $\lambda_s^{2s}\le Z_1(s,2s)=\mathcal D^{-1}\lambda_{2s}^{s} Q_{2s}(s)$, whence
$$
 0\le\Lambda_s/s-\Lambda_{2s}/(2s)
 \le \frac{\log Q_*}{2s^2}.
$$
Sum along doublings for $a_s\le 2\log Q_*/(3s)$.

**⟨1⟩4. QED.**

**Proof.** For $j=\min(s,2r)\ge7t/8$ choose even $l\in[t/2,t/2+2)$. Then $j-l\ge t/4$, $a_l\le2M/t$. For $j<t$, convexity bounds $(a_j-a_t)/(t-j)$ by $(a_l-a_j)/(j-l)\le8M/t^2$. The other excess over $a_t$ is nonpositive. This gives (2) by ⟨1⟩3, with lower bound by convexity. For $j=t$ the ratio is one.

## 3. Fixing a charged endpoint during a change of size

**Inputs.** A proper final segment with word $D=V_d$, a central simple $p$ (possibly $1$), and a contraction $P:a_p\bar D\to\bar D$. For an exterior $W=V_{j-d}$ define
$$
 \Phi_D^p(k)=(1_W\otimes\bar R_D^*)(k\otimes1_{\bar D})
 \ \in\operatorname{Hom}(a_p\bar D,W),\qquad k:a_p\to WD .
$$
Define $B_j:K_{1,j}\to K_{p,j}$ by $\Phi_D^p(B_j k)=\Phi_D^1(k)P$.

**Output B.** This is a contractive exterior intertwiner. When a larger final segment $ZD$ with $Z$ a whole-cell word is folded, replace $P$ by $P\otimes1_{\bar Z}$. The resulting map is exactly $B_j$. Recutting to start at $D$ gives a starting endpoint with a coupon $t:a_pD\to D$ of norm at most $\sqrt{d_p}$. For $p=1$ the final-segment action of a neutral word $Y_D$ corresponds to $P=Y_D^\vee$.

**⟨1⟩1.** $\Phi_D^p$ is unitary, and $B_j$ has norm at most one and intertwines the full exterior word algebra.

**Proof.** The inverse is $X\mapsto(X\otimes1_D)(1_{a_p}\otimes R_D)$ by the zigzags, isometric by A1 §1 (P). Right composition by $P$ is contractive since $\operatorname{tr}(P^*X^*XP)=\operatorname{tr}(X^*XPP^*)\le\operatorname{tr}(X^*X)$. Every exterior word in $\operatorname{End}(W)$ acts by left composition in both spaces, by A1–2.

**⟨1⟩2.** Padding acts on the right of $P$.

**Proof.** Write $W=W'Z$. In the order $\overline{ZD}=\bar D\bar Z$ the nested evaluation $\bar R_{ZD}^*=\bar R_Z^*(1_Z\otimes\bar R_D^*\otimes1_{\bar Z})$ gives
$$
 \Phi_{ZD}^p(k)
 =(1_{W'}\otimes\bar R_Z^*)(\Phi_D^p(k)\otimes1_{\bar Z}).
$$
Insert $B_jk$ with $k$ neutral. The result is $\Phi_{ZD}^1(k)(P\otimes1_{\bar Z})$. No puncture crosses $Z$. The same identity permits removing padding, and the neutral word formula follows from A1 §1 (T) at the right cap.

**⟨1⟩3.** In the chart $DW$, the endpoint is $B_p(t)$ of A54.2.

**Proof.** Conjugate the rectangular map by the two unitaries $L_W^p$ on the output and $(L_W^1)^{-1}$ on the input. They take the exterior action to that on the terminal $W$ by A1 items 1–3, preserving the norm bound. A54.2 steps 1–2 now give $B_p(t)k=(t\otimes1_W)(1_{a_p}\otimes k)$ and $\|t\|\le\sqrt{d_p}$. The coupon itself need only be chosen at the size where it is used.

**⟨1⟩4. QED.**

**Proof.** Steps 1–3 prove the assertions. The recuts are whole-cell shifts commuting with the sandwiches by A1–2 applied to their two matchings. The unit line is preserved, so the norms of all spectral projections of the endpoint vector are unchanged.

## 4. A quantitative change of circumference

**Inputs.** Let $s=2h,t=h+r$ obey A (2) and $1\le d\le h$ in B. Use $B_s,B_t$ with the same $D,P$. For $k\ge0$ integral put
$$
 \delta_j=1-\langle B_j\Omega_j,\hat T_{p,j}^{\,k} B_j\Omega_j\rangle
 \quad (j=s,t),\qquad
 R_j(l)=Q_* e^{-\Delta(l/j-1/2)} .
$$
Here and below the zeroth power is the identity even on kernels. The deficits lie in $[0,1]$.

**Output C.** For every integer $l\ge\max(s,t,2r)/2$,
$$
 \delta_t\ \le\ 2R_t(l)+
 e^{8 M\epsilon(l+k)/t}
 \sqrt{Q_*\big(2\delta_s+4R_s(l)\big)} .
 \tag{3}
$$
This uses only (2), a bound $Q_*$ on the **unit** heat at time $j/2$ for the three sizes, and the unit gap and joint maximum as above.

**⟨1⟩1.** There is an ordinary trace Cauchy–Schwarz inequality for reflected maps. For $A:U\to\bar c U c$, $B:V\to\bar c V c$, let
$$
 \mathcal E_{A,B}(X)=A^*(1_{\bar c}\otimes X\otimes1_c)B
 \quad(X\in\operatorname{Hom}(V,U)).
$$
Then $|\operatorname{Tr}\mathcal E_{A,B}|^2\le\operatorname{Tr}\mathcal E_{A,A}\operatorname{Tr}\mathcal E_{B,B}$, and the same pairing works after composition with another such map on the same words.

**Proof.** Resolve the two words into simple summands and then nest the auxiliary objects.

> **⟨2⟩1.** For simple isometry resolutions $(a_\alpha:z\to U)_\alpha$ and $(b_\beta:z\to V)_\beta$ set
> $$
> A_z=\sum_\alpha (1\otimes a_\alpha^*\otimes1)A a_\alpha,\qquad
> B_z=\sum_\beta (1\otimes b_\beta^*\otimes1)B b_\beta .
> $$
> Then $\operatorname{Tr}\mathcal E_{A,B}=\sum_z d_z^{-1}\operatorname{tr}_z(A_z^*B_z)$.
>
> **Proof.** The vectors $a_\alpha b_\beta^*/\sqrt{d_z}$ form an orthonormal basis of the Hom space as $z,\alpha,\beta$ vary. In each diagonal entry use cyclicity to place $b_\beta$ at the right and sum. Empty resolutions give zero summands. Cauchy–Schwarz in this weighted sum gives the bound including nonnegativity on the diagonal.
>
> **⟨2⟩2. QED.**
>
> **Proof.** For $A',B'$ with side object $c'$ the product $\mathcal E_{A',B'}\mathcal E_{A,B}$ has first leg $(1_{\bar c'}\otimes A\otimes1_{c'})A'$ and analogous second leg, with side object $cc'$. This follows by multiplication. Apply ⟨2⟩1 to these legs.

**⟨1⟩2.** Write $P_h=P\otimes1_{\bar Z}$ for $V_h=ZD$. At power $k$, PR165 G1 gives a common side object $c$ and legs $K_a:V_a\to\bar c V_a c$ independent of the opposite width, with
$$
 K_h^{(p)}=(e^p_{\bar c}\otimes1_{V_h c})(1_{a_p}\otimes K_h)
 :a_p V_h\to\bar c a_p V_h c,\qquad
 T_{p,t}^k=\mathcal E_{K_r,K_h^{(p)}}
$$
in the fold of B, where $e^p$ denotes the half-braiding. For $k=0$ take $c=1$ and identity legs. Define
$$
 L_h=(1\otimes P_h\otimes1)K_h^{(p)} P_h^*:V_h\longrightarrow\bar c V_h c .
$$
Then on the unit space at $t$,
$$
 T_{1,t}^k-B_t^*T_{p,t}^k B_t=\mathcal E_{K_r,K_h-L_h}.
 \tag{4}
$$
The same holds at $s$ with $r=h$, and $\|\mathcal E_{L_h,L_h}\|\le\lambda_s^k$ on the spherical Hilbert space $\operatorname{End}(V_h)$.

**Proof.** We compute the rectangular adjoint and then use the double puncture for the diagonal term.

> **⟨2⟩1.** The rectangular adjoint in folded coordinates is $Y\mapsto YP_h^*$.
>
> **Proof.** B ⟨1⟩2 identifies the map as right multiplication by $P_h$, and cyclicity of spherical trace gives the adjoint without any dimension factor. Substitute these two maps in G1 to get (4) at both sizes.
>
> **⟨2⟩2. QED.**
>
> **Proof.** The diagonal map with $L_h$ is
> $$
> X\longmapsto P_h\,\mathcal E_{K_h^{(p)},K_h^{(p)}}(P_h^* X P_h)\,P_h^* .
> $$
> Both outside compressions are contractions for the spherical Hilbert norms by positivity and cyclicity. G1.1(ii) identifies the middle map isometrically with $T_{\bar p\otimes p,s}^k$. Its norm is at most $\lambda_s^k$ by resolving the central object into simples as in PR165 §1. At $k=0$ the middle map is the identity.

**⟨1⟩3.** For $H_j=T_{1,j}^k-B_j^* T_{p,j}^k B_j$,
$$
 |\operatorname{Tr}(T_{1,t}^l H_t)|^2
 \le Z_1(2r,l+k)
 \operatorname{Tr}\!\left(T_{1,s}^l\mathcal E_{K_h-L_h,K_h-L_h}\right).
 \tag{5}
$$

**Proof.** Apply ⟨1⟩1 to the composition in (4) with G1 at power $l$ on the left. The two diagonal products use G1.1(i) at $2r$ and $2h$ respectively. In the first both powers are unmarked, giving the displayed trace. The second trace is real and nonnegative by the diagonal formula of ⟨1⟩1.

**⟨1⟩4.** The second factor in (5) divided by $\lambda_s^{l+k}$ is at most $2\delta_s+4R_s(l)$.

**Proof.** We separate the simple top contribution from the trace on its orthogonal complement.

> **⟨2⟩1.** The mixed traces are exactly equal at $s$.
>
> **Proof.** On $\operatorname{End}(V_h)$ the antiunitary involution $J:X\mapsto X^*$ commutes with $T_{1,s}^l$ by G1.1(i). It takes $\mathcal E_{K_h,L_h}$ to $\mathcal E_{L_h,K_h}$ by conjugation. Thus the two traces with $T_{1,s}^l$ are complex conjugate. The first is real nonnegative since $\mathcal E_{K_h,L_h}=B_s^*T_{p,s}^k B_s\ge0$ by ⟨1⟩2, and the trace of the product of two positive matrices is nonnegative. Also $J$ preserves the simple top line, so the two vacuum entries agree and equal $\lambda_s^k(1-\delta_s)$.
>
> **⟨2⟩2.** The contribution of the vacuum after normalization is at most $2\delta_s$.
>
> **Proof.** Expand the four terms. The $K_h,K_h$ entry gives one. The $L_h,L_h$ entry is at most one by ⟨1⟩2. Subtract the two normalized entries in ⟨2⟩1.
>
> **⟨2⟩3. QED.**
>
> **Proof.** After division by $\lambda_s^k$ each map in the expansion has norm at most one by G1.1(i), ⟨1⟩2 and ⟨2⟩1. The trace of $\hat T_{1,s}^l$ off the top line is at most $R_s(l)$, since each excited eigenvalue contributes the factor at most $e^{-\Delta(l/s-1/2)}$ beyond power $s/2$. Add this error four times to ⟨2⟩2.

**⟨1⟩5. QED.**

**Proof.** The normalized trace $\lambda_t^{-l-k}\operatorname{Tr}(T_{1,t}^l H_t)$ differs from $\delta_t$ by at most $2R_t(l)$ using the same trace tail and $\|\lambda_t^{-k} H_t\|\le2$. The first factor in (5) is at most $Q_*\lambda_{2r}^{l+k}$. Take square roots, insert ⟨1⟩4, and use (2) to get (3).

### Consequences at bounded ratios

**Inputs.** Sequences as above, with faces allowed to vary, even $s,t\to\infty$ and $\max(s/t,t/s)\le A_0$ for fixed $A_0\ge1$. The endpoints $D,P$ may vary with the index. In the neutral case the word may also vary with the index but is held fixed across the sizes under comparison. Assume $d\le\min(s,t)/2$ and $k=O(\min(s,t))$.

**Output D.** $\delta_s\to0$ implies $\delta_t\to0$. For any positive contractive neutral word $Y_D$ with this support, a vacuum expectation tending to zero at $s$ tends to zero at $t$. Both statements are uniform in the sequential sense, including the case $t<s$.

**⟨1⟩1.** One step suffices if $|s-t|\le\epsilon t$ for $\epsilon=\min(1/8,\Delta/(64M))$.

**Proof.** Take $l=Kt$ in (3) with integer $K\ge1$. First take the upper limit along the sequence at fixed $K$. With $k/t\le C_0$ the bound becomes
$$
 2Q_*e^{-\Delta(K-1/2)}
 +2Q_*\exp\!\left(8M\epsilon(K+C_0)
       -\tfrac{\Delta}{2}(K/(1+\epsilon)-1/2)\right).
$$
The coefficient of $K$ in the second exponent is negative. Send $K$ to infinity. This requires no gap in the charged row.

**⟨1⟩2.** A fixed number of steps suffices from $s$ to $t$.

**Proof.** Divide the interval from $s$ to $t$ into $J>2A_0/\epsilon$ equal parts and round to nearest even numbers, keeping the endpoints. Each jump is at most $(\epsilon/2)\min(s,t)+2$, hence eventually small enough in either direction. At each new departure size fold its own last half, using B ⟨1⟩2. At arrival the previous half fits as a proper segment since the old size is less than twice the new one. The distinguished segment $D$ fits every half. Thus the same $B_j$ occurs on both sides of each intermediate size. Induct with ⟨1⟩1 for these $J$ steps.

**⟨1⟩3. QED.**

**Proof.** For the neutral conclusion use $p=1$, $k=0$ and $P=((1-Y_D)^{1/2})^\vee$ in B. Then $\delta_j$ is exactly the vacuum expectation of $Y_D$. Whole-cell translations of the word have the same expectation by simplicity of the unit top and shift covariance. Apply ⟨1⟩2.

## 5. The half estimate and its product version

**Inputs.** An even size $j=2h$ in (H), a central object $w$, a unit vector $X\in K_{w,j}$ and
$$
 \rho=1-\langle X,\hat T_{w,j}^{\,j}X\rangle,\qquad
 g=1-e^{-\Delta}.
$$
Fold the last half as in B, identifying $X:a_w V_h\to V_h$. Use the same letter for a vector and its folded version.

**Output E.** Choose the phase of the unit vacuum so its folded form $H$ is positive. There is a contraction $P:a_w V_h\to V_h$ with
$$
 \|X-HP\|_2\le2\sqrt{\rho/g}.
 \tag{6}
$$
For any neutral contraction $D_0\in\operatorname{End}(V_h)$ on the first half, the expectations of $X$ and the vacuum differ by at most $4\sqrt{\rho/g}$. The latter bound applies on any finite direct sum of central objects represented as separate labelled spaces with diagonal word actions, with $\rho$ computed on the whole unit vector. Only the gap in the unit and the joint maximum are needed at this size.

**⟨1⟩1.** With $A=|X^*|=(XX^*)^{1/2}$ one has $\|A\|_2=1$ and $\langle A,\hat T_{1,j}^{\,j}A\rangle\ge1-2\rho$.

**Proof.** Cyclicity gives the norm. Use PR165 G2 at equal halves with parameter one and power $j$, dividing by $\lambda_j^j$. The second reflected term is at most one, also when $w$ is reducible.

**⟨1⟩2.** A positive $H$ exists and $\|A-H\|_2\le2\sqrt{\rho/g}$.

**Proof.** Apply ⟨1⟩1 to the unit vacuum to see its positive left modulus is a unit top vector. Simplicity gives the phase choice. Now $\zeta=\operatorname{tr}(AH)\in[0,1]$ by positivity and Cauchy–Schwarz. The unit gap bounds the Rayleigh quotient in ⟨1⟩1 by $1-g(1-\zeta^2)$. Thus $\|A-H\|_2^2=2(1-\zeta)\le4\rho/g$.

**⟨1⟩3.** Equation (6) and the one-label comparison follow.

**Proof.** Use the polar decomposition $X=AP$ with $P$ a partial isometry in the indicated Hom space, obtained by resolving into simple blocks. Right multiplication by $P$ is contractive. The first-half expectation is $\operatorname{tr}(D_0 A^2)$ by cyclicity. Subtract $\operatorname{tr}(D_0H^2)$ and use $A^2-H^2=(A-H)A+H(A-H)$ and Cauchy–Schwarz with ⟨1⟩2.

**⟨1⟩4. QED.**

**Proof.** Normalize each nonzero component of a direct sum. The two sides of the comparison before absolute values are averages with weights the squared component norms, since both transfer and neutral word act diagonally. The weighted average of square roots of the component deficits is at most the square root of the total deficit, by Cauchy–Schwarz. Apply ⟨1⟩3.

### Which product vectors are covered?

**Inputs.** Assume (H) in the original category and use even $j\ge n_0$. Take the product category $\mathcal P=\mathcal C\boxtimes\overline{\mathcal C}$, where the second factor has conjugated morphism spaces and structure maps. Write $x^{\mathrm c}$ for the conjugate copy of an object or morphism. Use strand $u\boxtimes u^{\mathrm c}$, face $F\boxtimes F^{\mathrm c}$ and central objects $w_p=p\boxtimes p^{\mathrm c}$ with componentwise crossings. Put
$$
 \mathcal L_j=\bigoplus_p K_{p,j}\otimes\overline{K_{p,j}},\quad
 R_j^{\rm pair}=\bigoplus_p\hat T_{p,j}\otimes\overline{\hat T_{p,j}},\quad
 v_j=\Omega_j\otimes\overline{\Omega_j}.
$$

**Output F.** For any unit vector $y\in\mathcal L_j$, including entangled ones, and any neutral product-category contraction $D_0$ supported in one half,
$$
 |\langle y,D_0 y\rangle-\langle v_j,D_0 v_j\rangle|
 \le 4\sqrt{\big(1-\langle y,(R_j^{\rm pair})^j y\rangle\big)/g}.
 \tag{7}
$$
The neutral comparison D applies to product-category words in $v_j$ with constants $M'=2M$, $Q_*'=Q_*^2$ and the same $\Delta$.

**⟨1⟩1.** The product rule obeys the local input of G1–G2. Its unit space and the indicated charged spaces are the corresponding Hilbert tensor products and their transfers are the tensor products.

**Proof.** The cup, adjoint, turn and recuts are componentwise on external products, so the strand is symmetrically self-dual and the face is positive and self-turned. A sufficiently large common power of $Y$ contains every simple since $1\subset Y$ and it generates. Its product power therefore contains every simple pair. The two half-braidings give natural unitary crossings on each pair and hence on direct sums and summands. On external products the Hom spaces are the tensor products with the product spherical trace. The inside and across layers act factorwise, including at the seam, as do the positive square roots. These identifications are isometric on the whole spaces by linear extension.

**⟨1⟩2.** The product joint maximum is $\lambda_j^2$, its unit top is $v_j$ up to phase with gap at least $\Delta$, and the unit heat at time $j/2$ is at most $Q_*^2$.

**Proof.** The product unit transfer is nonzero at all even $j\ge4$ by A ⟨1⟩1 and ⟨1⟩1 here. Apply PR151 VR0(ii),(iv) in $\mathcal P$ for the maximum. The unit levels add, so the top line is simple and the gap holds at $j\ge n_0$. The unit heat is the square of the original unit heat. Equation (2) holds with doubled constant since the logarithmic maximum doubles.

**⟨1⟩3.** Inequality (7) holds.

**Proof.** Place the support in the first half, translating the chart by a whole number of cells if necessary. This preserves transfer expectations and the product unit line. Apply E to the **entire** vector in each $K_{w_p,j}$, in the product category. In particular its polar decomposition is in the product-category morphism space and involves no choice of product vectors. Apply E ⟨1⟩4 to the displayed direct sum, with each label kept as a separate copy. The word acts separately on these copies. No decomposition of the word into a sum with controlled tensor norms is needed.

**⟨1⟩4. QED.**

**Proof.** Equation (7) follows from ⟨1⟩3. For the neutral conclusion use C–D with the bounds of ⟨1⟩2. That proof uses only unit heat. No classification of all product centre labels is needed.

## 6. Check of the scalar reflection and indices

**Inputs.** An ordinary Hilbert space $V$ with symmetric standard cup, $G\ge0$, $S(G)=G$, and the actual checkerboard cuts of PR181 AT5. Let $X^{cd}_{ab}$ denote the entry with lower legs $a,b$ and upper legs $c,d$, both left to right. In a real cup basis let $\Theta$ conjugate coefficients and reverse the word of basis vectors. Put $X^\sharp=\Theta X\Theta^{-1}$.

**Output G.** The PR155 §1 convention gives
$$
 S(X)^{db}_{ca}=X^{cd}_{ab},\qquad S(X^\sharp)=S(X)^* .
 \tag{8}
$$
The adjoint in the strip reading is spatial reflection with this $\sharp$ on the marks. This gives the corrected index in the first AT5 report. In particular one may use the mirror in AT9 directly in AT5.

**⟨1⟩1.** A real cup basis exists, and (8) holds.

**Proof.** For the lift the cup is from the antiunitary involution of AT2. More generally contraction with the first leg of the symmetric standard cup gives an antiunitary involution by the zigzag and symmetry. Take a real orthonormal basis of its fixed space, which spans $V$ over $\mathbb C$ by splitting a vector into real and imaginary parts. The cup is then $\sum_a e_a\otimes e_a$. In the right cup, left cap formula of PR155 §1, input $(c,a)$ appends $(b,b)$, the middle $X$ receives $(a,b)$ and the cap selects upper left leg $c$, leaving $(d,b)$. Thus the entry of $S(X^\sharp)$ here is $\overline{X^{dc}_{ba}}=\overline{S(X)^{ca}_{db}}$. The order $(bd,ac)$ in the [first contour report, R1](../../../research/reviews/reconstruction/charged-persistence/contour-review.md) reverses both pairs. Equation (8) agrees with the [author’s correction](../../../research/reviews/reconstruction/charged-persistence/author-check.md).

**⟨1⟩2.** The face and its time half gate are fixed by $\sharp$.

**Proof.** By (8), $S(G^\sharp)=S(G)^*=G$. The index permutation is invertible. Conjugation by an antiunitary preserves products and positivity, so $(G^{1/2})^\sharp=G^{1/2}$ by uniqueness of the positive root. This does not require $S(G^{1/2})\ge0$.

**⟨1⟩3.** In the spatial reading a strip with ordinary marks has a matrix whose adjoint is the reflected strip.

**Proof.** We order the boundary legs as in (8) and keep their time labels fixed in the adjoint.

> **⟨2⟩1.** At each across gate on a strip boundary the matrix from the left pair (upper, lower) to the right pair (upper, lower) is $G$.
>
> **Proof.** Expand the gate as $\sum G^{cd}_{ab}|c\rangle\langle a|\otimes |d\rangle\langle b|$. The coefficient from $(c,a)$ to $(d,b)$ is $S(G)^{db}_{ca}=G^{db}_{ca}$ by ⟨1⟩1. It can therefore be split by positive square roots in that reading.
>
> **⟨2⟩2.** For a strip with the boundary gates removed write $K_{\rho,\lambda}$ for its contraction with matrix units of ⟨2⟩1 inserted on its first and last letters, with indices $\lambda$ and $\rho$ respectively at all times. Then $\overline{K_{\rho,\lambda}}=K^{\rm mir}_{\lambda,\rho}$.
>
> **Proof.** Conjugate the time trace on that strip by $\Theta$. This reverses the order of the letters, keeping time order, and interchanges the two lists of matrix units. The interior across matching and inside matching are each reflected into themselves since the strip consists of whole cells. Step ⟨1⟩2 fixes the time half gates adjoining the marks and all full gates. Marks are carried to $\sharp$ at reflected positions. This gives the claimed equality, with no change of the upper/lower ordering in either list.
>
> **⟨2⟩3. QED.**
>
> **Proof.** If the time height is $M_t$ the strip matrix is $H K H$ with $H=(G^{1/2})^{\otimes M_t}$ on those boundary lists. Cyclic matrix multiplication contracts exactly the boundary gates by ⟨2⟩1. Since $H=H^*$, ⟨2⟩2 gives the adjoint rule.

**⟨1⟩4. QED.**

**Proof.** In time the row cuts are at $b/2$ periods from marks for even block length $b$. Adjoint reverses the rows and fixes the Hermitian labels and sandwich. It commutes with the spatial operation since $\sharp$ preserves adjoints. On Hermitian labels $\sharp$ is exactly the cup transpose with positions reversed. Together with ⟨1⟩1–3 this checks the two reflections, including the half gates, within AT5's stated hypotheses.

### Trace inequality used with these strips

The [second AT5 report, §4 F1](../../../research/reviews/reconstruction/charged-persistence/contour-review-2.md) asks for the matrix inequality behind the two reflected products. Here is a finite verification for the exact exponents, allowing interleaved contractions.

**Inputs.** Square complex matrices $C_1,\ldots,C_l$ of one finite size and contractions $D_1,\ldots,D_l$, with $l$ even and positive.

**Output G′.** $|\operatorname{Tr}\prod_{i=1}^l C_iD_i|\le\prod_{i=1}^l(\operatorname{Tr}(C_i C_i^*)^{l/2})^{1/l}$.

**⟨1⟩1.** Put $B=\prod_i C_iD_i$ and denote decreasing singular values by $s_j$. Then $\prod_{j\le k}s_j(B)\le\prod_{j\le k}\prod_i s_j(C_i)$ for each $k$.

**Proof.** The operator norm on the $k$th exterior power is the product of the $k$ largest singular values by singular value decomposition. Apply submultiplicativity there, using $\|D_i\|\le1$.

**⟨1⟩2.** $\sum_j s_j(B)\le\sum_j\prod_i s_j(C_i)$.

**Proof.** Take logarithms of the two decreasing lists compared in ⟨1⟩1, with $\log 0=-\infty$. At each real $t$ the sum of $(x_j-t)_+$ over a decreasing list is the maximum of the prefix sums of $x_j-t$, including the empty sum. The left sum is therefore at most the right one. Integrate against $e^t\,dt$ on the real line, using $\int_{-\infty}^x(x-t)e^t\,dt=e^x$ and zero contribution at $x=-\infty$.

**⟨1⟩3. QED.**

**Proof.** Singular value decomposition bounds $|\operatorname{Tr}B|$ by the left side in ⟨1⟩2. Unless some $C_i=0$, when the result is immediate, normalize each list $s_j(C_i)$ to have sum of $l$th powers one. The product at each $j$ is bounded by the arithmetic mean of the $l$th powers there. Sum and undo normalization, obtaining G′. This covers the spatial and temporal cuts of AT5 with even strip counts and the bound on a marked small square.

## 7. From one light charge to a small scalar mark

**Inputs.** Let $F_i$ satisfy (H) with common constants. Take even $N_i\ge n_i\to\infty$ and a fixed nonunit $p$ with a level $e_i\to0$ at $n_i$. In formulae within one index suppress $i$ on the rule and transfers. Write $S_j$ for the scalar sandwich of AT2, $I_j$ for its isometry from $\mathcal L_j$, $\hat S_j=S_j/\lambda_j^2$, and $\omega_j=I_j v_j$. Choose the same two-edge polar extensions of AT2 for all sizes of a given face.

**Output H.** For any even $t_i\ge n_i$ with $t_i/n_i$ bounded, the lowest level in the same $p$ tends to zero at $t_i$. If $N_i/n_i\to\infty$, there are $m_i=4b_i\le N_i$ with $b_i$ even, $m_i/n_i\to\infty$, and Hermitian contractions on $o(m_i)$ whole scalar cells satisfying AT9 (6) at $m_i$ for $\omega_{m_i}$, with $L=1$ and $\beta=1/(4d_p^2)$.

**⟨1⟩1.** There is an endpoint B on the last $n_i/2$ cells with $\delta_{n_i}\to0$ for $k=n_i$.

**Proof.** At $n_i$ take a unit eigenvector in the indicated level. Apply E (6) to it with $\rho=1-e^{-e_i}$. This gives the contraction $P$ of B with folded $B_{n_i}\Omega_{n_i}$ within $o(1)$ of the eigenvector up to phase. The expectation of the contraction $\hat T^{n_i}$ on these vectors differs by $o(1)$.

**⟨1⟩2.** For $t_i$ as in the first assertion and $\xi_j=B_j\Omega_j$ we have
$$
 1-\langle\xi_{t_i},\hat T_{p,t_i}^{\,t_i}\xi_{t_i}\rangle\to0 .
 \tag{9}
$$

**Proof.** Apply D with $s=n_i$, $t=t_i$, $k=n_i$. The original half fits at all steps and $\|\xi_{t_i}\|\le1$. For $x\in[0,1]$, $1-x^t\le\lceil t/k\rceil(1-x^k)$ by summing a geometric progression. Include the missing mass $1-\|\xi_t\|^2$ in both deficits. The multiplier is bounded, proving (9). The expression subtracted from one is at most the exponential of minus the least $p$ level at $t_i$. This proves the bounded-ratio assertion.

**⟨1⟩3.** If $N_i/n_i\to\infty$, choose $m_i$ as in the output with (9) at $t_i=m_i$.

**Proof.** For each integer $a\ge2$ set $t_i(a)=8\lceil a n_i/8\rceil$. For fixed $a$, by ⟨1⟩2 and the diverging ratio, after some index $i_a$ this is at most $N_i$ and its deficit in (9) at most $1/a$. Make $i_a$ strictly increasing. Use $m_i=t_i(a)$ for $i_a\le i<i_{a+1}$, discarding a finite prefix. In particular (9) uses the **new** time $m_i$ before increasing $a$.

**⟨1⟩4.** On $m_i$ the endpoint gives an ordinary mark $x_i$ supported on $n_i/2=o(m_i)$ cells, of norm at most $d_p^{3/2}$, with
$$
 \left\|\left(\Pi_{[0,1]}-|\omega_{m_i}\rangle\langle\omega_{m_i}|\right)
 x_i\omega_{m_i}\right\|\longrightarrow d_p^{-1/2},
 \tag{10}
$$
where $\Pi_{[0,1]}$ is for scalar levels $-m_i\log\hat S_{m_i}$ on positive eigenvalues.

**Proof.** Apply AT4 to the recut exterior intertwiner from B and test the resulting vector with the power $m_i$.

> **⟨2⟩1.** Recut to start at the charged segment. In this chart $x_i\omega_{m_i}=d_p^{-1/2}I_{m_i}(\xi\otimes\bar\xi)$ for a recut vector $\xi$ satisfying (9).
>
> **Proof.** B ⟨1⟩3 gives a starting coupon $t$ with $\|t\|\le\sqrt{d_p}$. Its input can use the unit vector in the new chart since this only changes a phase. AT4 (8) gives the displayed output and norm bound $\sqrt{d_p}\|t\|^2$. The full scalar output is orthogonal to the unit pair because $p\ne1$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** The norm squared of $\xi\otimes\bar\xi$ tends to one by (9). Its expectation of $(R_{m_i}^{\rm pair})^{m_i}$ tends to one by squaring (9)'s expectation. AT2 (4) transports this expectation exactly. The mass above level one, including the kernel, is bounded by the deficit divided by $1-e^{-1}$. This proves (10).

**⟨1⟩5. QED.**

**Proof.** Write $x_i$ as the sum of its Hermitian real part and $i$ times its Hermitian imaginary part. By (10) at least one retains half the norm there. Divide that part by $d_p^{3/2}$ for the stated $\beta$ at all late indices. The top vector $\omega_j$ is fixed by the cell shift, since the phase on the simple unit line cancels in $v_j$ and AT2 intertwines shifts. Thus one may translate the mark into the middle of a $b_i$ block. Steps 2–4 provide all remaining assertions.

## 8. Uniform stationarity on the multiples

**Inputs.** The diverging-ratio case of H, with $m_i,b_i$ as there. Put $f'_i=2 f_i$, $W=e^{2M}Q_*^2$, $W_*=Q_*^2$.

**Output I.** After a subsequence there are ordinary local projections $P_i$ supported on $o(m_i)$ consecutive cells in one block, and $\tau_i\downarrow0$ (a decreasing majorant is allowed), with
$$
 0<\lim_i\langle\omega_{m_i},P_i\omega_{m_i}\rangle<1,\qquad
 \|(1-\hat S_j^{\,j})P_i\omega_j\|\le\tau_i
 \quad\text{for every }j\in m_i\mathbb N .
 \tag{11}
$$
Here and throughout $\mathbb N$ starts at one. Use the same block contents for every multiple at a fixed index.

**⟨1⟩1.** The scalar gate, top and heat satisfy the hypotheses of AT8–9, and the unmarked hypotheses of AT5 and AT7 uniformly.

**Proof.** AT1–2 give a fixed finite ordinary space and cup, one positive self-turned gate per face, $\|S_j\|=\lambda_j^2$ and $\hat S_j=I_j R_j^{\rm pair} I_j^*$ with zero on the orthogonal complement. Thus for $t\ge j/2$,
$$
 \operatorname{Tr}\hat S_j^t=\sum_p\big(\operatorname{Tr}\hat T_{p,j}^{\,t}\big)^2
 \le Q_*^2 .
$$
Here all $d_p\ge1$. By (1), $\log\|S_j\|\ge f'_i j$ and $e^{-f'_i j^2}\operatorname{Tr} S_j^j\le W$ for every even $j\ge n_0$. The top power alone gives $\operatorname{Tr} S_j^{2j}\ge e^{2 f'_i j^2}$. The normalized bound at $2j$ is $W_*$. The possibly varying rate is the same at every size for each index.

**⟨1⟩2.** AT9 supplies the first part of (11) and three projection labels with mixed tile amplitudes bounded by some $\epsilon_i\to0$ in area normalization on the $m_i$ square.

**Proof.** Apply AT9 §3 with ⟨1⟩1, H and the top vector there. Take $\epsilon_i$ the maximum of $1/i$ and the finitely many absolute normalized mixed amplitudes, discarding finitely many indices so it is at most one. G verifies the strip convention for the mirror permutation. This step uses AT9 only at $m_i$.

**⟨1⟩3.** The second part of (11) holds, uniformly with no bound on $j/m_i$.

**Proof.** Use AT5–7 at $j=L b_i$ with $4\mid L$ and height $2L b_i=2j$. The block length is even and the smaller torus is always the one of ⟨1⟩2. For the three labels take the singleton of the selected projection. With $z_\epsilon=2\cdot3^{16} W^2\epsilon^{1/32}$ one has $4z_{\epsilon_i}<1$ eventually. AT7 (9) gives the squared bound $W_* B(\epsilon_i)/4$, where $B(\epsilon)=\exp(\sum_{a\ge1}128(a+1)^2(4z_\epsilon)^a)-1\to0$ by AT6. The square root, or its decreasing tail supremum, serves as $\tau_i$. No comparison of top probabilities was used.

**⟨1⟩4.** The selected label cannot be moved by the mirror for infinitely many indices.

**Proof.** Suppose a selected label $s$ is moved to $s'\ne s$. On the small square the reflected pattern of the vertical pair $(s,s)$ is constant in time and alternating $s,s'$ in space. This is also the reflected pattern of the mixed horizontal pair $(s,s')$, up to translation, since reflecting that pair reverses order and swaps the labels. Hence every vertical pair $(s,q)$, including $q=s$, has small reflected amplitude. At circumference $m_i$ and height $2m_i$, prescribe only this vertical pair. AT5 (4)–(5) and its unmarked lower bound give a normalized absolute amplitude at most $\epsilon_i^{1/8}$, since all other tiles are empty. Sum over the three possible $q$ using that the projections sum to the identity. This bounds $\operatorname{Tr}(\hat S_{m_i}^{2m_i}P_i)$ by $3W_*\epsilon_i^{1/8}$. Positivity bounds the top probability by that trace, contradicting ⟨1⟩2 along any such subsequence.

**⟨1⟩5. QED.**

**Proof.** Steps 2–3 give (11). Step 4 checks compatibility with mirror exchange. The stationarity estimate also holds for $1-P_i$ since $\hat S_j\omega_j=\omega_j$.

## 9. Keeping both probabilities positive

**Inputs.** I. For $j\in m_i\mathbb N$, write $P=P_i$ or $P=1-P_i$, $\omega=\omega_j$ and $p_j(P)=\langle\omega,P\omega\rangle$. Let $c\in(0,1]$ be the constant of AT3 (6), depending only on $\mathcal C$. Retain $g=1-e^{-\Delta}$.

**Output J.** Uniformly on the multiples and for either choice of $P$, writing $p=p_j(P)$,
$$
 p(c-p)\le 2c\tau_i^2+4\sqrt{\tau_i/g}.
 \tag{12}
$$
In fact, for every sufficiently large $i$ and **every** $j\in m_i\mathbb N$,
$$
 c/2\le p_j(P_i)\le 1-c/2 .
 \tag{13}
$$

**⟨1⟩1.** There is one product-category neutral positive contraction $D_i(P)$ for this choice of $P$ and index $i$, on the marked block of $b_i$ cells, with
$$
 \langle v_j,D_i(P)v_j\rangle=p,\qquad
 D_i(P)|_{\mathcal L_j}\ \ge\ c I_j^*P I_j .
 \tag{14}
$$

**Proof.** For this compression one can use the entire marked block of $b_i=m_i/4$ cells at every $j$, including identity padding. It is proper and fits in every half. Put $X=V_{b_i}$. AT3 gives a positive contraction $b(P)\in\bigoplus_a\operatorname{End}(\bar X a X)$, summing over ordinary simple heights. Its entries come from undoing the same inside-pair polar extensions and retaining the same two endpoint heights, independently of $j$. For $D_i(P)$ take the neutral word for $E b(P)\in\operatorname{End}(\bar X)\otimes\operatorname{End}(X)$ of AT3. In these coordinates $s^\vee\otimes t$ acts by $t\boxtimes(s^*)^{\mathrm c}$ on the original and conjugate words, respectively. The compression identity of AT3 (6) on the unit pair gives the equality. The tuple inequality $E b(P)\ge c b(P)$ passes through the star representation on $\mathcal L_j$. This gives the inequality since $\pi(b(P))=I_j^*P I_j$. The compression need not preserve products. In particular we will use $P^2=P$ only on the ordinary scalar Hilbert space.

**⟨1⟩2.** Set $y=I_j^*P\omega$, $q=\|y\|^2$. Then $p-\tau_i^2\le q\le p$ and
$$
 \langle y,I_j^*P I_j y\rangle\ge p-2\tau_i^2,\qquad
 \|(1-(R_j^{\rm pair})^j)y\|\le\tau_i .
 \tag{15}
$$

**Proof.** The part of $P\omega$ orthogonal to the range of $I_j$ has norm at most $\tau_i$ by (11), since $\hat S_j^j$ vanishes there. Its part in the range is $I_jy$. This proves the bounds on $q$ by orthogonality. Since $(1-P)P\omega=0$, $\|(1-P)I_jy\|\le\tau_i$ and hence $\|P I_jy\|^2\ge q-\tau_i^2$. Apply $I_j^*$ to the stationarity difference in (11) for the other estimate, using AT2.

**⟨1⟩3.** Inequality (12) holds.

**Proof.** Compare the two sides of (14) in the same vector $y$, allowing the full loss from (15).

> **⟨2⟩1.** $\langle y,D_i(P)y\rangle\le p q+4\sqrt{\tau_i/g}$.
>
> **Proof.** If $q=0$ the claim holds directly. Otherwise the deficit of $y/\sqrt q$ for $(R_j^{\rm pair})^j$ is at most $\tau_i/\sqrt q$ by Cauchy–Schwarz and (15). Apply F (7) and (14), then multiply by $q$. The error is at most $4q^{3/4}\sqrt{\tau_i/g}$ and $q\le1$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** By (14) and (15) the left side in ⟨2⟩1 is at least $c(p-2\tau_i^2)$. Use $pq\le p^2$ to obtain (12).

**⟨1⟩4.** For all sufficiently large $i$, neither choice of $P$ has a multiple with $p_j(P)<c/2$.

**Proof.** First check the base probability, then apply (12) along a hypothetical sequence of first failures.

> **⟨2⟩1.** At the first size $m_i$ both probabilities are eventually at least $c/2$.
>
> **Proof.** They have positive limits by I, so (12) forces both limits to be at least $c$.
>
> **⟨2⟩2.** Suppose there are failures along an infinite subsequence with a fixed choice of $P$. Let $a_i\ge2$ be the first failing multiplier. Then $p_{a_i m_i}(P)\to0$.
>
> **Proof.** At the selected multiple, $p(c-p)\ge pc/2$, so (12) bounds $p$ by $4\tau_i^2+(8/c)\sqrt{\tau_i/g}$. The bound is independent of $a_i$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Use (14) and the neutral conclusion of F from $s=a_i m_i$ down to $t=(a_i-1)m_i$. The ratio is at most two, both sizes tend to infinity and $D_i(P)$ is the same word up to translation, supported on $b_i=m_i/4\le t/2$ cells. All intermediate even sizes have the same unit gap and heat bounds. Thus $p_{(a_i-1)m_i}(P)\to0$, contradicting minimality. Only this one pair of consecutive multiples is compared along the subsequence.

**⟨1⟩5. QED.**

**Proof.** Step 3 proves (12), and step 4 applied to both complementary projections proves (13).

## 10. Assembly for arbitrary ratios

**Inputs.** Section 1.

**Output.** AC-T of §1, proposed.

**⟨1⟩1.** In the diverging-ratio construction of H–J, $e_j(F_i)\to0$ uniformly for $j\in m_i\mathbb N$ on the extracted subsequence.

**Proof.** At any such $j$ the vector $P_i\omega_j$ has squared distance $p(1-p)\ge c^2/4$ from the line of $\omega_j$ by (13). If $e_j(F_i)\ge\eta>0$, all scalar levels off that line are at least $\min(\Delta,2\eta)$. Indeed AT2 gives sums of two levels in the same puncture, with the unit pair simple at zero and the extra orthogonal complement at infinite level. Thus
$$
 \tau_i\ge \|(1-\hat S_j^j)P_i\omega_j\|
 \ge (1-e^{-\min(\Delta,2\eta)})\,c/2 .
$$
For each fixed $\eta$ this is impossible at any multiple once $i$ is large.

**⟨1⟩2.** For any sequence in (H) with even $N_i\ge n_i\to\infty$ and $e_{n_i}(F_i)\to0$, one has $e_{N_i}(F_i)\to0$.

**Proof.** Assume failure and use H to isolate the case of diverging ratios. The last multiple allows a final bounded change of size.

> **⟨2⟩1.** If the conclusion fails, pass to a subsequence with $e_{N_i}(F_i)\ge\eta>0$ and a fixed nonunit minimizing label at $n_i$. Then $N_i/n_i\to\infty$.
>
> **Proof.** The minimum is attained at a finite level at late indices and the label set is finite. A bounded-ratio subsequence would contradict H ⟨1⟩2.
>
> **⟨2⟩2.** There are even $j_i\le N_i$ with $N_i/j_i\le2$ and $e_{j_i}(F_i)\to0$ after further extraction.
>
> **Proof.** Apply H–J and ⟨1⟩1. Take $j_i=m_i\lfloor N_i/m_i\rfloor\ge N_i/2$, since $N_i\ge m_i$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Extract a fixed nonunit minimizing label at $j_i$ and apply the bounded-ratio assertion of H from $j_i$ to $N_i$. This contradicts ⟨2⟩1. This last label need not be the original one.

**⟨1⟩3. QED.**

**Proof.** If the stated uniform constants failed for a given $\eta_1>0$, use $\eta_0=\min(\eta_1,1/i)$ and $n_1=\max(n_0,2i)$ to select violations with $e_{N_i}(F_i)>\eta_1$. They contradict ⟨1⟩2. No modulus for the extraction in AT9 is asserted.

### Consequence for one supplied rule

**Inputs.** (H) for a fixed face. Suppose its joint top is simple with every other scaled level at least $\gamma>0$ at arbitrarily large even sizes.

**Output.** The joint gap is uniform and the joint top simple at all sufficiently large even sizes.

**⟨1⟩1.** For the constants of AC-T with $\eta_1=\gamma/2$, every even $n\ge n_1$ has $e_n>\eta_0$.

**Proof.** Otherwise choose one of the indicated sizes $N\ge n$. The conclusion of AC-T contradicts the lower bound $\gamma$ there.

**⟨1⟩2. QED.**

**Proof.** The unit line is simple and the other unit levels are at least $\Delta$. Together with ⟨1⟩1 this gives the joint lower bound $\min(\Delta,\eta_0)$ off that line.

## Scope and diagnostics

- The proof keeps one actual local rule for all sizes of an index. It does not derive (H), exhibit a passing rule, exclude a permanent charged vacuum, compare named zero algebras at arbitrary ratios, or construct a marked return.
- The all-size unit gap is essential to this argument. [PR160 P.4](../../../research/reconstruction/intermediate-sizes/progression.md) supplies a joint gap near an orbit under its hypotheses. This alone leaves intermediate sizes in §9 uncontrolled. [PR160 J1–J3](../../../research/reconstruction/intermediate-sizes/light-charges.md) allow permanent charged vacua, compatible with the implication proved here.
- The heat and gap schedule applies to each face separately with common bounds. [PR159.1–2](../../../research/reconstruction/moving-witness/witnesses.md) and [PR177 PW3](../../../research/reconstruction/prefix-witness/certificate.md) do not assume this all-size uniform unit gap for the local witnesses. No conclusion from terminal witnesses with only past heat is claimed here.
- A direct iteration of (3) over unboundedly many changes would lose control. The selection of $m_i$ in H takes each bounded-ratio limit first. Only the contour bound and (12) are then used uniformly over arbitrarily many multiples. The most sensitive check is that the **same neutral word** in (14) represents the probability at both sizes in the first exit, even though its compression to paths need not be a projection. This is precisely where AT3 and the error in (15) enter.

*No register status is changed. The assembly and the index verification above await independent review by a different model.*

