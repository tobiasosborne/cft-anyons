# Independent referee report on PR150.1–3

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

Reviewed [the row module](../../../reconstruction/branching-return/rows.md), all of §§1–3, at SHA-256
`a309daff07c97986166d52d9e731276b02a93225dcdbd51b1ce99455043dae05`. The verdicts apply to those bytes only.

## Verdict by output

| Output | Verdict | Actual assumptions |
|---|---|---|
| PR150.1, one positive row on every puncture | **Accepted.** Clarify the citation of F23.1 (finding 1). | $\operatorname{Rep}G$ with its ordinary fibre functor, the site $Y$, the shear and the coefficient of the difference. |
| PR150.2, spectrum, offsets, bulk term, gap, heat, charges and limit | **Accepted.** All constants were rederived. Clarify what sets the zero and the speed (findings 2, 3). | PR150.1 with $A=B(1+\lambda B^*B)$, $\lambda\in[0,1]$. The zero and the unit slope of $A$ at $k=0$ are supplied. |
| PR150.3, finite turn (7) | **Accepted at $\lambda=0$**, for all positive multiples of four, as a scalar identity. | PR150.1–2 at $\lambda=0$. |
| PR150.3, limiting turn and unit column | **Accepted** for every $\lambda\in[0,1]$, as scalar identities at each $b>0$. | PR150.2 for all $\lambda$, and (7) at $\lambda=0$. |

I found no counterexample and no circular step. No finding blocks later modules. The module proves **no** marked return, invariant step, conformality, local word net or PR0 condition, and it says so for the marks. C1 below gives a massive row on the same site that satisfies PR150.1 and the exact turn (7).

## What is chosen and what is derived

| Chosen in the input | Derived from the row |
|---|---|
| $G$ and the fibre functor, $Y=\Lambda(\mathbb C^2\otimes F)$ with $F=V\oplus\bar V$ | Every simple of $Z(\operatorname{Rep}G)$ occurs at bounded energy |
| The shear $M$, hence one-particle determinant one and the pair $e^{\pm\gamma}$ | $2\cosh\gamma_\lambda=2+f^2$ at every finite size |
| $A$ vanishes at $k=0$, because it contains the difference $1-u$ | Zero modes occur exactly where $T$ has eigenvalue $-1$ |
| $A$ has slope one at $k=0$ | Linear frequencies $2\pi\lvert r+\alpha\rvert$ |
| Four cells per length unit and four rows per time unit, $\lambda\in[0,1]$ | The $\lambda$-independence of the limit |
| The scalar has the form $e^{-nDF}$ per row, common to all seams | The value $F_\lambda$, the constant $C=\pi D/6$ and the offsets $\Delta_T=2\pi\sum\alpha^2$ |
| The doubled flavour | An invariant reference wedge with trivial shift |

No Hamiltonian, target central charge or target spectrum enters the inputs. The free one-particle structure does. The spectrum follows from it by exact diagonalisation.

## What was checked

### PR150.1

**The fibre and the multiplicities (⟨1⟩1 ⟨2⟩1).** For $z=(g,\pi)$ the underlying representation is induced from $C_g$, so $\operatorname{Hom}_G(z,Y^{\otimes n})=\operatorname{Hom}_{C_g}(\pi,Y^{\otimes n})$. The norms differ by the constant factor $\lvert[g]\rvert$. Summing over $z$ with multiplicity $\lvert[g]\rvert\dim\pi$ gives one copy of $Y^{\otimes n}$ for each $g\in G$. The unit puncture is the $G$-invariant part at $g=1$ and contains **both** parities.

**The wrap and the parity (⟨1⟩1 ⟨2⟩2).** Let $m$ be the total degree and $p$ the degree of the last cell. On the ordered wedge
$$
 \Gamma(u)(y_0\wedge\dots\wedge y_{n-1})=(-1)^{p(a+1)}(-1)^{p(m-p)}\,(R(g)y_{n-1})\wedge y_0\wedge\dots\wedge y_{n-2}.
