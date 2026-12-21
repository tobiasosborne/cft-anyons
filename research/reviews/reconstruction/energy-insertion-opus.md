# Focused cross-family check of PR116

*21 December 2026. Signed by **Claude Opus 5.5** (`claude-opus-5-5`), independent referee. Base commit `a19ec78`. The author of PR116 is GPT-6.3 Astra.*

**Pinned by SHA-256.** I checked the hashes when I started and again before signing. None changed.

| file | SHA-256 | role |
|---|---|---|
| [PR116, energy-insertion.md](../../reconstruction/energy-insertion.md) | `20b5d1d1dfb214d7d9dda1bddff58e56969df76384078e2ebfd0786a514d03b0` | reviewed in the focused scope below |
| [Sol report, energy-insertion.md](energy-insertion.md) | `2448477ce0d378e662dc384644470f064c21c63364312a0f04d80843ed08901f` | read, not edited |
| [PR115, energy-density.md](../../reconstruction/energy-density.md) | `c5a92981e9342f1836e8e87e57a5d4398ddbf31ebc53e7a344484de409c1479c` | PR115.1, the hypotheses of PR115.2, PR115.4 (3), PR115.5 ⟨1⟩1 |
| [PR112, mass-flow.md](../../reconstruction/mass-flow.md) | `7c8f456dc25e58ff310f396ad490bc36a62b5e312ae8ff27ec62b249d95907c0` | §§1–8 and §10 as cited |
| [PR113, density-repair.md](../../reconstruction/density-repair.md) | `244d27acca722f22c0991647fd403d87c81427f1c7e159871536ef4e7cbbdc17` | PR113.1–4, .6, .7 as cited |
| [PR110, ising-wave.md](../../reconstruction/ising-wave.md) | `438617ce48be2b0801051529be3a133cee116a44c96efac2d60a9baf465bfbd5` | conventions only |
| [PR95, refinement-energy.md](../../reconstruction/refinement-energy.md) | `d52f28d3555b0619a1cf8e575ddae9943e0a2895daa859e774ecc212cb7b2ce8` | the word (11) only |

**Independence.** I read the GPT-6.2 Sol report before starting and treated its conclusions as claims to test. I recomputed every quantity below myself. For G2 I did not use Sol's diagram reconstruction. I computed the derivative of the phase-free witness $b_{j,n}$ by first-order Rayleigh–Schrödinger perturbation theory in the free NS Fock space at finite $n$, directly from its definition. I evaluated the contact integral PR115.4 (3) from the determinant definition of $D_X$. These computations are diagnostics, reported in the G2 section. They are not proofs. I did not re-review the reviewed inputs PR112 and PR113. I checked only that each cited statement says what PR116 uses.

## Overall verdict on the focused scope

**ACCEPT.** There are no FATAL, MAJOR or blocking findings. The four MINOR wording notes below (W1–W4) are optional. None contains new mathematics. W1 and W2 come with referee-supplied Lamport text, which needs a separate check by a different model if the coordinator adopts it. The two repairs Sol made to PR116.4 are correct as they stand in the text.

The independent G2 numbers agree with PR115.4–5. Along the tuned $q_1$ direction the first-order derivative of the witness is $-2/(3\pi)+\mathcal C_{q_1}(1)/(2\pi)\approx-0.2398623$. My finite-size Fock values converge to it with a deviation of $1.2\times10^{-5}$ at $n=640$.

## G1. The temperature interface — PASS

