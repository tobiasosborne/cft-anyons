# Review of PR112: one mass tuning for every small even Ising interaction

*Referee: Claude Opus 5.5. 20 December 2026.*
*Object: research/reconstruction/mass-flow.md, 642 lines, by GPT-6.3 Astra, SHA-256 `ee4b0b43e48844de96c5e9587b8c25995192ea2ed052094fd059455ce6715ed4`. The hash was checked before and after reading.*
*Inputs opened: ising-trace.md (PR111.5, all of §§1–7), ising-quartic.md §1 (PR111.1 ⟨1⟩1), and the section headings that the links in PR95, PR108 and F7 point to.*

## Verdict

PR112.1–PR112.10, including PR112.8a, follow as stated from their named inputs. I found nothing fatal and no gap. The eight findings below are all minor: notation, the stated order of constants, and three sentences that should be made explicit. None of them changes a statement or a constant. My readings of the steps the author asked referees to attack first (§6 steps 2–5, §7 steps 3–5, §8 steps 1–6, §9 steps 1–5) are given under the brief's points 1–10. The last section lists the steps I checked against the PR111.5 template without rederiving them line by line.

## The ten points of the brief

**1. Order of constants (§§2–3, used in §§8–10).** $K_0$ is absolute. On a shell (§2 ⟨1⟩3), §2 ⟨1⟩1 gives $\|(D-\chi Z)^{-1}\|\le 2\|D^{-1}\|\le c/s$ on $s\ge\delta r$, with $c$ fixed by $z_*$ and the sine bound. The normalised count of an annulus is at most $cs^2$ because $s\ge\delta r\ge1/d$. So the dyadic sum is at most $4cr$, independent of $\delta$. For the real terminal covariance (§2 ⟨1⟩4), (7) has an absolute constant: $2\sin q\,\sigma_3-i\chi mJ$ is Hermitian, $\sigma_3$ anticommutes with $J$, and so its square is $(4\sin^2q+\chi^2m^2)I$. The plane sums to zero. In case 1 the grid annuli all have $s\ge\pi/d$. In case 2 the disc $s\le1/d$ contributes at most $(C/d^2)(C/|m|)\le C/d\le Cr$. Hence $h'\ge4\max(1,c_1)$, where $c_1$ contains only combinatorics and $K_0$, is fixed before $\lambda_0$ and $\delta$.

Later steps meet three constants that depend on $\delta$ or $H_0$:
- the tree integral $C/R$ of the massive terminal covariance (§9 ⟨1⟩2), which depends on $|m_I|/R\in[c,C]$ with $c\sim\delta/H_0$;
- the tree integral $C/r$ of the §10 terminal, which depends on $|\omega|/r\ge\pi\delta$;
- the derivative constants of §6 step 4.

Each enters the connected series only as $c_{\rm term}^{m-1}w^m$ or outside any norm. Each is beaten by shrinking $\rho$, which comes last. None of them enters a Pfaffian or a leg weight. §8 uses no terminal connected expansion at all: (29) replaces it.