$$
For $m\equiv a$ the two signs cancel, since $p(m-p)\equiv p(a+1)$ modulo two. Thus $\Gamma(u)$ is the ordinary shift of A1 with no residual sign. Its $n$th power is $(-1)^{(a+1)m}\Gamma(R(g))=\Gamma(R(g))$, because $a(a+1)$ is even. On $(g,\pi)$ this is the scalar $\pi(g)$, the twist $\theta_z$ of A1.4.

**Strings and small sizes (⟨1⟩2).** Expansion gives $A=1-u+\lambda(3-3u+u^2-u^{-1})$, so the powers are $-1,\dots,2$ as stated. The factor for $u^2$ acts on cells $i,i+1,i+2$ and carries the exterior sign of the middle cell. It is even, so $\Gamma(X\oplus1)=1\otimes\Gamma(X)\otimes1$ on ordered cells with no string outside. At the wrap it is the conjugate of a bulk factor by $\Gamma(u)$, hence by the categorical shift. At $n=4$ the supports have three of four cells, so A1 §2 applies to each factor. All factors commute and their nilpotent parts multiply to zero.

**Positivity (⟨1⟩3).** $T^{\rm raw}_n=\Gamma(M)\Gamma(M)^*$ is positive and invertible. For any $P,Q\ge0$ the matrices $(X_i^*PX_j)$ and $(\operatorname{Tr}X_i^*PX_jQ)$ are positive, for arbitrary bounded maps between punctures. An odd middle interval splits through $\Gamma(M)$, so no square root of a row is needed. This is reflection positivity in **time** only.

### PR150.2

**Eigenvectors (⟨1⟩1).** The wave $e^{-ikj}$ has $u$-eigenvalue $e^{ik}$, and the wrap requires $e^{ikn}=-e^{2\pi i\alpha}$. Here $z=-ie^{ik/2}\operatorname{sgn}k$, which gives $Hw_\varepsilon=-\varepsilon\operatorname{sgn}(k)w_\varepsilon$. With $\sigma=\operatorname{diag}(1,-1)$ one has $U_\lambda=e^{\theta\sigma H}$ and $U_\lambda HU_\lambda^*=\cos2\theta\,H+\sin2\theta\,\sigma$. The traceless part of $MM^*$ is $f(H+\tfrac f2\sigma)$, so $\tan2\theta=f/2$. The eigenvalue on $U_\lambda w_\varepsilon$ is $e^{-\varepsilon\operatorname{sgn}(k)\gamma}$, as used.

**Zero modes and endpoints.** For $\alpha\in(-1/2,1/2]$ and half-integer $\lvert r\rvert<n/2$ the momenta lie in $(-\pi,\pi]$ and are distinct. The conjugate copy uses $[-\pi,\pi)$.

- $k=0$ occurs only for $(r,\alpha)=(-\tfrac12,\tfrac12)$ and its conjugate $(\tfrac12,-\tfrac12)$. Both lines then have eigenvalue one, and the rule $\varepsilon r<0$ fills exactly one.
- $k=\pm\pi$ is strict, and the sign convention agrees with the representative used in $w_\varepsilon$.
- The reference has $nD$ particles with $D$ even. A seam with $a=1$ therefore needs an odd number of flips. Since $\rho(g)$ always has eigenvalue one, $T$ has eigenvalue $-1$ on every such seam, so the odd parity costs nothing.

**Bulk term and offsets (⟨1⟩2).** The expansion of the sample minus the cell mean and the telescoping identity $h\sum l'=-\tfrac{h^2}2\sum l''+O(h^2)$ give the coefficient $\tfrac12(\delta^2-\delta+\tfrac16)$. With $\delta=\tfrac12+\alpha$ and $l'(1)-l'(0)=-4\pi$ this is $\pi/6-2\pi\alpha^2$ per line. The error is $O(n^{-1})$ uniformly, because $l$ is smooth on the **closed** interval, jointly with $\lambda$. The endpoint cases $\delta=0,1$ sample the point where $l=0$.