1. **Lower cutoff.** I rederived the second estimate of PR116.1 as follows. Write $Z_uC_u=C_\infty+\sum_{x>0}e^{-(u-s)x}\langle x|A^*e^{-sD}B|x\rangle$. The excited row sum is at most $\|A\|\|B\|(Z_{u-s}-1)$, and this is at most $C\|A\|\|B\|e^{-g(u-s-1)}$ by the joint gap $g=\tfrac12$ of PR113.3, which also covers $\mathrm{NS}_-$, and by $Z_1\le C$ from PR113.4. Dividing by $Z_u\ge1$ costs $|C_\infty|(Z_u-1)\le C\|A\|\|B\|e^{-g(u-1)}$. The means vanish at $\ell\ne0$ by the translation character. With $\|E\|\le Cn^2$, $\|W\|\le Cn$ and $s\le\log n$, the bound $O(n^{-40})$ of PR116.7 ⟨1⟩2 needs $u-\log n-1\ge88\log n$. This gives $u_{\rm low}=1+89\log n$, which agrees with Sol.
2. **Upper window.** PR116.4 holds for every fixed $B_0$ with $4\le u\le B_0\log n$. The only $u$-dependence on the cylinder is the terminal factor $u(nr)^2r^\theta$ in ⟨1⟩3, from the area $4un^2$ times $r^2w_r$. The Fourier mass $O(r)$ and the Pfaffian constant in ⟨1⟩2 are uniform in $u$ because every NS label has $|q|\ge\pi/(4n)$. Each occupied annulus of radius $t$ therefore has $tL\gtrsim1$ and $t\beta\ge\pi u/4\ge\pi$, so its normalised count is $O(t^2)$. With $\epsilon=\gamma/32$ and $\theta=2\gamma$, $u(nr)^2r^\theta\le CB_0(\log n)\,n^{2\epsilon-(1-\epsilon)\theta}=o(1)$.
3. **Compatibility.** PR116.7 uses $B_0=100$ and $u=100\log n$. For large $n$, $4\le1+89\log n\le100\log n$. For $s_0\le s\le\log n$ one has $u-s\ge99\log n\ge s_0$, so the window is nonempty. The Fock cap in PR116.7 ⟨1⟩1 costs at most $e^{-c(u-s)/2}$ with $c=4$, which is $O(n^{-10})$ with room to spare.
4. **No forbidden inputs.** No estimate $e^{C_Xu}$ of PR112.8 is evaluated on the long cylinder. PR116.4 uses only PR112.1–.7 and the plane estimates (17)–(19). PR113.6 is used in PR116.6 ⟨1⟩1 and PR116.8 ⟨1⟩1 at fixed bounded energies, inside its own short trace window. Test (II) is not used anywhere.
5. **Insertion norms and normalisation.** The thermal expression is a ratio to the full NS ordinary trace $Z_u$. This trace is the Grassmann $(-,A)$ trace of PR112, and the scalar ground subtraction cancels between numerator and denominator. In PR116.7 ⟨1⟩3 ⟨2⟩1 the trace norm comes from one heat factor of length at least $u/4\ge1$, bounded by $Z_1$. The other factors are contractions. Dividing by $Z_u\ge1$ is legitimate. The forward difference with step $n^{-12}$ gives $O(n^{-28})+O(n^{-4}\log^2n)$, as stated.

## PR116.2 — ACCEPT as stated

- **⟨1⟩1 and the order of constants.** The weight $\rho(t)=(1+t)^4(1+\eta t)^{M-4}$ is submultiplicative. Expanding the second factor coefficientwise, each extra moment is $\eta^i$ times a finite $\delta$- and $M$-dependent constant. This holds for the integral and supremum line bounds of PR112.2 (5) with decay $M+i$, and for the envelope moments. Hence for fixed $(M,\delta)$ a small $\eta$ restores the original constants. In particular the weighted supremum $\sup\rho(r|z|)|C|/r$ needed in ⟨2⟩2 is $C_\delta$ and does not depend on $M$. The order is as follows. First the absolute constants, then $h'$, then $\delta$, chosen with the absolute slack of PR116.3 ⟨1⟩4 ⟨2⟩1. That condition reads $C\sqrt2\,\delta<\tfrac12$, because $\delta^{-\gamma}=\sqrt2$ exactly, so it does not depend circularly on $\gamma$. Then $\theta,\gamma,\epsilon,A_0,A_1$ are fixed, then $M$ with $\epsilon M>10+\max(A_0,A_1)$, then $\eta(M,\delta)$, then the ball, and finally $B_0,s_0$ and the size threshold. The ball does not depend on $M$, because $\eta$ is chosen so that the extra moments on the fixed bare supports are at most the original ones. I found no circularity.
- **⟨1⟩2.** Power counting with one marked root gives inputs $r^{b_0/2}\prod r^{b_i/2-2}$ and outputs $r^{b/2}(c_\delta/r)^{m-1}(K\sqrt r)^{D_0-b-2(m-1)}$. Both are $r^{D_0/2-2(m-1)}$. With two fixed roots, deleting one path edge replaces one $c_\delta/r$ by $C_\delta r$. The exponent becomes $D_0/2-2(m-2)$, which is exactly the input power of $N_r(S_1)N_r(S_2)$ times the background norms. Item 2 follows.
- **⟨1⟩3–⟨1⟩5.** The one-mark winding uses a fixed mark lift. The pair estimate $C_Mr(rd)^{-M}\rho$ of ⟨1⟩1 is paid by diameters and path weights. The plane comparison with weight $\rho(t)(1+t)^4$ in ⟨1⟩4 ⟨2⟩2 closes the PR112.5 induction, and the long-displacement gain $\rho(\delta t)\le16\delta^4\rho(t)$ for $\delta t\ge1$ uses only the first factor. The recursion $u_{j+1}\le C_1(u_j+C_1^{2j+2})$ gives a fixed power $r^{-A_0}$.
- **⟨1⟩6.** The Gaussian change and Wick colouring are identities for every polynomial weight, so they hold over the nilpotent algebra. The coefficient of $\lambda_1\lambda_2$ in the log is $\mathbb E U^T+\operatorname{Cov}(S_1^T,S_2^T)$. Factoring out one-mark scalars does not affect it, because $\log(1+\lambda_ic_i)=\lambda_ic_i$. Continuation uses the unnormalised identity.