**2. The jet (§4).** I rederived (10) by acting with $M_{c(x)}$ on $e^{i((\nu'+q)x+\omega t)}$ and expanding the class dependence in $e^{i\pi jx/2}$. The output at $\nu+q$ has coefficient (10). The shifts $\pm\pi/2$ land in $|k'\mp\pi/2|<\pi/4$, outside both cutoff supports since $4R<\pi/4$. So only the shifts $0$ and $\pi$ survive, and the smoothed quadratic is exactly the symbol $P_R^2M$ in (3).

Antisymmetry gives $M(q,\omega)^t=-M(-q,-\omega)$. I used $e^{2i\nu x}=1$ to identify $-(\nu+q)$ with patch $\nu$ at $-q$. So the constant is a multiple of $J$ and the two slopes are symmetric. Reality gives $\overline{M(q,\omega)}=-M(-q,\omega)$, which makes $m$, $a$ and $b$ real.

At arity four, fix the base and offsets and replace each envelope centre by the base, keeping the phases $e^{i\nu_i(\cdot)}$. Each leg becomes a constant phase times $f_{\nu_i}(w_i)$. Two of the four labels coincide, so $\int f_\nu\psi\wedge\int f_\nu\psi=0$. The anchor class plays no role at a fixed base.

Delocalisation costs $cRD_y\le c\lambda(1+rD_y)^4$ when $RD_y\le1$. When $RD_y>1$ it costs $(1+RD_y)^4\le16\lambda^4(rD_y)^4\le16\lambda(1+rD_y)^4$.

At arity two the remainder kernel of each entry is $\int\mu_{\nu\nu'}(dy)[p''_R(z-y)-p''_R(z)+y\cdot\nabla p''_R(z)]$, where $\mu_{\nu\nu'}$ is the class-averaged phased measure in (10). It costs at most $c\lambda^2(1+r|y|)^4$, as stated. The constant (mass) is subtracted together with the slopes. The arity-six-and-above bound $\lambda^{-2}(h'B\sqrt\lambda)^b\le(h'B)^6\lambda$ and the torus bound $c\lambda^{-1}$ check.

**3. The recursion (15) and the torus error.** The jet and the part of arity at least four are computed from $\mathcal T(W_j)-\mathcal T((W_j)_2)$. This works because a zero-jet quadratic on the patches regenerates neither a jet nor arity above two (§4 ⟨1⟩6). Connected quadratic graphs are paths or cycles. A path's symbol is a product at one $(q,\omega)$ that contains a shell factor vanishing on $s<\delta r$. The Lipschitz bound on the ball of radius $\mathfrak w_j$ then gives $v_j$ in both places. The arity-four gain of (11) gives $v_{j+1}\le(c\delta+c_\delta\mathfrak w_j)v_j$.

The torus error carries an unsubtracted relevant quadratic and grows by $\delta^{-1}$ per step. Since $t_{j+1}=\delta^{-4}t_j$, I get $e_{j+1}/(|p|2^{-j-1}t_{j+1})\le2\delta^3[(c+1)M'+c_\delta M]\le M'$ under the stated conditions $2(c+1)\delta^3\le1/2$ and $M'\ge4\delta^3c_\delta M$. So $t_j$ absorbs the growth with net factor $\delta^3$.

**4. Tuning (§6 steps 2–5).** The choices run in this order:
1. the high $s$-disc, inside the §5 ball;
2. $\lambda$, with $2\lambda<z_*\delta$;
3. $\varepsilon$, with $C\varepsilon/\lambda<1/100$, $2\delta+C\varepsilon/\lambda<1$ and $C\varepsilon\le\lambda/4$;
4. $H_0\ge4/\lambda$;
5. $\rho$.

The constants $C$ in ⟨2⟩2 come from (13) and do not involve $\lambda$ or $\varepsilon$. So the order is not circular.

I checked the contraction margins.
- ⟨2⟩3: $|z|\le2\lambda\delta r_j+C\varepsilon2^{-j}r_j<\lambda r_j$.
- ⟨2⟩4: the derivative product, using $|(1+d)^{-1}-1|\le2|d|$.
- Step 3 ⟨2⟩2: $3/16+5/4<3/2$, and the Lipschitz constant $8/7$ of the inverse.
- Step 4 ⟨2⟩2: the Cauchy discs of radius $\lambda r_i/2$ stay inside chart $i$, because $|c_*|\le\lambda r_j/4\le\lambda r_i/4$. The backward sum $\sum_{i<j}(2\delta)^{-i}\le C(2\delta)^{-j}$ holds.

The $s$-dependence of the covariance needs no separate treatment. The maps are jointly holomorphic in $(W,Z)$ by §3, and only Cauchy estimates of increments bounded through (13) are used.

The Taylor step gives
$$|m_j-\alpha c_*|/r_j\le C|v|2^{-j}(1+H_0^{-1}+H_0^{-2})+C|c_*|/H_0,$$
with no use of the sign of $c_*$. Uniqueness, reality and the first-order formula also check. For reality, the iterations are real on real data. For the first-order formula, contractions after level $i$ occur only where every earlier $P_{r_{i'}}=1$, and the error from $C_{r_j}(0)$ is $O(r_j)$.

The value $8/(3\pi)$ is right. I redid all six contractions of $-\psi_0\psi_1\psi_2\psi_3$ with $E(\psi_0\psi_l)=-id_l$. The pairs $(0,1)$, $(1,2)$, $(2,3)$ give $id_1$; $(0,3)$ gives $id_3$; $(0,2)$ and $(1,3)$ vanish. The rule $B((-1)^y-(-1)^x)/4$ comes from (10) with the antisymmetrised kernels $M_x(\delta_{x-y})=iB$ and $M_y(\delta_{y-x})=-iB$. It gives $m^{(1)}(q_0)=-(3d_1-d_3)/2=-8/(3\pi)$ and $m^{(1)}(w_1)=-1$. The diagnostic below confirms both the value and the sign.

**5. The identity (25) and its continuation (§7 steps 3–4).** In the hole, $C_{r_i}(Z_i)=C_{r_{i+1}}(Z_i)=(D-Z_i)^{-1}$ on the grid, so $C_{r_i}=G_{r_i}+C_{r_{i+1}}$ exactly. For the change of Gaussian, a two-generator check confirms $E(\psi\psi^{\mathsf T})=A^{-1}$ for $e^{-\frac12\psi^{\mathsf T}A\psi}$. Adding $\frac12\psi^{\mathsf T}M\psi$ gives $(C^{-1}-M)^{-1}$ and the factor $\det(1-CM)^{1/2}$. The covariance and the jet quadratic are both defined through the kernel convention (3), and the free hopping has exponent symbol $-2\sin k'$, matching $-D$. So the block product is $C(p)\mathcal JK(p)$, and the identity $I-\chi(D-\chi Z_{i-1})^{-1}\mathcal JK=(D-\chi Z_{i-1})^{-1}(D-\chi Z_i)$ holds.

The continuation is sound. What is continued is the top exterior coefficient. It is a polynomial in $Z_l$ and in finitely many band Fourier coefficients of $\Pi W_l+E_l$, with the fixed nonzero $D/\chi_{r_l}$ on the band, so it has no poles. The Gaussian ratio is divided out only at the real endpoint. There it is nonzero, and its branch equals $\exp(AU^T)$ by continuity along $tZ_l$, using the positivity of step 1. The chart is open and connected, contains $0$ and the real $p$ (since $|c_*|\le\lambda r_{j_*}/4$), lies in the §5 ball, and satisfies the torus condition $r_{j+1}d\ge1$ for $j<j_*\le J_d$. The empty band gives $T_{\rm end}=1$.

**6. One bulk number.** $I$ depends only on $c_*(p)$, $H_0$, $r_0$ and $\delta$. The $f_j$ and $D_j^{\rm sc}$ are plane quantities. $B_{\rm last}$ in (31) is a plane quantity defined for every real $p$ with $c_*\ne0$, whatever $n$, and $j_*$ does not enter (22). So $\mathcal B(p)$ is independent of $n$, $u$ and $\sigma$. It is real by §3 reality and the $\omega\mapsto-\omega$ symmetry. It is not continuous in $p$ at $c_*=0$, and nothing requires that.

**7. The window (§8).** For (27), $r\in[\max(1/d,H_0|c_*|),\max/\delta)$ with $d=4n$, so $1/4\le nr\le CQ$.

For (28): there are at most $CQ$ labels per frequency, including flavours. The $l$-th nonzero frequency gives values at most $C/|\omega|\le C\beta/l$, and the NS zero frequency gives values at most $C/|q|\le CL\le C\beta$. So $s_i\le C\beta Q/i\le CuQ^2/(ri)$.

For (29), with arbitrary repetitions: $|\det(E\mathcal CE^{\mathsf T})|\le\prod_{i\le2l}\sigma_i(E)^2\prod_{i\le2l}s_i$ by Horn's inequality, and Hadamard gives $\prod\sigma_i(E)\le(Cr)^{2l}$. Repeated points give equal rows and zero, consistent with $\psi(z)^2=0$, and $2l>M$ gives zero. Taking the square root gives $r^l(CuQ^2)^l/\sqrt{(2l)!}\le r^le^{CuQ^2}$; the supremum over $l$ is at $l\approx x/2$. The exponential is paid once per term of the exponential series in (30). So the error is $e^{CuQ^2}$, linear in $u$, and not $e^{Cu\log u}$ or $e^{Cu^2}$.

For (30) and step 5 I recomputed $e^{CuQ^2}(e^{Ar^2w}-1)$ and $Cu^2Q^3 2^{-j_*}$. The bound $C_X=C(1+X)^2$ absorbs every polynomial prefactor because $u\ge4$. Positivity: $|T_{\rm end}-1|<1/2$, and $F=T_{\rm end}\times(\text{positive})$ is real.

**8. The massive side (§9).** I checked:
- $|\alpha c_*|\ge3\delta R/(4H_0)$, so a single decrease of $\rho$ fixes the sign and the scale $[cR,CR]$ of every mass on the segment.
- The rescaled symbol of $C_R(Z_I)$ is smooth, because the mass is bounded below on the scale $R$. So (5) holds by Poisson summation.
- $Y$ gives $Rd\ge4H_0y\ge1$ and $|m_I|d\ge1$. So case 2 of §2 ⟨1⟩4 gives the reserved $K_0$ and $j_*=I$.
- The parameter $z$ in $E\exp(zW^T)$ is polynomial in $z$ and equals $\exp(Af^T_{\rm end}(zW^T))$ on a disc of radius greater than one.
- The final error is $CAR^2(Rd)^{-4}=C(u/4)(Rd)^{-2}\le C(4H_0y)^{-2}$.

The constants depend on $|m_I|/R\in[c,C]$ only, so they are uniform as $y\to\infty$. The plane quantity (31) satisfies $|B_{\rm last}|\le C_{\rm last}r_I^22^{-I}$ for every $p$ with $c_*\ne0$, so it is admissible in §§7–8.

**9. Short scaled time (§10).** With $d=\beta$ and $1\le r\beta<1/\delta$ there are $O(1)$ frequencies, all with $|\omega|\ge\pi\delta r$. Per frequency the spatial kernel is $C_M(1+r|x|)^{-M}$, and summing over a period costs $C/r$ for any number $Lr\le4/(u\delta)$ of spatial modes. The Pfaffian bound is case 1 of §2 ⟨1⟩4. The final arithmetic is $Ar^2=(L/\beta)(r\beta)^2<4\delta^{-2}/u$. The bulk is the same $\mathcal B$, with $B_{\rm last}=0$ because $c_*=0$.

**10. Abstract and scope.** They do not claim more than §§1–10 prove. (34) is two-sided, which is stronger than the interface asked for. The §8 range $4\le u\le\kappa_X\log n$ contains the range $u\log u\le\kappa_X\log n$. The scope paragraph correctly disclaims the two R parity bottoms, matching, levels, preparation, energy modes and speed.

**Adversarial cases.**
- *Small $k$, $n$ near $2k$:* only $4k<4n$ is needed, so the indices of a vertex are distinct modulo $L$.
- *$c_*$ of either sign:* the sign is used nowhere in §6, and §9 uses only $|c_*|$.
- *$c_*$ comparable to $r_j$:* the flow stops at $I$.
- *$c_*$ too large for any shell:* excluded, since $H_0|c_*|\le r_0$ gives $I\ge0$, and $I=0$ is handled.
- *Complex $p$ in §6:* checked.
- *R seam with antiperiodic time:* $(0,0)$ is never on the grid.
- *Empty band:* $T_{\rm end}=1$.
- *Purely quadratic $p$:* $v_j=0$ and $Z_j=Z_0$ for all $j\ge0$, so $c_*$ is the zero of $m_0(v+sw_1)$. This agrees with the exact Schur-complement criterion $\det(-im_0J)=0$. In (17) the mismatch is $|m_0(p)-\alpha c_*|=O(c_*^2)$ with slope errors $O(|c_*|)$. (26), (32) and (34) then compare exact Gaussians and are consistent.
- *$p_{\ge4}=0$ in (13):* all jet increments vanish, as they should.

## Verdicts by output

| Output | Verdict | What I recomputed |
|---|---|---|
| PR112.1 | accepted | trace-orthogonal coefficients, class permutation under reanchoring, Hermitian sign $(-1)^{b/2}$ |
| PR112.2 | accepted | point 1, (6) for real jets, smoothness of $G_r$ across $s=\delta r$ |
| PR112.3 | accepted | (9) with class-restricted bases, root average, reality sign $(-1)^{D_0-b/2}=(-1)^{b/2}$ |
| PR112.4 | accepted | point 2 |
| PR112.5 | accepted | point 3, (14), the closing of ⟨2⟩1–⟨2⟩2 |
| PR112.6 | accepted | point 4, (17), $8/(3\pi)$ |
| PR112.7 | accepted | positivity, (24) by Poisson summation with $M=6$, point 5, the $2\delta^2$ backward sum for $R_{\rm pre}$ |
| PR112.8 | accepted | point 7 |
| PR112.8a | accepted | $n\ge\max(N_X,e^{u/\kappa_X})$ and the translation law |
| PR112.9 | accepted | point 8 |
| PR112.10 | accepted | point 9 |

## Findings

All eight are MINOR. No statement or constant changes.

- **m1. Notation (throughout).** Several symbols carry more than one meaning:
  - $\lambda$: the smoothing ratio of §4, the mass-disc width of §6, and the coupling $\lambda'$ of §8a;
  - $M$: kernels $M_c$, constants $M,M'$ (§5 ⟨2⟩2), the label count (§8 ⟨1⟩2) and decay orders;
  - $K$: kernels, and the constant of §10;
  - $C$: covariances and generic constants;
  - $u$: the site $u^2$ and the scaled inverse temperature;
  - $J$: the mass matrix, and the jump of PR111.5 cited in §2.

  The clash of $\lambda$ is the most confusing, because §6 ⟨2⟩1 requires $2\lambda<z_*\delta$ while $\delta$ itself was a $\lambda$ in §4. Rename one of them.
- **m2. Order of constants (§2 "Order of constants").** $H_0$, chosen in §6 ⟨1⟩4 ⟨2⟩2 as $H_0\ge4/\lambda$, is missing from the list. It must come after the transverse radius and before the working ball. The reason is that $\rho$ is restricted by $H_0|c_*|\le r_0$ (§6 ⟨1⟩7) and again by §9 ⟨1⟩1. Add it to the sentence.
- **m3. Wording of the fixed point (§6 ⟨1⟩2 ⟨2⟩1).** "Solve $s=s+m_0(v+sw_1)-z$ by iteration" should read "iterate $s\mapsto s+m_0(v+sw_1)-z$". As an equation it reduces to $m_0=z$, which is the intended content. The bound $1/32$ is conservative: $|1/x+1|\le(1/64)/(63/64)$.
- **m4. The domain of PR112.6.** The "ball larger than the working ball" is constructed as the product $\{|v|<\varepsilon\}\times\{|s|<\sigma_0\}$ in the fixed splitting. Say so, since uniqueness ("small") refers to this product.
- **m5. The Gaussian convention (§7 ⟨1⟩3 ⟨2⟩2).** Add one sentence fixing the Grassmann convention: $E(\psi\psi^{\mathsf T})$ is the inverse of the matrix of $e^{-\frac12\psi^{\mathsf T}A\psi}$. Say that the covariance and the jet quadratic share the kernel convention (3). With $2\times2$ blocks, a transposed convention on one side would break the displayed identity. As written the identity is correct, but this is the place a reader will check.
- **m6. A free strengthening of (24).** By (17), $[Z_j-Z^\#]_{r_j}\le C\min(|p|,2^{-j})$, so also $|D_j^{\rm sc}|\le Cr_j^2|p|$ and $\mathcal B(p)=O(|p|)$. Worth stating, since $\mathcal B$ is otherwise only shown to be finite.
- **m7. "Absolute threshold" (PR112.9).** $Y$ is called "an absolute threshold depending only on the fixed choices". It depends on $H_0$ and $\delta$, so drop "absolute".
- **m8. The exponent $\theta$.** $\theta=\log2/\log(1/\delta)<1/2$ because $\delta<1/4$. Stating $\theta\in(0,1/2)$ would make the strength of (26) visible.

## Checked against the PR111.5 template only

The following I compared with the cited PR111.5 steps and the hypotheses that changed, without rederiving every sign:
- the image sums and the high-field jump construction (§2 ⟨1⟩2, which cites PR111.5 §2 ⟨2⟩2–3);
- the sign bookkeeping of the unfolding with four classes (§3 ⟨1⟩4: $4\mid L$, even lists, $\xi(\ell_i)^{b_i}=1$);
- the marked-pair estimate (§3 ⟨1⟩5);
- the iteration of the free expansion (§1 ⟨1⟩3, PR111.5 §1 ⟨1⟩4).

In each case the only changed hypotheses (four anchor classes, two flavours, complex $Z$ in the covariance, arities up to $4k$) do not enter the template's argument. I left no step unread.

## Diagnostics (not part of any proof)

The check uses the free periodic and antiperiodic Majorana chain $-i\sum\gamma_x\gamma_{x+1}$, with exact Gaussian ground states and $L=4n$. The NS chain at $L=400$ gives $\langle\gamma_0\gamma_1\rangle=-0.636626i$ and $\langle\gamma_0\gamma_3\rangle=-0.212226i$, against $-id_1=-0.636620i$ and $-id_3=-0.212207i$. So both the sign and the value of $E(\psi_0\psi_l)$ used in §6 ⟨1⟩6 are confirmed. The ratio of first-order R parity splittings, split$(q_0)$/split$(w_1)$, is

| $n$ | ratio |
|---|---|
| 4 | 0.8490883 |
| 8 | 0.8488423 |
| 16 | 0.8488274 |
| 32 | 0.8488264 |

against $8/(3\pi)=0.8488264$. The sign is positive. The excess at $L=16$ is $2.6\cdot10^{-4}$, against $8\pi^3/(15L^4)=2.5\cdot10^{-4}$ from the interface.

## Signature

Claude Opus 5.5, 20 December 2026, on research/reconstruction/mass-flow.md with SHA-256 `ee4b0b43e48844de96c5e9587b8c25995192ea2ed052094fd059455ce6715ed4`.

- **Accepted as stated:** PR112.1, PR112.2, PR112.3, PR112.4, PR112.5, PR112.6, PR112.7, PR112.8, PR112.8a, PR112.9, PR112.10.
- **Accepted with named repairs:** none. The minor items m1–m8 are recommended edits and do not condition acceptance.
- **Not accepted:** none.