**Offsets in closed form.** Let $o$ be the order of $g$. Summing $\alpha^2$ over the roots of unity gives
$$
 \Delta_T=\frac{\pi d}3\Big(1-\frac1{o^2}\Big)\ \ (a=0,\ o\text{ odd}),\qquad
 \Delta_T=\frac{\pi d}3\Big(1+\frac2{o^2}\Big)\ \ \text{otherwise}.
$$
This vanishes only at $(a,g)=(0,1)$, as claimed. The first excitation of the identity seam has two flips and energy $2\pi$. The limiting joint gap is thus the smaller of $2\pi$ and the least nonzero $\Delta_T$.

**Unique joint vacuum and charges (⟨1⟩4).** Occupied lines pair as $(\varepsilon,r,\alpha)\leftrightarrow(-\varepsilon,-r,-\alpha)$ with conjugate flavours. All determinants and momenta cancel, so the reference is $C_g$-invariant with trivial shift. The two-flip witness uses the indices $\tfrac12,\tfrac32$, which exist already at $n=4$. Its flavour is $V\otimes V$ restricted to $C_g$. This contains $1\otimes V$ and so every simple of $C_g$. Two flips give the required even parity.

**Spins.** A flip changes the shift by $e^{\pm2\pi i(r+\alpha)/n}$. Over the full ring each flip gives $(-1)^{a+1}$ times its $g$-eigenvalue. With the number of flips congruent to $a$ these signs cancel, and the full turn is $\pi(g)$. The two values of $\varepsilon$ are the two directions of motion.

**Heat and convergence (⟨1⟩3, ⟨1⟩5).** The function $\gamma_\lambda/x$ is continuous and positive on $[0,2]\times[0,1]$ with value one at $x=0$. The two-sided bounds, the majorant and the growth $K/\beta$ follow, with the zero modes contributing a bounded factor. Dominated convergence gives trace norm at $b>0$ uniformly in $\lambda$. For $m_n/n\to0$ the limit is the identity on the flip space.

### PR150.3