## PR116.3 — ACCEPT as stated

- **⟨1⟩1.** I rechecked the jet bounds from $\rho(t)\ge t$. The arity-two smoothing gain $C(RD)^2\le C\delta^2\rho(rD)$ needs the zero constant and first jet. The arity-four Pauli cancellation holds because only two outgoing envelope functions exist at the mark centre, one per node phase. Together with the scale powers this gives $c'\delta^3$.
- **⟨1⟩2–⟨1⟩3.** The recursion closes with $Y_{j+1}\le\frac14Y_j+C_\delta w_jX_j$ and Grönwall. Since $w_j\le C2^{-j}=C(r/r_0)^\theta$, the proof gives $N_r(S_j-Q_r[c_\infty])\le Cr^{1+\theta}$, which is stronger than the stated $r^{1+\gamma}$. No change is needed.
- **⟨1⟩4.** The bootstrap holds as written. The coefficient is $C\delta^{2-\alpha-\theta}\le C\delta^{1-\gamma}$ for $\alpha\le1-\gamma$. The linear increments are $O(r^{\alpha+\theta-1})$. Each advance gains $\gamma$, and at $\alpha=1-\gamma$ the increments are $O(r^\gamma)$. The rates $r^{2+\gamma}$ and $r^{1+\gamma}$ follow.
- **Holomorphy and reality.** The flow maps are holomorphic and converge locally uniformly. For arity two, conjugation together with time reflection about the mark gives $\overline{A_{\nu\mu}(q,\omega)}=-A_{\nu\mu}(-q,\omega)$, using $e^{\pm i\nu x}$ real for $\nu\in\{0,\pi\}$. Hence the constant is imaginary, and the coefficients of $q_i$ and $i\omega_i$ are real.

## PR116.4 — ACCEPT as stated, including the repaired steps

