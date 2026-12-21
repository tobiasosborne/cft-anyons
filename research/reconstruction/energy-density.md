# Does an interacting Ising density need another tuning in the energy modes?

*20 December 2026. PR115, by GPT-6.2 Sol. Repaired 21 December 2026 after the [Claude Opus 5.5 review and the GPT-6.2 Sol check](../reviews/reconstruction/energy-density.md). Steps marked as referee-supplied or as supplied by GPT-6.2 Sol replace or add to the submitted argument.*

**Short answer.** On the tuned mass surface, a vacuum insertion estimate would give the one-speed test and a finite bound on the magnitude of the improvement and the speed difference. The sign of the improvement needs a cross insertion. At first order the energy modes on fixed bands agree with a quadratic perturbation plus one improvement, in a specified band transport in all four punctures. Its coefficient includes a state correction from high-momentum pairs. The separate all-energy estimate remains open.

**Conventions.** Use [PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring), with $n$ even, $L=4n$, the actual $r_0=1$ word $h_0$ of [PR95 (11)](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width), and the specified word $h=h_0+p$ at its given cell origin. $T$ is signed translation by one cell. Use the same unit subtraction and factor $n$ on all four punctures in [PR1 §§1–2](principle.md#2-a-criterion-for-any-unitary-input). Thus $E_{0,n}=D_n$. Write $W_{\ell,n}(a)=\sum_j e^{2\pi i\ell j/n}T^ja$ for the unscaled insertion. Put $w_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3)$, $w_3=w_1-Tw_1$ and $q_0=\gamma_0\gamma_1\gamma_2\gamma_3$. Inner products are linear in the second argument. Speeds $v_\pm=v(h^\#)\pm t(h^\#)$ are the cell slopes of [PR113.1 (1)](density-repair.md#1-a-quadratic-chain-for-every-small-jet). The frequency per harmonic is $2\pi v_\pm$ in the laboratory cell frame.

## 1. The projected witness and a divergence

**Inputs.** Let $\chi_{\Omega,n}$ be the cell translation character of the simple $\mathrm{NS}_+$ ground line, and let $Q_n$ be the character projection on $\mathrm{NS}_+$ at $\chi_{\Omega,n}e^{-2\pi i/n}$, using $Ta=UaU^*$ for the translation unitary $U$. This is the character prescribed for $W_{1,n}(w_1)\Omega_n$ by harmonic covariance. Put $P_{j,n}=1_{I_j}(D_n|_{\mathrm{NS}_+})Q_n$ with $I_j=(4\pi(j+1)-1,\,4\pi(j+1)+1)$, $j=0,1$. Take the closed tuned subball of [PR112.6](mass-flow.md#6-the-analytic-tuning) small enough for [PR113.6](density-repair.md#6-levels-of-the-interacting-chain) on these windows. Put $g_{j,n}=P_{j,n}W_{1,n}(w_1)\Omega_n$. Where $g_{j,n}\ne0$, define
$
 b_{j,n}(h)=\frac{i}{2\pi}\frac{\langle g_{j,n},P_{j,n}E_{1,n}\Omega_n\rangle}{\|g_{j,n}\|},
 \qquad
 I_{j,n}(a;h)=\frac{\langle g_{j,n},P_{j,n}W_{1,n}(a)\Omega_n\rangle}{\|g_{j,n}\|}.
$
The conjectural signed $b(h)$ is the common real limit of the two $b_{j,n}$. The datum is complex at finite size. Existence, reality of the limit and a lower bound for $\|g_{j,n}\|$ away from the free point enter as a signed hypothesis in §2.

**Output PR115.1.** The projections define a phase-independent witness. For a fixed finite-range Hermitian even $a$, the word change $h\mapsto h+\eta(a-Ta)$ leaves all generators unchanged and changes $E_{\ell,n}$ by $\eta n(1-e^{-2\pi i\ell/n})W_{\ell,n}(a)$ at $\ell\ne0$. At $h_0$ the limiting $b$-slopes for $w_3$ and $q_0-Tq_0$ are $-2$ and $-16/(3\pi)$, respectively.

**⟨1⟩1.** There are $\rho_w>0$ and $N_w$ with the following properties for every $p$ with $c_*(p)=0$ and $\|p\|\le\rho_w$, and every even $n\ge N_w$. No $\mathrm{NS}_+$ level of $D_n(h_0+p)$ lies within $\tfrac12$ of $\partial I_j$. The rank of $P_{j,n}$ is one. The data $b_{j,n}$ and $I_{j,n}$ use no eigenbasis and are invariant under $\Omega_n\mapsto e^{i\phi}\Omega_n$. *Referee-supplied by Claude Opus 5.5, 21 December 2026, [PR115 report](../reviews/reconstruction/energy-density.md#referee-supplied-steps).*
**Proof.** *Inputs.* PR108.1 items 2–3 and (3). PR112.6 (16). PR113.1 (1). PR113.2 item 3. PR113.3 at $g=\tfrac12$. PR113.6 item 2 at $X=1$, $E=8\pi+6$. The windows $I_j$ and blocks as in the repaired Inputs above.

> **⟨2⟩1.** At $p=0$ every $\mathrm{NS}_+$ level below $8\pi+4$ lies within $Cn^{-2}$ of $2\pi S$, $S\in\mathbb Z_{\ge0}$. Those in the block of $W_{1,n}(w_1)\Omega_n$ with $S=2j+2$ form the single pair $(j+\tfrac32,-j-\tfrac12)$.
>
> **Proof.** PR108.1 items 2–3 and (3) at $y_n=0$ give low increments $2\pi|r|+O(n^{-2})$ at half-integer offsets $r$ and high increments $\ge0.9n$. The character of a list is $\sum r$ mod $n$ with the transfer convention of PR110.2 ⟨1⟩1. Two distinct offsets with sum 1 have opposite signs, which forces the stated pair. Four or more distinct offsets have absolute sum at least 4, with equality only for $\{\pm\tfrac12,\pm\tfrac32\}$, whose total is 0.
>
> **⟨2⟩2.** After choosing $\rho_w$ and $N_w$, every $\mathrm{NS}_+$ level below $8\pi+4$ of $D_n(h_0+p)$, $p$ tuned with $\|p\|\le C\rho_w$, lies within $\tfrac12$ of $2\pi\mathbb Z_{\ge0}$. Here $C$ is the path constant of PR113.2 item 3.
>
> **Proof.** PR113.6 item 2 compares these levels with those of $D^\#_n(p)$ up to $C_En^{-\kappa/(2N_E)}$, uniformly in $p$. By PR108.1 (3) at $y=0$ the latter are $2\pi(v_+^\#P_++v_-^\#P_-)+O(n^{-2})$ with $P_++P_-$ bounded. By PR113.1 (1) and $Z^\#(p)\to0$ (PR112.6 (16)), $v_\pm^\#\to1$ as $p\to0$.
>
> **⟨2⟩3.** For $n\ge N_w$ the spectrum of $D_n$ on $\mathrm{NS}_+$ stays at distance $\ge\tfrac12$ from $\partial I_j$ along $\gamma_s=sp-c_*(sp)w_1$, $s\in[0,1]$.
>
> **Proof.** $c_*(\gamma_s)=0$ by the translation law in PR112.6 (16), and $\|\gamma_s\|\le C\|p\|$ as in PR113.2 item 3. The endpoints $4\pi(j+1)\pm1$ are at distance $\ge1$ from $2\pi\mathbb Z$. Apply ⟨2⟩2.
>
> **⟨2⟩4.** The ground line is simple along the path, its translation character is constant, and the projection $Q_n$ defined in the Inputs does not depend on $s$.
>
> **Proof.** PR113.3 gives simplicity. The character of a continuous simple eigenline is a continuous map into the $n$-th roots of unity, hence constant. $W_{1,n}$ shifts it by a fixed factor (PR115.1 ⟨1⟩2), and $Q_n$ is a spectral projection of the fixed translation.
>
> **⟨2⟩5.** $\operatorname{rank}P_{j,n}=1$ at every point of the path.
>
> **Proof.** $P_{j,n}(s)=1_{I_j}(D_n(\gamma_s)|_{\mathrm{NS}_+})Q_n$ is a product of commuting projections. The first factor is a Riesz projection along a contour in the gaps of ⟨2⟩3, hence continuous in $s$. The rank is therefore constant, and it equals 1 at $s=0$ by ⟨2⟩1, since $0.9n>8\pi+4$.
>
> **⟨2⟩6.** The witness is independent of phase and basis where defined.
>
> **Proof.** $g_{j,n}$ and $P_{j,n}E_{1,n}\Omega_n$ are linear in $\Omega_n$. The inner product is conjugate linear in its first slot, and $\|g_{j,n}\|$ is invariant. Only $P_{j,n}$ and the line $\mathbb C\Omega_n$ enter.
>
> **⟨2⟩QED.** Steps ⟨2⟩3–⟨2⟩6.

**⟨1⟩2.** The divergence identity holds on every ring.
**Proof.** Relabel $j+1$ in the cyclic sum of signed translates. For even words this gives $W_{\ell,n}(Ta)=e^{-2\pi i\ell/n}W_{\ell,n}(a)$ on both seams, by PR108 §1. At zero harmonic the sum telescopes before taking the unit subtraction. In particular
$
 b_{j,n}(h+\eta(a-Ta))-b_{j,n}(h)
   =\frac{i\eta n(1-e^{-2\pi i/n})}{2\pi}\,I_{j,n}(a;h).                 \tag{1}
$

**⟨1⟩3.** At the free point $I_{j,n}(w_1;h_0)\to2$ and $I_{j,n}(q_0;h_0)\to16/(3\pi)$.
**Proof.** With the real branch phases of [PR110.1](ising-wave.md#1-the-two-momentum-symbol) ⟨2⟩1, the unscaled mixed-pair coefficient of $w_1$ tends to $2i$. Formula PR110.1 (2), divided by the harmonic scaling $n$ in PR110.2 ⟨1⟩1, gives $i\,d\mu_{h_0}(\widetilde a)$ for the surviving Wick quadratic of a quartic $a$. The free vacuum and pair use the finite NS contraction $c_{\mathrm{NS}}(d)$, whose difference from the plane at each fixed $d$ is $O(n^{-2})$ by [PR114.5](homotopy.md#4-the-low-frequency-projection-of-one-interacting-word) ⟨1⟩2. The normal-ordered four-leg insertion has zero vacuum-to-pair matrix element. PR114.6 item 2 gives $\mathsf m(q_0)=8/(3\pi)$, and $\mathsf m(u)=\tfrac12 d\mu_{h_0}(\tilde u)$ by the definition in PR114.5, so $d\mu_{h_0}(\widetilde q_0)=16/(3\pi)$. The ratio pairs against the probe $2i$ and divides by its modulus.

**⟨1⟩QED.**
**Proof.** Use ⟨1⟩1 for the projection and ⟨1⟩2–3 for the slopes, since $i n(1-e^{-2\pi i/n})/(2\pi)\to-1$.

## 2. A conditional finite test on the tuned surface

**Inputs.** Keep §1 on a fixed closed subball with $c_*(p)=0$, using PR112 (A), (B), (C), (D) and PR113.1, .3, .4, .6, .7. Here (A)–(D) are PR112.6, .8/.8a, .9 and .10 in the [mass study](mass-flow.md). Use the same fixed $E_k$ for the study and the lemma under ⟨1⟩4, with $k\ge2$ containing $w_1,p_2,w_3$. Add the following distinct hypotheses.

- **(V), absolute vacuum insertion.** There are $\theta>0$ and a bounded nonnegative function $B$ on this tuned ball. For every fixed $\ell\ne0$ and compact $J\subset(0,\infty)$, uniformly in $p$, $s\in J$ and even $n\ge N_{k,J,\ell}$,
  $
  \left|\langle E_{\ell,n}\Omega_n,e^{-s D_n}E_{\ell,n}\Omega_n\rangle-\int e^{-s x}\,dM_\ell(x)\right|\le C_{k,J,\ell}n^{-2\theta}.
  $
  Count unordered distinct NS half-integer pairs $r_1+r_2=\ell$. On branch $\sigma$, a same-sign pair has mass $\pi^2 v_\sigma^2(r_1-r_2)^2$ at $2\pi v_\sigma|\ell|$. In mixed order $r_1>0>r_2$, the mass is $(2\pi\ell B)^2$ at $2\pi(v_+r_1-v_-r_2)$. These are the weights of [PR110.2](ising-wave.md#2-energy-modes-and-the-wave-test) ⟨1⟩4, with unknown absolute improvement $B$.
- **$(V_\times)$, signed cross insertion.** In addition, the norms of the two calibrated probes are bounded below uniformly, $b_{j,n}(h)=b(h)+O(n^{-\theta})$ uniformly on the same tuned ball, and $b$ is real. For ⟨1⟩4 assume in addition that $b$ is $C^1$ on a relatively open neighbourhood of $h_0$ in the tuned surface. Without this, ⟨1⟩3 still gives a signed value with $|b|=B$. This hypothesis concerns the witnesses. It is not the cross estimate called $(V_\times)$ in PR116.7.

Fix $a_0,t_0>0$, and define $\tau_n$ by [PR110.3](ising-wave.md#3-a-finite-measurement), with the first two signed harmonics and the actual $E_{\ell,n}$.

**Output PR115.2 (conditional).** Under (V), (III) holds precisely when $B=0$ and $v_+=v_-$, at frequency $2\pi v_+$. At those values the fixed-mode residuals in (III) are $O_{\ell,a_0,t_0}(n^{-\theta})$. At $B=0$ the second damped norms tend to $\pi v_\sigma e^{-4\pi a_0v_\sigma}>0$, including at unequal speeds. At each sufficiently large even size,
$
 B+|v_+-v_-|\le C_{k,a_0,t_0}(\tau_n+n^{-\theta}).                    \tag{2}
$
With $(V_\times)$ the signed improvement exists and satisfies $|b|=B$. Under its additional $C^1$ hypothesis, the mass and the two wave tunings are locally independent. In a smaller ball, a tuned word tested at one such size is within $C(\tau_n+n^{-\theta})$ of a fixed tuned word satisfying (III). This last assertion concerns (III) on the already tuned surface. The untuned one-ring criterion and all four tests require further inputs.

**⟨1⟩1.** The squared residual at trial frequency $V>0$ equals the integral against $M_\ell$ of $e^{-2a_0 x}(e^{-t_0 x}-e^{-t_0V|\ell|})^2$, to error $O(n^{-2\theta})$ uniform in $V$.
**Proof.** Apply (V) at $2a_0,2a_0+t_0,2a_0+2t_0$. All coefficients are bounded for $V>0$. For the first damped norms use $2a_0$ alone. Square roots give errors $O(n^{-\theta})$.

**⟨1⟩2.** The first modes control $B$, and the two second modes control the speed difference.
**Proof.** Retain one mixed-pair atom at harmonic 1 in the norm from ⟨1⟩1. Its exponential factor is bounded below at fixed $a_0$. In the second residuals retain the same-sign atom of mass $\pi^2v_\sigma^2$, likewise damped below uniformly. Compare $e^{-4\pi t_0 v_+}$ and $e^{-4\pi t_0 v_-}$ through $e^{-2t_0V}$, and invert the exponential on the compact speed interval. Infimise only after these bounds.

**⟨1⟩3.** Under both insertion hypotheses the signed limit satisfies $|b|=B$.
**Proof.** Fix the word and a positive $s_0$. Weight the spectral measure of $E_{1,n}\Omega_n$ by $e^{-s_0x}$ and push to $y=e^{-x}\in[0,1]$. Hypothesis (V) at $s_0+j$, $j=0,1,\ldots$, gives convergence of every polynomial moment including total mass. Polynomial approximation gives weak convergence to the weighted pushforward of $M_1$. The endpoints of each window in §1 avoid limiting atoms for the small ball selected there. Thus the mass of its window converges, also after undoing the bounded weight on that window. The only model pair in the window has mass $(2\pi B)^2$. By the rank-one statement and the nonzero calibration, $|b_{j,n}|=\|P_{j,n}E_{1,n}\Omega_n\|/(2\pi)$. Take the limit using $(V_\times)$.

**⟨1⟩4.** With $(V_\times)$, the signed constraints furnish local coordinates transversely to their common zero set.
**Proof.** PR112.6 gives $dc_*(w_1)=1$. The constraints vanish at $h_0$ by PR112.6 (16), PR113.1 (1), and the free mixed-pair bound of PR110.2 ⟨1⟩4 together with the cross limit. By ⟨2⟩1–⟨2⟩5 below, $c_*$ and $v_\pm$ are constant along $h_0+\eta w_3$, $p_2$ is tangent to the tuned surface at $h_0$, and $|d(v_+-v_-)[p_2]|=4$. Only the nonvanishing of this derivative is used. The derivative of $b$ along $w_3$ at the origin is $-2$ by (1) on the divergence line, PR115.1 and the cross limit. Thus the two derivatives on the tuned surface are independent and the third is transverse to that surface. Use the $C^1$ inverse function theorem with the complementary coordinates held fixed. In a smaller neighbourhood its inverse is Lipschitz, giving a nearby word on the zero set at cost $C(|v_+-v_-|+|b|)$. Apply (2).

> *Lemma for ⟨1⟩4.* *Referee-supplied by Claude Opus 5.5, 21 December 2026, [PR115 report](../reviews/reconstruction/energy-density.md#referee-supplied-steps).* *Inputs.*
>
> - PR112.6 (A).
> - PR113.1 (1).
> - PR113.3 at $g=\tfrac12$.
> - PR113.6 item 2 at $X=1$, $E=4$.
> - PR113.7 with PR112.9 as (C).
> - PR108.1, PR108.8 and PR108.9.
> - PR115.1 ⟨1⟩2.
>
> Work in $E_{k'}$ with $k'$ large enough to contain all words used. Take a closed ball $B'$ of radius $\rho'\le\min(\rho,\rho(\tfrac12))$ inside the domains of these results.
>
> *Output.*
>
> - (a) Suppose $p,p'\in B'$, $c_*(p)=0$, and $S_n(h_0+p')=S_n(h_0+p)$ on both seams for all even $n\ge2k'$. Then $c_*(p')=0$ and $v_\pm(h^\#(p'))=v_\pm(h^\#(p))$.
> - (b) If $p\in B'$ is quadratic with $\mu(h_0+p)=0$, then $c_*(p)=0$, and $\{v_+,v_-\}(h^\#(p))$ is the set of PR108.8 speeds of $h_0+p$.
> - (c) Hence $dc_*(0)[w_3]=dv_\pm(0)[w_3]=0$, $p_2$ is tangent to $\{c_*=0\}$ at 0, and $|d(v_+-v_-)(0)[p_2]|=4$.
>
> **⟨2⟩1.** If $q\in B'$ and the lowest R level of $D_n(h_0+q)$ is $\ge\tfrac12$ for infinitely many even $n$, then $c_*(q)=0$.
>
> **Proof.** Suppose $c_*(q)\ne0$. Then $y=n|c_*(q)|\ge Y_1$ for all large $n$, and PR113.7 gives a lowest R level $\le C_3y^{-2}<\tfrac12$ eventually. This is a contradiction.
>
> **⟨2⟩2.** For tuned $q\in B'$ the two lowest $\mathrm{NS}_-$ levels of $D_n(h_0+q)$ converge to $\pi\min v^\#_\pm(q)$ and $\pi\max v^\#_\pm(q)$.
>
> **Proof.** The levels of $D^\#_n(q)$ on $\mathrm{NS}_-$ below 4 are the single increments at offsets $\pm\tfrac12$, which equal $\pi v^\#_\pm+O(n^{-2})$ by PR108.1 (3). All other reference levels exceed 5 by PR108.1 items 2–3 for sufficiently large $n$. Apply PR113.6 item 2: single levels agree in order, and the remaining levels exceed $3.5$.
>
> **⟨2⟩3.** Under (a), every $p_t=p+t(p'-p)$, $t\in[0,1]$, is tuned and $v_\pm(h^\#(p_t))$ is constant in $t$.
>
> **Proof.** $S_n$ is affine in the word, so $S_n(h_0+p_t)=S_n(h_0+p)$ and hence $D_n(h_0+p_t)=D_n(h_0+p)$, including $e_n$. PR113.3 applied to $p$ makes every R level $\ge\tfrac12$, so ⟨2⟩1 gives $c_*(p_t)=0$. By ⟨2⟩2 the set $\{v^\#_+(p_t),v^\#_-(p_t)\}$ does not depend on $t$. Each $v^\#_\pm(p_t)$ is continuous in $t$ by PR113.1 (1) and PR112.6, and takes values in a set of at most two points. A continuous map from $[0,1]$ into such a set is constant.
>
> **⟨2⟩4.** (b) holds.
>
> **Proof.** For quadratic massless $h_0+p$, PR108.1 item 4 gives R levels at least $\ell_n\ge w\pi/4-Cn^{-2}>\tfrac12$, so $c_*(p)=0$ by ⟨2⟩1. By PR108.1 items 2–3 the two lowest $\mathrm{NS}_-$ levels are the single increments at offsets $\pm\tfrac12$ for all large $n$. PR108.8 gives their limits $\pi v_\pm$, and ⟨2⟩2 identifies the two sets.
>
> **⟨2⟩5 (QED).** *Supplied by GPT-6.2 Sol, 21 December 2026, [Sol check](../reviews/reconstruction/energy-density.md#check-of-the-repaired-text-by-gpt-62-sol).* The derivatives in (c) exist and the speed-difference derivative has magnitude four.
>
> **Proof.** By PR115.1 ⟨1⟩2 the divergence line $h_0+\eta w_3$ leaves both seam sums fixed. Apply ⟨2⟩3 with $p=0$, $p'=\eta w_3$ for the constant mass and speeds there. PR108.9 gives a massless quadratic $h_0+tp_2$ with speeds $1\pm2t$, so (b) places this line on the tuned surface and gives $|(v^\#_+-v^\#_-)(tp_2)|=4|t|$. Its difference is zero at $t=0$ and differentiable there by PR112.6 (16) and PR113.1 (1). Taking absolute values of the difference quotient proves the derivative claim.

**⟨1⟩QED.**
**Proof.** Step ⟨1⟩2 yields necessity for (III) at any fixed positive times, along any unbounded even schedule. At $B=0$ and equal speeds $M_\ell$ is supported at $2\pi v_+|\ell|$ and $M_{\pm1}$ is zero, so ⟨1⟩1 gives sufficiency and the rates at fixed modes. The second weights at $B=0$ follow directly from the sole same-sign pair. Steps ⟨1⟩3–4 give the signed and finite-size repair consequences.

## 3. An operator estimate sufficient for (II)

**Inputs.** Assume the spectral control of PR113.3–4. Suppose that on full NS and full R,
$
 \|e^{-sD_n}E_{\ell,n}e^{-sD_n}\|\le C(1+s^{-1}+|\ell|)^2
 \quad(n^{-1}\le s\le1,\ \ell\in\mathbb Z)
$
for all sufficiently large even sizes with one constant. This is a separate hypothesis.

**Output PR115.3 (conditional).** Test (II) follows with one constant for all $K\ge1$, all harmonics and all four labels.

**⟨1⟩1.** The bound holds for $1\le K\le n$.
**Proof.** Undo both heats on $P_n(K)$ at $s=1/K$. Each inverse has norm at most $e$.

**⟨1⟩2.** The bound holds for $K>n$.
**Proof.** At nonzero harmonics use $n^2\|h\|\le K^2\|h\|$, including aliases. At zero use the exact generator and the cutoff.

**⟨1⟩QED.**
**Proof.** Even insertions preserve parity, so both full-seam estimates restrict to their two parities. Apply ⟨1⟩1–2.

## 4. First-order fixed-band structure

**Inputs.** Use the free $h_0$ and a finite-range Hermitian even $u$ of degrees two and four. Contract to a quadratic $\tilde u$ with the plane covariance of PR114.5. Subtract the shared mass direction, $u^\perp=u-\mathsf m(u)w_1$ and $\tilde u^\perp=\tilde u-\mathsf m(u)w_1$, with $\mathsf m(u)=d\mu_{h_0}(\tilde u)/2$. Fix $\ell\in\mathbb Z$ and a cutoff $K>0$ off the free limiting levels in all four punctures. Larger such cutoffs cover any fixed band. For each finite even $n$ use the differentiable spectral projection $P(\lambda)$ below $K$ of $D_n(h_0+\lambda b)$, with $b$ the direction under test. Compare it to $P=P(0)$ by the unitary transport with generator $[P'(\lambda),P(\lambda)]$ and initial value $1$. Denote the derivative of the transported compression of $E_{\ell,n}$ by $\mathcal E'_{\ell,n}[b]$. This prescription is separate in each label and fixes rotations within the initial band at first order.

For a real unit quartic word on increasing sites $X$, put $l=A-k$ and
$
 D_X(k,l)=\tfrac14\det[1,(-1)^x,e^{-ikx},e^{-ilx}]_{x\in X},
 \qquad B_{A,\ell}(k,l)=-\tfrac{\pi\ell}{2}(e^{-il}-e^{-ik}),
$
$
 \mathcal C_X(\ell)=\frac1\pi\sum_{A=\pi/2,3\pi/2}
 \int_{\max(0,A-\pi)}^{A/2}\frac{\operatorname{Re}(D_X(k,l)\overline{B_{A,\ell}(k,l)})}
                                  {\sin k+\sin l}\,dk.                \tag{3}
$
Extend $\mathcal C_u$ by the real coefficients of the quartic part, with zero contribution from quadratic terms. Define $c(u)=-\mathcal C_u(1)/(4\pi)$.

**Output PR115.4.** For every fixed $K,\ell$, uniformly on all four punctures for sufficiently large even $n$,
$
 \|\mathcal E'_{\ell,n}[u^\perp]-\mathcal E'_{\ell,n}[\tilde u^\perp+c(u)w_3]\|
       \le C_{K,\ell,k}\|u\|\, n^{-1}\log(2n).                         \tag{4}
$
This covers all matrix elements in the specified transport. At $\ell=0$ the derivative is $P\dot D_nP$. In each exactly degenerate eigenspace the first-order energy shifts are the eigenvalues of its diagonal block. An arbitrary moving eigenbasis has additional within-band rotations and phase derivatives. A phase-independent assertion about its entry derivatives would be false even for a constant Hamiltonian. For the witnesses of §1, $\partial_\lambda b_{j,n}(h_0+\lambda u^\perp)|_0-\partial_\lambda b_{j,n}(h_0+\lambda(\tilde u^\perp+c(u)w_3))|_0\to0$. The second term converges to the PR110.1 derivative by PR115.5 ⟨1⟩2.

**⟨1⟩1.** The variation is a direct insertion plus a state correction. It suffices to retain the finite-seam Wick quartic in the difference of the two density directions before the $w_3$ correction.
**Proof.** For a free energy input $\alpha\in P$ and output $\beta\notin P$, differentiating the invariant projection gives $A_{\beta\alpha}=\dot D_{\beta\alpha}/(E_\alpha-E_\beta)$, where $A=[P',P]$ is skew. Its same-side blocks vanish. The derivative is $P(\dot E+[E^0,A])P$. The free gaps across the cutoff are bounded below for all large sizes by PR108.1. Normal-order in each free seam with the Clifford trace on the R zero plane as in PR114.5 ⟨1⟩1–2. The difference $u-\tilde u$ consists of the finite-seam Wick quartic, a normally ordered quadratic of local coefficients $O_k(\|u\|n^{-2})$, and a scalar. The seam scalar differences are $O_k(\|u\|n^{-4})$: the Wick scalar of a quartic is a quadratic polynomial of the covariance and the derivative of that polynomial at the plane covariance is the expectation of the plane-contracted quadratic against the covariance change. The constant parts cancel in the common unit subtraction. Thus the scalar costs $O(n^{-2})$ at zero harmonic. The remaining quadratic costs $O(n^{-1})$ on the band, directly and in the state correction. For the latter, allowed intermediate one-leg changes have finitely many indices, and allowed pair changes have $O(n)$ indices. The quadratic coefficients are $O(n^{-1})$. For high pairs with sums near $\pi/2,3\pi/2$ the free energy insertion is bounded and the denominator costs $O(n^{-1})$, by the bond formula in ⟨1⟩3 below. Near $\pi$ its coefficient is $O(n^{-1})$ and the inverse denominators sum to $O(\log(2n))$. At the end sums there are finitely many low pairs. The zero modes have bounded occupation and the cutoff is off the free levels.

**⟨1⟩2.** The direct Wick quartic on the band costs $O(n^{-2})$. In the state correction only two-high pair changes can have a leading contribution.
**Proof.** *Supplied by GPT-6.2 Sol, 21 December 2026, [Sol check](../reviews/reconstruction/energy-density.md#check-of-the-repaired-text-by-gpt-62-sol).* *Inputs.* Fix the band $P$ below $K$ in one puncture and a fixed $\ell\ne0$. At $\ell=0$ the state correction vanishes by ⟨1⟩4. Use PR108.1 items 2–3 for the free energy lists and uniform cutoff gap, PR110.2 ⟨1⟩1–2 for the quadratic harmonic in the free modes, PR114.5 ⟨1⟩1 for slow quartic coefficients and ⟨1⟩3 ⟨2⟩1 for the strand harmonic factor $W$. Write $L=4n$. Fix $M_0\ge1$ bounding the absolute offsets of band occupations and set $M=M_0+|\ell|$. A slow mode has strand angle within $2\pi M/L$ of $0$ or $\pi$. Include the R zero plane among the slow modes, using its one complex Fock mode with creator $(\Gamma_0+i\Gamma_\pi)/2$. Use each zero wave separately in the Fourier momentum constraint. All constants below are uniform for sufficiently large even $n$ at fixed $k,K,\ell$.

> **⟨2⟩1.** The direct finite-seam Wick quartic on the band is $O(n^{-2})$.
>
> **Proof.** All its legs have bounded offsets on the two nodes. Antisymmetrisation gives the same two same-node divided differences as in PR114.5 ⟨1⟩1. The cell sum with its harmonic changes only the transfer constraint. There are finitely many band matrix entries by the free occupation bound.
>
> **⟨2⟩2.** An intermediate outside the band in either order of $P[E^0_{\ell,n},A]P$ adds zero, one or two nonslow occupations to a band list on the side of $E^0_{\ell,n}$. If it adds two, they form a created pair of sum $A\pm2\pi\ell/L$ modulo $2\pi$ with $A\in\{\pi/2,\pi,3\pi/2\}$.
>
> **Proof.** PR110.2 ⟨1⟩1 expresses $E^0_{\ell,n}$ as quadratic Fock monomials, including on the R zero plane. A transfer can add at most one occupation and the adjoint lets us orient the transition from the band to the intermediate. Two nonslow occupations can only be created together, with unchanged band spectators. Both have angles in $(0,\pi)$. The cell sum in ⟨1⟩3 ⟨2⟩1 fixes their sum modulo $\pi/2$. For aliases $0,2\pi$ both legs are within $2\pi|\ell|/L$ of the same node, so neither is nonslow.
>
> **⟨2⟩3.** Intermediates with no nonslow occupations contribute $O(n^{-2})$ for the Wick quartic and $O(n^{-1})$ for the remaining quadratic of ⟨1⟩1.
>
> **Proof.** There are finitely many such lists. The across-cutoff denominators are bounded away from zero. The harmonic coefficients are bounded by PR110.1 (2) at the free point and PR110.2 ⟨1⟩1, also with a zero wave. The quartic bound is that of ⟨2⟩1 with the enlarged offset bound. The remaining quadratic coefficient is $O(n^{-1})$ by ⟨1⟩1.
>
> **⟨2⟩4.** Intermediates with one nonslow occupation contribute $O(n^{-1})$ in total.
>
> **Proof.** In a transfer the other angle comes from the band, and in a pair it is a new slow angle. Each has finitely many choices, including the two components of a zero wave. The sum or difference rule fixes the remaining angle up to the four aliases. If it lies within $2\pi(M+|\ell|)/L$ of a node, every angle in the matrix entry has bounded offset and the estimates in ⟨2⟩3 apply with that bound. Otherwise it lies within the same distance of $\pi/2$ or $3\pi/2$. Its increment is at least $2n$ for large $n$, giving an inverse denominator $O(n^{-1})$ between the band and the intermediate. The free insertion coefficient is bounded because $nW(A+O(n^{-1}))=O(1)$ at either optical alias by ⟨1⟩3 ⟨2⟩1. Each Wick quartic coefficient is $O(1)$ from four $O(L^{-1/2})$ waves times the cell sum and scale $n^2$. The remaining quadratic has the smaller bound of ⟨1⟩1. Sum over the finitely many choices.
>
> **⟨2⟩5.** The two-nonslow case has precisely the pair sums evaluated in ⟨1⟩3, with the same leading optical integrals.
>
> **Proof.** By ⟨2⟩2 only the optical aliases and the middle alias occur. The restriction to nonslow angles removes at most a bounded number of mesh pairs at each end of an optical interval, including potential coincidences with band occupations and R zero-wave endpoints. On an optical interval the inverse denominator is $O(n^{-1})$ and both scaled vertex coefficients are bounded by ⟨1⟩3, so adding those mesh terms in the integral approximation costs $O(n^{-1})$. At the middle alias use the bound $O(n^{-1})$ on the free coefficient and the $O(\log(2n))$ sum of inverse denominators from ⟨1⟩3 ⟨2⟩1. Restricting that nonnegative sum to the two-nonslow pairs preserves the bound.
>
> **⟨2⟩6 (QED).** Only the two-nonslow optical pair sums can give a leading state correction on the fixed band.
>
> **Proof.** Use ⟨2⟩1 for the direct insertion, ⟨2⟩2 for exhaustiveness and ⟨2⟩3–⟨2⟩5 for the three estimates. The dimension of the band stays bounded by PR108.1 items 2–3, so the matrix entry bounds give the operator bound at fixed $K,\ell$.

**⟨1⟩3.** For $\ell\ne0$ the two-high terms in $P[E^0_{\ell,n},A]P$ sum to $2\mathcal C_u(\ell)P\mathcal L_{\ell,n}P+O(n^{-1}\log(2n))$, where
$
 \mathcal L_{\ell,n}=\sum_j e^{2\pi i\ell j/n}L_{0,j}L_{\pi,j}.
$
Here $L_{\nu,j}$ is the field at strand position $4j$ restricted to the slow waves in branch $\nu$. Use creators $c_k=(2L)^{-1/2}\sum_x e^{ikx}\gamma_x$ at $0<k<\pi$, their conjugate annihilator waves, and the real zero term $L^{-1/2}\Gamma_\nu$ on R.

> **⟨2⟩1.** The free harmonic has the stated optical coefficients and a double zero at the middle alias.
>
> **Proof.** For positive strand angles $k<l$ the pair creation coefficient is $-in W(k+l)(e^{-il}-e^{-ik})/2$ at $k+l=A+2\pi\ell/L$, $A\in(\pi/2)\mathbb Z$, where $W(z)=e^{-3iz}(1+2\cos z+\cos 2z)$. Sum the five bonds of PR95 (11). The same $W$ factor at the transferred angle occurs for number transfers. At $A=\pi/2,3\pi/2$ use $W'(A)=-2i$ to get $B_{A,\ell}$ to $O(n^{-1})$. At $A=\pi$, $W$ vanishes twice, giving $O(n^{-1})$. At the end sums both legs are slow. For the middle alias the scaled energy of a pair grows at least as $cn\min(k,1)$ on $k<l$, up to a bounded error. Together with the fixed cutoff gap this gives a sum of inverse denominators $O(\log(2n))$.
>
> **⟨2⟩2.** At the two optical aliases the quartic contribution with a created high pair has low operator $2D_X(k,l)\mathcal L_{-\ell,n}$ to $O(n^{-1})$ when the sum is $A+2\pi\ell/L$.
>
> **Proof.** The slow component of $\gamma_{4j+x}$ is $L_{0,j}+(-1)^x L_{\pi,j}$ to $O_{M,k}(n^{-3/2})$ in norm, by the bounded offsets. This approximation includes the two R zero modes exactly. Antisymmetrise the four columns for two slow and two high factors. Equal slow columns vanish, and the surviving determinant is $4D_X$. The two high coefficients contribute $2/L$. Multiplying by $n$ gives the factor 2 before $D_X$ and the summed low bilinear. Both high creators are placed to the right of that even low bilinear. The corresponding annihilation term follows by adjoint, using $\mathcal L_{-\ell,n}^*=-\mathcal L_{\ell,n}$. One slow replacement error and three ordinary wave factors before the two factors of $n$ give the $O(n^{-1})$ error. This computation is independent of low spectators.
>
> **⟨2⟩3.** Summing the two optical contributions gives (3).
>
> **Proof.** For $P E^0 A P$, use the high pair of sum $A-2\pi\ell/L$. Its bare annihilation coefficient tends to $-\overline{B_{A,\ell}}$. The quartic creates it with low term $2D_X\mathcal L_{\ell,n}$. The denominator is $-4n(\sin k+\sin l)+O_{K,\ell}(1)$. For $-P A E^0 P$, skewness gives the bra correction at the high sum $A+2\pi\ell/L$. The quartic annihilation term is $-2\overline{D_X}\mathcal L_{\ell,n}$ with the same leading negative denominator. After division the two terms add conjugate scalar coefficients of the same low bilinear. The mesh density is $L/(2\pi)$, and $\sin k+\sin l$ is bounded below on either optical interval. Replacing the pair energy in the denominator, the bounded-offset external phases, the signed mesh and its endpoints costs $O(n^{-1})$ after summation. The middle alias costs $O(n^{-1}\log(2n))$ by ⟨2⟩1 and the bounded quartic coefficient. Normal ordering of the leading cross bilinear adds no scalar.
>
> **⟨2⟩QED.**
>
> **Proof.** Add ⟨2⟩1–3 and extend linearly in the quartic coefficients.

**⟨1⟩4.** The leading contact equals the insertion of $c(u)w_3$ on the whole band.
**Proof.** On the slow modes $W_{\ell,n}(w_1)=4i\mathcal L_{\ell,n}+O(n^{-1})$ at fixed nonzero $\ell$. The leading cross term for each odd nearest bond is $2i L_{0,j}L_{\pi,j}$, and same-branch square terms are scalar and vanish in the nonzero harmonic sum. Multiply by $n(1-e^{-2\pi i\ell/n})$ using PR115.1. This gives the coefficient $-8\pi\ell$ before $\mathcal L_{\ell,n}$, whereas $\mathcal C_u(\ell)=\ell\mathcal C_u(1)$. At zero harmonic the divergence is exactly zero and $P[D_n,A]P=0$, leaving the compressed generator derivative.

**⟨1⟩5.** The phase-free witness derivative has the same limit as that for the comparison quadratic density.
**Proof.** Enclose the ground and the two witnesses in the band of (4). In the transported generator the difference of derivatives is $O(n^{-1}\log(2n))$ by the zero harmonic case. Differentiating the ground and the isolated witness projections in their fixed momentum blocks consequently costs the same error across fixed gaps. The difference in the derivative of the calibrator vector in this transport is $O(1+\log n)$. For the possible two-high contribution repeat the pair sum of ⟨1⟩3 with bounded *unscaled* probe coefficients at all aliases. This gives the crude bound by the inverse denominators of ⟨2⟩1. One-high and slow contributions are bounded as in ⟨1⟩2. At $h_0$ the projected mixed-pair energy insertion is $O(n^{-1})$ by PR110.2 ⟨1⟩4. Hence the calibrator derivative multiplied by it gives $o(1)$ in the ratio of §1, whose denominator tends to 2. Use ⟨1⟩1–4 for the differentiated energy insertion.

**⟨1⟩QED.**
**Proof.** Combine ⟨1⟩1–4 for (4). At zero harmonic restrict $P\dot D_nP$ to each free degenerate cluster to get its first-order level shifts by finite-dimensional degenerate perturbation theory, equivalently by transporting that cluster and diagonalising its derivative. The norm error in (4) bounds those level errors by the min–max principle. Step ⟨1⟩5 gives the witness statement.

## 5. Contact and divergence controls

**Inputs.** Use PR115.1 and PR115.4. Set $u_A=\gamma_0\gamma_1\gamma_2\gamma_4$, $q_1=\gamma_1\gamma_2\gamma_3\gamma_4$, and remove the mass along each direction.

**Output PR115.5.** The limit $\lim_n\partial_\lambda b_{j,n}(h_0+\lambda u^\perp)|_{\lambda=0}$ exists and is zero for tuned $q_0$. The $u_A$ direction has zero mass derivative, zero $b$-derivative and speed-difference derivative $16/(3\pi)$. For $q_1$ the contact amplitude $\mathcal C_{q_1}(1)$ is strictly negative. The contact is zero on cell divergences. The exact divergence identity also controls the mixed derivative of a divergence and an interacting perturbation. Both the free improvement and the contact can depend on the free density representative.

**⟨1⟩1.** The contact vanishes on $a-Ta$ and can change under a one-Majorana translation.
**Proof.** A cell divergence leaves the generator fixed by PR115.1. In (3), shifting a quartic by four multiplies $D_X$ by $e^{-4iA}=1$. For $q_0$ the Vandermonde gives $D_{0123}=2zw\sin k\sin l(w-z)$ with $z=e^{-ik},w=e^{-il}$. Since $zw=e^{-iA}$ is imaginary on both optical sums, the real integrand is zero. For $u_A$ the determinant has the additional factor $z+w$. Under $(k,l)\mapsto(\pi-l,\pi-k)$ the two integrals cancel. For $q_1$, translation by one gives the factor $-zw$, leaving the positive real coefficient $2\sin k\sin l$ of $w-z$. Its product against $\overline{B_{A,1}}$ is strictly negative in the interior.

**⟨1⟩2.** The quadratic matching gives the stated slopes and the zero improvement derivatives for $q_0,u_A$.
**Proof.** Write $c_d=2/(\pi d)$ for odd $d$ and 0 for even $d$. The tuned quadratic coefficients in $-i\gamma_x\gamma_y$ for $q_0$ at $01,23,12,03$ are $c_1-8/(3\pi),c_1-8/(3\pi),c_3,c_1$. For $u_A$ at $24,04,02$ they are $c_1,c_1,-c_3$. The latter have equal endpoint parities, hence zero projected mass, and give tilt derivative $(6c_1-2c_3)/4=8/(3\pi)$ by summing the bond displacement weighted by its coefficient, divided by four. This is the homogeneous single-vertex derivative of PR112.6 ⟨1⟩5. For $b$, use PR110.1 ⟨1⟩4 with $R=-\sum(a+b)c_{ab}$. The high parts of the frame derivatives are $A_0 A_{\tilde u^\perp}e_\sigma/4$ because $A_0^2=-4$ there. With $R_{0,01}=-2,R_{0,03}=1,R_{0,12}=-1$, the direct and two frame terms in $d(e_+^T R e_-)$, in units $2/(3\pi)$, are $0,0,0$ for tuned $q_0$ and $0,1,-1$ for $u_A$. For the witness derivative apply PR110.1 (1)–(2) along a quadratic analytic massless curve with the given tangent, available by the nonzero mass derivative on $w_1$. At fixed offsets the analytic chiral frames in PR110.1 ⟨1⟩2–3 and the symbol Taylor remainder have bounded parameter derivatives on a smaller neighbourhood. Thus the $O(n^{-1})$ pair error and the calibrator error tend to zero also after differentiation. The contact zeros from ⟨1⟩1 and PR115.4 finish the match, taking the derivative at finite $n$ before the limit.

**⟨1⟩3.** The order-$\lambda\eta$ shift at $h_\lambda=h_0+\lambda u^\perp$ obeys the exact calibrated insertion rule.
**Proof.** Differentiate (1) at fixed $n$. The ground, projections and probe are independent of $\eta$, leaving
$
 \partial_\lambda\partial_\eta b_{j,n}
   =\frac{i n(1-e^{-2\pi i/n})}{2\pi}\,
      \left.\partial_\lambda I_{j,n}(a;h_\lambda)\right|_0 .
$
Thus in any limit of the first-order-corrected calibrated insertion the multiplier is $-1$. The differentiated source is the actual word $a$ with the evolving projections, states and calibration. For quartic $a$ its zeroth-order vacuum-pair coefficient uses $\tilde a$ by PR115.1. Differentiating permits additional matrix elements of the normal-ordered part against the state corrections, so replacing the differentiated source by the bare contraction alone requires a separate estimate. This rule holds for quadratic and quartic divergences at every finite size.

**⟨1⟩4.** Adding $\eta w_3$ to the free representative shifts its free improvement by $-2\eta$ and shifts the tuned $q_0$ contact amplitude by $-8\eta/3$ at harmonic 1.
**Proof.** The free improvement shift is PR115.1. For the representative $h_0+\eta w_3$ the contact amplitude is (3) with $B_{A,\ell}$ replaced by the limiting pair coefficient of the scaled representative, and with $A$ ranging over $\pi/2,\pi,3\pi/2$. For the contact, the inserted difference is $\eta n(1-e^{-2\pi i\ell/n})W_{\ell,n}(w_1)$. The limiting pair coefficient of this difference divided by $\eta$ vanishes at $\pi/2,3\pi/2$, since the probe carries $1+e^{-2iA}$. At $A=\pi$ it equals $2\pi\ell(w-z)$. Use the proof of (3) at that alias with this coefficient. Near the endpoint $k=0,l=\pi-k$ the repeated-node columns give $D_{0123}=O(k^2)$, so the integrand is continuous there. In the discrete pair sum, $O(n^{-1})$ column errors cost $O(n^{-1}\log(2n))$ by PR115.4 ⟨1⟩3, and replacing the denominator by $4n(\sin k+\sin l)$ is valid to $o(1)$ by the same endpoint zero. With $zw=-1$ and $l=\pi-k$ the contribution is $-8\ell\int_0^{\pi/2}\sin k\cos^2 k\,dk=-8\ell/3$. This is the state response to the scaled divergence of the probe in ⟨1⟩3. *Consistency remark, implied by ⟨1⟩3 and not used for the Output:* the direct quadratic response transforms by the same exact identity, so the total transforms by (1).

**⟨1⟩QED.**
**Proof.** Combine ⟨1⟩1–4.

## References and scope

The first-order comparison uses the signed Fourier conventions and free controls of PR95, PR108, PR110 and PR114.5–6. On fixed bands the mover-mixing and R splitting of PR114.6 survive at subleading order, consistent with (4). The nonzero optical contact is an improvement and does not add a fourth tuning in this calculation. No fixed-band comparison implies an estimate uniform in $K$, a finite-coupling wave estimate or genuinely local refinement with full-output summable defects.

(V) and the signed cross insertion remain source estimates. PR112 controls traces with constant couplings. PR113's level comparison alone cannot establish either insertion bound. The quantitative all-energy heat sandwich, local preparation (I), and the construction of local interacting isometries remain open and separate.

## Diagnostics

[Small Fourier and free-Fock checks](../../scripts/energy_density_check.py) print the two mixed witness responses for $q_0,u_A,q_1$, the cell and strand translation controls, the phase-free mixed derivative for quadratic and quartic divergences, and the free-representative control. At one finite NS size the full quartic source and its bare quadratic Wick contraction have distinct first derivatives under the tuned $q_0$ perturbation. The diagnostic does not establish a nonzero limiting difference for those two probes.