**Finite identity.** Let $D_{n,m}(\tau,\nu)$ be the product of $4-2\cos k-2\cos l$ over $e^{ink}=-\tau$, $e^{iml}=-\nu$. Both forms of the product in ⟨1⟩2 were expanded and agree, including for a vanishing factor. The area scalar is $e^{-nmDF_0}$. The identity $D_{n,m}(\tau,\nu)=D_{m,n}(\bar\nu,\tau)$ and the symmetric sign $(-1)^{ab'}$ give (7). All allowed sizes from $n=m=4$ are covered.

**Labels.** Substituting $Q_{h^{-1},g}(m,n)=\sum_\sigma\chi_\sigma(g)Z_{h^{-1},\sigma}(m,n)$ into (6) is correct. Only $h=1$ and the trivial $\sigma$ contribute the unit, with coefficient $\dim\pi/\lvert C_g\rvert=\lvert[g]\rvert\dim\pi/\lvert G\rvert$. This is $d_z$ over $\lvert G\rvert$, as it must be.

**The limit.** The flip identification commutes with $C_g$, so trace-norm convergence passes to the traces with $\Gamma(R(h))$. The limiting operator does not depend on $\lambda$. The identity at $\lambda=0$ therefore transfers to all shapes. For $\lambda>0$ no finite turn is claimed, and the proof of ⟨1⟩2 does not supply one, since $2\cosh\gamma_\lambda$ is then not affine in $\cos k$.

## Attempts to falsify

1. **A charge-dependent scalar.** None enters. $F_\lambda$ is one integral over the zone, and all seams differ only through the grid.
2. **A second vacuum from zero modes.** A zero mode degenerates a seam only above its own positive offset. The seam $(1,1)$ has $2D$ zero lines and $\Delta_T=\pi d$.
3. **A wrong parity in the odd seams.** The scalar turn **cannot** detect this. For all commuting $g,h$ the invariant vector of $V$ gives $\tau=\nu=-1$ in the term $a=b'=1$, so that term vanishes identically. Even and odd parity in the seams $a=1$ have equal traces with every $\Gamma(R(h))$. The parity rests entirely on PR150.1 ⟨1⟩1 ⟨2⟩2, which I checked directly.
4. **A wrong orientation of the turn.** The traces cannot detect this either. Reflection of $k$ gives $Q_{h^{-1},g}=Q_{h,g}$. The convention $(g,h)\mapsto(h^{-1},g)$ is right, and (7) alone does not prove it.
5. **Different marks with the same traces.** Conjugating the turned transfer by any unitary that preserves the labels leaves (7) unchanged and changes every local word. No marked turn follows.
6. **A massive row with the same formal properties.** It exists. See C1.

## Findings

None is serious. The first three are requested clarifications.

1. **Import outside its stated scope, PR150.1 ⟨1⟩1.** F23.1 is stated for the permutation site $\ell^2(X)$. The present site is a general unitary representation. The same bend works, and B1 below proves it. Cite B1 or write out that line.
2. **The zero is supplied.** The opening question asks whether a row can *select* a massless transfer, and §1 calls the zero *protected*. It is protected only within the family $A=B(1+\lambda B^*B)$. Changing $A$ by a constant keeps positivity, locality, invariance and the wrap, and produces a mass. Say that the difference supplies the zero.
3. **The speed is supplied.** The phrase "a common coefficient in both directions of the product" hides the choice that matters. The coefficient one of $B$ fixes speed one in lattice units. By C2 the limiting turn fails for any other positive coefficient. The closing sentence of PR150.2 should read that linearity is an output and the slope is an input.
4. **The limit is spectral.** The embedding in PR150.2 uses the exact eigenvectors and so depends on $n$ and $\lambda$. Convergence of labelled spectra says nothing about local words or letters. Letters need their own argument in the later modules.
5. **Where the category enters.** Each local factor is the identity on flavour in an unwrapped chart, so it commutes with all of $U(D)$. The noncommuting group appears in the seams, the invariants and any later marks. PR150's aim, noninvertible fusion acting on the marked dynamics, is untouched here. It should not be inferred from the word *nonabelian*. The proofs never use that $G$ is nonabelian.
6. **Relation to PR0.** $\operatorname{Rep}G$ already has a fixed interaction by [PR69](../../../reconstruction/group-theoretical.md). This module gives a finite site and a local product row. It gives no finite-range generator of $T_n$.
7. **Editorial.** The guide `README.md` linked in the header is missing. `return.md` appeared while this report was being written and was not read. The claim in the opening paragraph about PR150.4–6 was not reviewed.

## Proposed additions

*Proposed by Claude Opus 5.6. They need review by another model. No verdict above depends on C1 or C2. B1 is the direct check behind finding 1.*

### B1. The bend on a general unitary site

**Inputs.** A finite group $G$. A unitary graded representation $a=\bigoplus_gV_g$ with half-braiding $e_B(v\otimes w)=gw\otimes v$ for $v\in V_g$, as in [W66 (1)](../../../flux-exchange.md). Finite-dimensional unitary representations $X,W$ and an intertwiner $f:a\to X\otimes W$. The cups $R_X=\sum_i\bar e_i\otimes e_i$ and the map $L_X$ of [A1 §1](../../../annulus-lattice.md).

**Output.** For $v\in V_g$, $(L_Xf)(v)=\sigma\,(g^{-1}\otimes1)f(v)$ with $\sigma(x\otimes w)=w\otimes x$. On $\operatorname{Hom}_G(a,Y^{\otimes n})$ the shift $U=L_Y^{-1}$ moves the last cell to the front and applies $g$ to it. For a simple $a=(g,\pi)$, $U^n=\pi(g)$ as a scalar.

**⟨1⟩1.** $(L_Xf)(v)=\sum_i(\mathrm{ev}_X\otimes1_W)\big(\overline{ge_i}\otimes f(v)\big)\otimes e_i$.

**Proof.** Insert $R_X$ to the right of $v$. The half-braiding sends $v\otimes\bar e_i$ to $\overline{ge_i}\otimes v$. Then apply $f$ and evaluate, by the definition of $L_X$.

**⟨1⟩2.** The first output holds.

**Proof.** $\mathrm{ev}_X(\overline{ge_i}\otimes x)=\langle ge_i,x\rangle=\langle e_i,g^{-1}x\rangle$ by unitarity. Sum over the orthonormal basis in ⟨1⟩1.

**⟨1⟩3.** $U^nf=f\circ g$ on $V_g$.

**Proof.** Invert ⟨1⟩2 with $X=Y$, $W=Y^{\otimes(n-1)}$. In $n$ steps each cell passes the front once and receives $g$ once. The result is $g^{\otimes n}f(v)=f(gv)$, since $f$ is an intertwiner.

**⟨1⟩QED.** Steps ⟨1⟩2 and ⟨1⟩3 give the first two outputs. For simple $a$, $g$ is central in $C_g$ and acts on the fibre $V_g=\pi$ by the scalar $\pi(g)$. Equivariance gives the same scalar on the other fibres.

### C1. The exact turn does not exclude a mass

**Inputs.** The site, seams and shift $u$ of PR150.1 with $n,m$ positive multiples of four. A fixed $\eta>0$. Put $A_\eta=e^{\eta}-e^{-\eta}u$, use it in place of $A$ in (1), and write $\gamma_\eta(k)=2\operatorname{arsinh}(\lvert e^\eta-e^{-\eta+ik}\rvert/2)$. Use the scalar $e^{-nDF_\eta}$ per row, $F_\eta=\int_0^1\gamma_\eta(2\pi y)\,dy$.

**Output.** This row satisfies PR150.1 and the finite turn (7). Its one-particle eigenvalues $e^{\pm\gamma_\eta}$ have $\gamma_\eta\ge2\eta$ at every momentum. If $G\ne1$, the joint gap of the scaled energies tends to zero.

**⟨1⟩1.** PR150.1 holds.

**Proof.** $A_\eta$ is a real combination of $u^0,u^1$. The proof of PR150.1 ⟨1⟩1–3 uses only finitely many powers of $u$ with scalar coefficients.

**⟨1⟩2.** The turn (7) holds.

**Proof.** $\lvert e^\eta-e^{-\eta+ik}\rvert^2=2\cosh2\eta-2\cos k$, so $2\cosh\gamma_\eta=2+2\cosh2\eta-2\cos k$. PR150.3 ⟨1⟩2 then gives the factors $2+2\cosh2\eta-2\cos k-2\cos l$, which are symmetric in $k,l$. PR150.3 ⟨1⟩1 and ⟨1⟩3 use only this symmetry and an area scalar.

**⟨1⟩3.** $\gamma_\eta(k)\ge2\eta$ for all $k$.

**Proof.** The modulus in ⟨1⟩2 is at least $e^\eta-e^{-\eta}=2\sinh\eta$, attained at $k=0$.

**⟨1⟩4.** For every $g\in G$ the seam $(0,g)$ contains a $C_g$-invariant state whose scaled energy differs from the reference energy of $(0,1)$ by $O(ne^{-\kappa n})$ with $\kappa=\kappa(\eta,G)>0$.

**Proof.** Occupy the larger line at every momentum. The state has $nD$ particles, an even number. The conjugate copies pair as in PR150.2 ⟨1⟩1, so it is $C_g$-invariant. By ⟨1⟩2, $\gamma_\eta=\operatorname{arcosh}(1+\cosh2\eta-\cos k)$ is real analytic and periodic, since its argument stays above one. The shifted trapezoid sums over $n$ points therefore equal $nF_\eta+O(e^{-\kappa n})$ for each of the finitely many shifts $\alpha$. Multiply the logarithm by $n$.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the first two claims. By ⟨1⟩3 the reference is the top of the identity seam. For $G\ne1$ step ⟨1⟩4 gives an orthogonal state in a different puncture whose scaled energy approaches it from either side. No positive joint gap survives.

**Consequence.** Positivity, locality, the wrap, common subtraction and the exact scalar turn together do not imply criticality. In PR150.2 the zero of the difference does this work. The joint gap test does distinguish the two rows when $G\ne1$.

### C2. The coefficient of the difference is the speed

**Inputs.** PR150.1–3 with $A$ replaced by $cB$ for a fixed $c>0$, and the bulk scalar of the resulting row.

**Output.** The limits of PR150.2 hold with $E-C$ replaced by $c(E-C)$. The limiting turn at every $b>0$ holds if and only if $c=1$.

**⟨1⟩1.** The first claim holds.

**Proof.** Now $f=cx$, and $\gamma/x$ extends continuously with value $c$ at zero. The endpoint derivatives in PR150.2 ⟨1⟩2 become $\pm2\pi c$, which multiplies both $C$ and $\Delta_T$ by $c$. The other steps are unchanged.

**⟨1⟩2.** Let $q(t)$ be the limiting value of $Q_{1,1}$ at $c=1$ and aspect $t$. Then $q(t)=q(1/t)$ and $\log q(t)=Ct+o(1)$ as $t\to\infty$.

**Proof.** The symmetry is PR150.3. The asymptotic follows from the simple ground at $E=0$ and the gap of PR150.2 ⟨1⟩4.

**⟨1⟩QED.** With coefficient $c$ the limit of $Q_{1,1}$ at aspect $b$ is $q(cb)$ by ⟨1⟩1. The turn requires $q(cb)=q(c/b)$, which equals $q(b/c)$ by ⟨1⟩2. As $b\to\infty$ the logarithms are asymptotic to $Ccb$ and $Cb/c$. Since $C>0$ this forces $c=1$. Conversely $c=1$ is PR150.3.

## Imports and what was not checked

| Import | Use | Status here |
|---|---|---|
| [A1 §§1–2](../../../annulus-lattice.md), `b2ea9678…` | The bend, the shift, locality at fixed size and the twist | Reviewed in the register. The formula needed for $\operatorname{Rep}G$ was recomputed in B1. The general proof and its citations were not re-refereed. |
| [W66 §1](../../../flux-exchange.md), `ad4a3dcc…` | Braiding and simple objects | Conventions compared and found consistent. The rest was not used. |
| [F23.1 ⟨1⟩1–2](../../../faithful-spins.md), `0d04215a…` | Fibre decomposition and shift | Arguments checked. The stated scope is a permutation site, see finding 1. F23 labels its seams by $d=g^{-1}$, and the present text uses the grade $g$. |
| Character orthogonality, second-order Euler–Maclaurin estimate | PR150.2–3 | Rederived. |

PR150.4 onward, the guide, PR149 and any Wilsonian step were not reviewed. No code or numerical diagnostics were run. No source file was edited.

## Scope of the acceptance

The accepted statements concern a free exterior row for $\operatorname{Rep}G$ with a supplied finite group, fibre functor, repeated-label site, difference, unit coefficient and bulk form of the scalar. They give labelled spectra and scalar traces on all actual punctures. A Wilsonian fixed point still needs an invariant step at the reference cutoff, control of the letters and their products, a nonscalar return, and a proof that both light rays act on those letters.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for PR150.1–3 at the study hash above. Any later change to that file needs a new check.