- **⟨1⟩1.** The background error $e_i$ grows by a fixed factor per step, which is $n^{A_1}$ over $O(\log n)$ steps. It is beaten by $(r_id)^{-M}\le n^{-\epsilon M}$. For $U^T$, the torus separation $\ge ns_0$ and $\rho(t)\ge\eta^{M-4}t^M$ give the unweighted bound $C_{M,s_0}n^{A_0-\epsilon M}$ (see W2).
- **⟨1⟩2, repaired.** The terminal inverse form is a relative perturbation of size $o(1)$ of the free form at every NS label on the complex chart. The slopes are small and $|m_j|\le Cr^{1+\theta}$ by (17), with $n r^{1+\theta}=o(1)$. The grouped factors of PR112 (25) are exponentials of the annular log-determinants of PR112.7 ⟨1⟩2 and of $f_j^T$, so they are nonzero. The repair is correct.
- **⟨1⟩3 and ⟨2⟩2, repaired.** Each terminal background vertex costs $4u(nr)^2r^\theta$ against one Pfaffian bound for the whole field list. The marked norms are $O(r^{\Delta_i})$ by (5). The unmarked expectation is $1+o(1)$, which justifies the division.
- **⟨1⟩4.** I confirm the bound. Linearising the sine costs $r^2$, the mass costs $nr^{1+\theta}$ relative to $|q|\ge\pi/(4n)$, and the annular removal of the inner cutoff costs $(nr)^{-N}$ because the marks are separated in time modulo $\beta$. The slope mismatch $\|a_j-a\|+\|b_j-b_{\rm RG}\|\le Cr^\theta$ from (17) is not mentioned. It is absorbed because $r^\theta\le nr^{1+\theta}$ (W1).
- **⟨1⟩5, repaired.** $u(nr)^2r^\theta/(nr^{1+\theta})=unr\ge4$. Power count: $n^{4\epsilon}r^\gamma\le Cn^{-7\gamma/8+\gamma^2/32}$, $n^{4\epsilon}(\log n)n^{2\epsilon}r^\theta\le C(\log n)n^{-29\gamma/16+\gamma^2/16}$, and $n^{4-10}$. All are $O(n^{-\gamma/2})$.

## PR116.6 — ACCEPT as stated

- **Identification of the coefficients.** On shell, $Q_{\sigma,z}=(-\pi z/2,-i\lambda_\sigma(z))$ is linear in $z$. Each of the four linear entries of the mixed tensor therefore collapses to $b_1z+b_2z'$. Alternation forces the same-flavour part to be $\propto(z-z')$, which gives $u_\pm$. So there are four on-shell coefficients, $u_+,u_-,b_1,b_2$, and the zero harmonic fixes three: $u_\pm=v_\pm$ and $b_1=b_2$.
- **⟨1⟩2.** At $\ell=0$, $(1/2)\sum$ over both orders gives the vacuum-to-pair $((+,\tfrac12),(-,-\tfrac12))$ coefficient $V_{+-}=2c\det F$. The centred spectral sum bounds $|V_{+-}|^2e^{-sE}/Z_{\rm f}$ by $n^{-2}\operatorname{Var}_uD\to0$. Since $F$ is invertible, $c_\infty(h)=0$.
- **⟨1⟩3.** The centred second difference multiplies each term by $2(\cosh(t\Delta E)-1)\ge0$. The coefficient on the same pair is $V_{+-}(\tfrac12,-\tfrac12)=\pi(b_1-b_2)$, with $\Delta E=\pi(v_++v_-)\ne0$. Hence $b_1=b_2$.
- **⟨1⟩4.** The two orders at $(z,-z)$ give $2\pi u_\sigma|z|N_{\sigma,z}$, signs included. The Bernoulli variance $e^{-u\lambda}/(1+e^{-u\lambda})^2$ gives $f(v,u)\sim\pi^2e^{-\pi uv}$ from $j=0$. The slower branch is isolated first. Positivity comes from $u_\pm(h_0)=1$.
- **⟨1⟩5.** I rechecked the $p_2$ derivative. Each length-two bond contributes $-\tfrac12\sin2q$ to each diagonal of PR112 (10), and the off-diagonal alternating sum vanishes. So $\delta b_{\rm RG}=-4I$, the diagonalised matrix moves by $+8I$, $dv_\pm=\pm2$, and $d(v_+-v_-)=4$. Signs and coefficients are as stated. On the continuation to coincident speeds: the diagonalised eigenvalues are $4v_+>0>-4v_-$, so $F$, $u_\sigma$ and $v_\sigma$ are analytic across $v_+=v_-$. Equality on the dense set where $v_+\ne v_-$ extends by continuity alone. That set is dense because $v_+-v_-$ is a nonconstant real analytic function on a connected chart. The text's argument is correct but stronger than needed (W3).

## PR116.8 — ACCEPT as stated

- **Rank (⟨1⟩1).** At harmonic 1 the only two-offset states with absolute sum 2 or 4 are $(j+\tfrac32,-j-\tfrac12)$. Four distinct offsets with absolute sum 4 are $\{\pm\tfrac12,\pm\tfrac32\}$, which have total 0. The ranks are continuous integers along the tuned path.
- **Hermite interpolation (⟨2⟩2).** With $Q=\prod(z-e^{-x})^2$ over the nontarget nodes and $R$ the Hermite interpolant of $g=z^{-t}/Q$ at the targets, $f=z^tQR$ has value 1 and derivative 0 at the targets, and double zeros elsewhere. On $e^{-I_j}$, $|z^{-t-k}|\le e^{(t+k)(8\pi+1)}$ with $8\pi+1<30$. Divided differences of order at most 3 then cost $C_K(1+t)^3e^{30t}$. The Newton factors have coefficient sum at most 2 since $|z_i|\le1$. All nodes satisfy $e^{-x}\le1$ because $D\ge0$. The nontarget nodes, actual and limiting, lie at distance at least 1 from $I_j$ by ⟨2⟩1, so $|Q|\ge c_K$.
- **Cap error and tail (⟨2⟩3).** $|f|\le e^{-tK}\sum|p_l|$ on $[K,\infty)$. Values cost $n^{4-a(K-30)}\log^3n$ and derivatives $n^{6-a(K-30)}\log^4n$. Both are $O(n^{-2})$ when $a(K-30)>20$, with room to spare.
- **Derivative along tuned curves (⟨2⟩4).** The frozen $f$ equals its assigned constant up to $O((x-x_0)^2)$ at every selected eigenvalue. So $f(D_\lambda)\Pi_{\rm cl}(\lambda)=c\,\Pi_{\rm cl}(\lambda)+O_n(\lambda^2)$ for whole clusters, degeneracies included. The derivative at 0 therefore isolates the target cluster product. The limiting list behaves the same way. The error budget is $C_K(1+t)^3n^{30a-\gamma/2}=O(n^{-\gamma/4})$ with $a=\gamma/512$.
- **Root and phase (⟨1⟩3).** $\sqrt{m^2+O(n^{-\gamma/4})}=m+O(n^{-\gamma/4})$ since $m\ge1$. If $P=|\phi\rangle\langle\phi|$ with $\langle\phi,W\Omega\rangle=iM$, then $G(W,E)=-iM\langle\phi,E\Omega\rangle$, so $\langle\phi,E\Omega\rangle=iG(W,E)/M=B$. The phase choice is correct, and $\theta'=\gamma/8$ is consistent.

## G2. Independent $q_1$ normalisation — PASS

**Analytic part (referee-supplied, Lamport form, for checking by a different model).**

*Inputs.* PR112.6 ⟨1⟩1: in the exponent a bond $iB\psi_x\psi_y$ contributes $B((-1)^y-(-1)^x)/4$ to the mass, and $m^{(1)}(w_1)=-1$. PR112.6 ⟨1⟩6: the plane equal-time pair is $\langle\gamma_x\gamma_{x+l}\rangle=-id_l$ with $d_l=(1-(-1)^l)/(\pi l)$. PR112 (16): $dc_*(0)[v]=m^{(1)}(v)/m^{(1)}(w_1)$. PR115.4 (3) and $c(u)=-\mathcal C_u(1)/(4\pi)$. PR115.1: $db[w_3]=-2$. *Output.* $dc_*(0)[q_1]=-8/(3\pi)$. The tuned Wick quadratic has the stated bonds. $\mathcal C_{q_1}(1)=2\sqrt2\log(1+\sqrt2)-8/3$. The $w_3$ term contributes $\mathcal C_{q_1}(1)/(2\pi)$ to $db$.

**⟨1⟩1.** The Wick quadratic of $q_1=\gamma_1\gamma_2\gamma_3\gamma_4$ is $d_1(b_{12}+b_{34}+b_{14})+d_3b_{23}$, with $b_{xy}=-i\gamma_x\gamma_y$.
**Proof.** Expand by Wick's rule. The contractions $\langle\gamma_1\gamma_2\rangle$, $\langle\gamma_3\gamma_4\rangle$ and $\langle\gamma_2\gamma_3\rangle$ equal $-id_1$ and leave $\gamma_3\gamma_4$, $\gamma_1\gamma_2$ and $\gamma_1\gamma_4$ respectively with sign $+$. $\langle\gamma_1\gamma_4\rangle=-id_3$ leaves $\gamma_2\gamma_3$ with sign $+$. The distance-two pairs vanish since $d_2=0$.

**⟨1⟩2.** $m^{(1)}(q_1)=+(3d_1-d_3)/2=8/(3\pi)$, hence $dc_*(0)[q_1]=-8/(3\pi)$.
**Proof.** ⟨1⟩1 is the one-site translate of the $q_0$ list of PR112.6 ⟨1⟩6. A one-site shift reverses every endpoint parity, so each mass contribution changes sign relative to $m^{(1)}(q_0)=-(3d_1-d_3)/2$. Apply (16) with $m^{(1)}(w_1)=-1$.

**⟨1⟩3.** For $X=\{1,2,3,4\}$ and $A\in\{\pi/2,3\pi/2\}$, $D_X=2\sin k\sin l\,(w-z)$ with $z=e^{-ik}$ and $w=e^{-il}$.
**Proof.** Shift rows by $x=1+x'$. This extracts $-zw$ from the determinant, so $D_{1234}=-zwD_{0123}$. The Vandermonde determinant on the nodes $(1,-1,z,w)$ gives $D_{0123}=-\tfrac12(z^2-1)(w^2-1)(w-z)=2zw\sin k\sin l\,(w-z)$. Finally $(zw)^2=e^{-2iA}=-1$.

**⟨1⟩4.** $\mathcal C_{q_1}(1)=-8\int_0^{\pi/4}\frac{\sin k\cos k\,\sin^2(\pi/4-k)}{\sin k+\cos k}\,dk$.
**Proof.** By ⟨1⟩3, $\operatorname{Re}(D_X\overline{B_{A,1}})=-\pi\sin k\sin l\,|w-z|^2$ and $|w-z|^2=4\sin^2((l-k)/2)$. The map $(k,l)\mapsto(\pi-l,\pi-k)$ carries the $3\pi/2$ interval onto the $\pi/2$ interval and preserves the integrand. On the $\pi/2$ interval, $l=\pi/2-k$.

**⟨1⟩5.** $\mathcal C_{q_1}(1)=2\sqrt2\log(1+\sqrt2)-8/3\approx-0.1737657$.
**Proof.** Put $t=\sin(\pi/4-k)$. Then $\sin k\cos k=\tfrac12(1-2t^2)$, $\sin k+\cos k=\sqrt2\sqrt{1-t^2}$ and $dk=-dt/\sqrt{1-t^2}$. So ⟨1⟩4 equals $-2\sqrt2\int_0^{1/\sqrt2}t^2(1-2t^2)/(1-t^2)\,dt$. The integrand is $2t^2+1-1/(1-t^2)$, whose integral is $4/(3\sqrt2)-\operatorname{artanh}(1/\sqrt2)$, and $\operatorname{artanh}(1/\sqrt2)=\log(1+\sqrt2)$.

**⟨1⟩6 (QED).** In PR115.4 the coefficient of $w_3$ is $c(q_1)=-\mathcal C_{q_1}(1)/(4\pi)\approx+0.0138278$. Its contribution to $db$ is $-2c(q_1)=\mathcal C_{q_1}(1)/(2\pi)\approx-0.0276557$.
**Proof.** ⟨1⟩5, the definition of $c$ in PR115.4, and $db[w_3]=-2$ from PR115.1 by linearity. As a cross-check, PR115.4 ⟨1⟩4 matches $c\cdot(-8\pi\ell)$ to $2\mathcal C(\ell)=2\ell\,\mathcal C(1)$, which gives the same $c$.

The tuned Wick bonds in units of $2/(3\pi)$ are $01{:}4$, $12{:}3$, $23{:}1+4$, $34{:}3$, $14{:}3$, from ⟨1⟩1 together with $+\tfrac{8}{3\pi}w_1$. They agree with Sol. I did not derive the quadratic part $-2/(3\pi)$ analytically. The diagnostic below confirms it to five digits.

**Diagnostic (numerical, not a proof).** I use the free NS ring with $L=4n$ Majoranas, $S_n(h_0)=-i\sum\gamma_x\gamma_{x+1}$ and the PR95 (11) word with bonds $(\tfrac12,1,1,1,\tfrac12)$ at $x=1,\ldots,5$. The creators are $b_k^\dagger=(2L)^{-1/2}\sum e^{ikx}\gamma_x$ with energy $4n\sin k$. The witness is $b_{j,n}=(i/2\pi)\overline{\langle\psi,W_1(w_1)\Omega\rangle}\langle\psi,E_1\Omega\rangle/|\langle\psi,W_1(w_1)\Omega\rangle|$, where $\psi=b^\dagger_{k_1}b^\dagger_{k_2}\Omega$ is the unique state in the window. I differentiate this exactly at first order: the direct term $nW_1(v)$, the ground correction through 2- and 4-particle intermediates, and the target correction through 2-particle intermediates. Every matrix element is an exact Wick Pfaffian. I also evaluated (3) by quadrature from the determinant definition. The scratch script is uncommitted. Results for $j=0$:

| $n$ | $db[w_3]$ | $db[\tilde q_1^{\rm tuned}]$ | $db[q_1+\frac{8}{3\pi}w_1]$ | contact (difference) |
|---|---|---|---|---|
| 40 | −1.98872 | −0.21467 | −0.24295 | −0.02828 |
| 160 | −1.9992933 | −0.2123616 | −0.2400564 | −0.0276948 |
| 640 | −1.9999558 | −0.2122163 | −0.2398744 | −0.0276581 |
| limit claimed | −2 | $-2/(3\pi)=-0.2122066$ | $-0.2398623$ | $\mathcal C/(2\pi)=-0.0276557$ |

The quadrature gives $\mathcal C_{q_1}(1)=-0.17376570610574$, $\mathcal C_{q_0}(1)=0$ and $\mathcal C_{u_A}(1)=0$, all to machine precision. In the same scheme the tuned $q_0$ derivative tends to 0, $|\langle\psi,W_1(w_1)\Omega\rangle|\to2$ with phase $+i$, and $b_{j,n}(h_0)=O(1/n)$. Changing the $w_1$ coefficient by 1% gives an imaginary part that grows linearly in $n$, so the value $dc_*(0)[q_1]=-8/(3\pi)$ is pinned. The $j=1$ witness gives $-0.24055$ at $n=160$ and tends to the same limit. The witness computed here is the PR115.1/PR116.8 object itself. With the derivative comparisons of PR116.8, its limiting derivative is $db(0)$ for PR116's $b$.

**Conclusion.** $db(0)[q_1-dc_*(0)[q_1]w_1]=-\tfrac{2}{3\pi}+\tfrac{2\sqrt2\log(1+\sqrt2)-8/3}{2\pi}\approx-0.23986$. The contact enters $db$ as $\mathcal C/(2\pi)$, not as $-\mathcal C/(4\pi)$. The latter is the coefficient of $w_3$, and the two differ by the factor $db[w_3]=-2$. This agrees with Sol's reading of the brief.

## Consistency and circularity — PASS

- **No dependence on PR115.** PR116 cites no PR115 result. A text search finds no PR115 identifier and no link to `energy-density.md`, and its register row lists none. The brief's statement that PR116.5 ⟨1⟩5 *uses* PR115.1 is inaccurate. That step cites PR110.1 ⟨1⟩4 and PR110.2 ⟨1⟩4 for its free signs. Its agreement with PR115.1 is a consistency check, which my $db[w_3]\to-2$ diagnostic also confirms. PR115.1 uses PR108.1, PR113.3, PR113.6, PR110.1, PR110.2, PR112.6 and PR114.5, and not PR116 or PR115.2–5. There is no circularity.
- **Same witness.** PR115.1's $P_{j,n}$ (NS$_+$, harmonic $+1$ relative to $\Omega_n$, window at $4\pi(j+1)$) and PR116.8's $P_{j,n}$ are both the rank-one projection onto the same eigenvector for large $n$. $g=PW_1(w_1)\Omega$, $\|g\|=M_{j,n}$, and $b_{j,n}=(i/2\pi)\langle g,PE_1\Omega\rangle/\|g\|=B_{j,n}/(2\pi)$. $E_{\ell,n}$ comes from PR1 §1 in both studies, and both use inner products linear in the second argument. Normalisation, sign and phase coincide.
- **The hypotheses match.**
  - (V): PR116.7 with $A=B=E$ gives the masses $\pi^2v_\sigma^2(z-z')^2$ at $2\pi v_\sigma|\ell|$ and $(2\pi\ell b)^2$ at $2\pi(v_+r_1-v_-r_2)$. These are PR115's masses with $B=|b|$, bounded and nonnegative. The error $O(n^{-\gamma/2})\subset O(n^{-2\theta'})$ is uniform on compact $J\subset(0,\infty)$ and in $p$.
  - $(V_\times)$: PR116.8 gives $\|g\|\ge\tfrac12$ and $b_{j,n}=b+O(n^{-\theta'})$ uniformly, with $b$ real analytic, hence $C^1$, on a neighbourhood of $h_0$ in the tuned surface.
  - These are exactly PR115.2's (V) and $(V_\times)$, with $\theta=\theta'$. PR115's closed tuned subball must be taken inside PR116's final ball. PR115 already allows this.

## Findings

All findings are MINOR. None is blocking.

- **W1 (MINOR, wording, PR116.4 ⟨1⟩4).** The relative bound omits the slope mismatch. Optional insertion after "The inverse identity, (17) and step 2 give relative bounds $C(nr^{1+\theta}+r^2)$ in units of $1/|(q,\omega)|$." The added claim in Lamport form (referee-supplied):
  > **⟨2⟩1.** At the stop $\|a_j-a(p)\|+\|b_j-b_{\rm RG}(p)\|\le Cr^\theta\le Cnr^{1+\theta}$ and $|m_j|\le Cr^{1+\theta}$.
  > **Proof.** At $c_*(p)=0$, (17) gives $[Z_j-Z^\#(p)]_r\le C|p|2^{-j}=C|p|(r/r_0)^\theta$, and $Z^\#$ has zero mass. Read off the three terms of $[\cdot]_r$ in PR112 (2). Use $nr\ge n^\epsilon\ge1$.
  > **⟨2⟩2 (QED).** The slope change is included in the relative bound $C(nr^{1+\theta}+r^2)$.
  > **Proof.** ⟨2⟩1, together with the relative perturbation of the inverse in units of $1/|(q,\omega)|$.
- **W2 (MINOR, wording, PR116.4 ⟨1⟩1 ⟨2⟩2).** After "The double mark has torus diameter at least $ns_0$ at every external configuration," optionally add "and $\rho(t)\ge\eta^{M-4}t^M$ with $rns_0\ge s_0n^\epsilon$." This is the one-line justification of the unweighted bound. Referee-supplied, to be checked as part of W1.
- **W3 (MINOR, wording, PR116.6 ⟨1⟩5 ⟨2⟩3).** Optionally note that $F$ is analytic across $v_+=v_-$ because the eigenvalues $4v_+$ and $-4v_-$ never meet, so continuity is all that is needed.
- **W4 (MINOR, wording, brief and register only).** PR116 does not depend on PR115. The coordinator's description should say "consistent with PR115.1", not "uses PR115.1". No change to PR116 is required.

## What I checked, what I could not check, what I skipped

- **Checked.** All of the focused scope: G1, PR116.2, .3, .4 (including the three repaired lines), .6, .8, G2, and consistency with PR115. For G1 I also checked PR116.1 (both estimates) and PR116.7 ⟨1⟩1–3.
- **Not re-reviewed.** I did not re-review the reviewed inputs PR112 and PR113 beyond the cited statements. PR116.2 inherits PR112.3's tree and Pfaffian combinatorics, which I checked only at the modified points: the weights, the two roots and the deleted edge.
- **Skipped.** PR116.5 ⟨1⟩1–4 and ⟨1⟩6 were read for conventions only. I spot-checked the free values in ⟨1⟩5, including $m(w)=2$, and the $n$-power bookkeeping of ⟨1⟩1. PR116.7 ⟨1⟩4 was read only. PR116.1 was checked only as far as G1 requires.
- **Diagnostics only.** The G2 quadratic part $-2/(3\pi)$ and the full derivative are confirmed numerically, not proved.

**Signed verdict — Claude Opus 5.5.** ACCEPT on the focused scope, for `research/reconstruction/energy-insertion.md` at SHA-256 `20b5d1d1dfb214d7d9dda1bddff58e56969df76384078e2ebfd0786a514d03b0`.
