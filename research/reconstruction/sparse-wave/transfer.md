# Does a sharp speed at one scale force it at every comparable scale?

**PR138 (SW1–SW5) · Proposal · 22 December 2026.** By Claude Opus 5.6. [Guide](README.md) · [Claim register](../../README.md)

**Answer.** Yes, for the reflected bonds of PR10 with a uniform joint gap and one bounded heat. Suppose local preparation and the one-speed test hold on one sequence of even sizes $N_i\to\infty$. Then both hold, at the **same** speed, on every sequence of even sizes $m_i$ with $m_i/N_i$ bounded above and away from zero. On a geometric sequence this is the full even schedule.

**Mechanism.** The same local word can be read on rings of any two comparable sizes. This carries the energy transfers $\pm k$ and the second-order commutator of the energy density from size $N$ to size $m=xN$. The only thing that changes is a scalar. It fixes the total weight of the two first modes on the ground of the $m$ ring as
$$
 (1-x^2)\left(\Gamma-\frac{2a_0}{v}\right),\qquad \Gamma=\tfrac1{12}(c_++c_-),
$$
once PR134 has shown that the pressure coefficient $a_0$ does not depend on $x$. A sum of squares cannot change sign at $x=1$. Hence $a_0=v\Gamma/2$ and the first modes vanish at every ratio.

## Global inputs

Fix [PR10 §1](../pressure.md) with a nontrivial unitary fusion category, a symmetrically self-dual strand $u$, generating cell $Y=uu\supset1$, fixed Hermitian bonds with (R), and all sufficiently large even cell counts. As in [PR10 §2](../pressure.md) put
$$
 L_n=\sum_j(A_j+B_j),\quad h_j=-B_j-\tfrac12(A_j+A_{j+1}),\quad
 \Lambda_n=\max\operatorname{spec}L_{1,n},\quad D_n=n(\Lambda_n-L_n),\quad
 a_n=n(\Lambda_n-fn),
$$
with the bulk coefficient $f$ and $|a_n|\le K$ of T-B (3). Let $E_{0,n}=D_n$ and $E_{k,n}=n\sum_je^{2\pi ikj/n}h_j$ for $k\ne0$. Assume on this full schedule

- **(H)** $\sup_n\operatorname{Tr}e^{-b_*D_{1,n}}<\infty$ at one $b_*>0$,
- **(G)** $D_n\ge g(1-|\Omega_n\rangle\langle\Omega_n|)$ on the joint space for one $g>0$, with $\Omega_n$ in the unit.

The first strict ratio of PR10 (4) gives both. By [SEL1 ⟨1⟩1](../rg/selection.md) they give the joint heat bound T-C (5), and T-B step 3 gives (II) of [PR1 §2](../principle.md). (I) and (III) denote the conditions of PR1 §2, and (S) the unit test of [PR11 §3](../windows.md). For $l\ge1$ and a word $X$ put $f_z^l(X)=e^{-Tfl}\operatorname{Tr}_{z,l}(e^{TL_{z,l}}X)$ at microscopic time $T$.

**Sparse input.** Even $N_i\to\infty$ on which (I) and (III) hold with one $v>0$. By SEL1 (S) may replace (I). By PR1 §3 the single test (P) may replace (III). No relation between consecutive $N_i$ is assumed.

## 1. Common words at every ratio

**Inputs.** Global inputs. Numbers $0<x_0\le x_1<\infty$, a compact $\mathsf Y\subset(0,\infty)$. [PR11 W1](../windows.md) steps 1, 2 and 4 with its matrices $S_w=S_w^*$ and $V_w$.

**Output SW1.** There are $C<\infty$, $c>0$ and a late threshold with the following property. For even $m,n$ beyond it with $m/n\in[x_0,x_1]$, for $T=ym$ with $y\in\mathsf Y$, for every label $z$ and every word $0\le X\le1$ on at most $\kappa\min(m,n)$ consecutive cells, $\kappa=1/20$,
$$
                    f_z^m(X)\le C\,f_1^n(X)^c .                       \tag{1}
$$

**⟨1⟩1.** Let $k$ be the largest even integer at most $\min(m,n)/4$. The word with fixed positive padding fits in $k$ cells. For each $l\in\{m-k,\,2k,\,2m-n\}$ that is at least $\min(m,n)/4$, the traces $\operatorname{Tr}S_w^l$ and $\operatorname{Tr}V_w^*V_w$ (the latter at $l=2k$) are bounded in the mesh limit by a constant depending only on the inputs.

**Proof.** $\kappa<1/4$ leaves the padding. Every such $l$ is even, late, and comparable to $n$ with constants depending on $x_0,x_1$. Thus $T/l$ lies in a compact subset of $(0,\infty)$. Apply W1 step 1 and (2) of W1, with the reflected effect at most one.

**⟨1⟩2.** If $m\le3n/4$, then with $\theta=(m-k)/(n-2k)$ one has $\frac34x_0\le\theta<1$ and
$$
 |\operatorname{Tr}S_w^{m-k}V_w|^2\le\operatorname{Tr}S_w^{m-k}\,
     (\operatorname{Tr}V_w^*V_w)^{1-\theta}(\operatorname{Tr}S_w^{n-2k}V_w^*V_w)^\theta .
$$

**Proof.** $k\le m/4$ gives $m+k\le\frac{15}{16}n<n$, hence $\theta<1$, and $m-k\ge\frac34m$ gives the lower bound. The inequality is W1 (3) with target length $m$ and source length $n$. Both powers $m-k$ and $n-2k$ are even.

**⟨1⟩3.** If $m\ge3n/4$, then $|\operatorname{Tr}S_w^{m-k}V_w|^2\le\operatorname{Tr}S_w^{2m-n}\,\operatorname{Tr}S_w^{n-2k}V_w^*V_w$, and $2m-n\ge n/2$.

**Proof.** $n/2$ is an integer and $k\le n/4$, so $m-n/2$ and $n/2-k$ are nonnegative integers. By cyclicity the left trace is $\operatorname{Tr}S_w^{m-n/2}\,(V_wS_w^{n/2-k})$. Use the Hilbert–Schmidt Cauchy–Schwarz inequality and $S_w=S_w^*$. The exponents $2m-n$ and $n-2k$ are even.

**⟨1⟩4.** In the mesh limit $\operatorname{Tr}S_w^{n-2k}V_w^*V_w$ is at most $(\mathcal D/d_w)f_1^n(X)$, and $\operatorname{Tr}S_w^{m-k}V_w$ tends to the turned functional $g_w^m(X)$.

**Proof.** W1 (2) and W1 step 4 with source length $n$ and target length $m$.

**⟨1⟩QED.** Steps 1–4 bound $|g_w^m(X)|$ by a constant times $f_1^n(X)^{\theta/2}$ or $f_1^n(X)^{1/2}$. Since $f_1^n(X)$ is bounded by step 1's argument at $l=n$, one may lower the exponent to $c=\min(\frac38x_0,\frac12)$ at the cost of the constant. Apply the finite inverse turn $C^{-1}$ and sum over $w$. ∎

**Output SW1a.** Let $m_i/n_i\to x\in(0,\infty)$ with all sizes even. Let $I$ be a lifted interval with $|I|<\kappa\min(1,1/x)$. After a further extraction there are compatible normal unital surjective star homomorphisms
$$
                       \Phi_I:M_n(xI)\longrightarrow M_m(I)            \tag{2}
$$
from the limiting **unit** interval algebra of the $n_i$ onto the unit or joint one of the $m_i$. They send implementing words to the same words. Every stationary projection in an inner arc of $I$ lifts to a stationary projection over a slightly larger arc.

**⟨1⟩1.** The proof of SEL1 ⟨1⟩3 applies.

**Proof.** That proof uses $x<1/2$ only through the bound (2) of SEL1. On segments of $|I|m\le\kappa\min(m,n)$ cells, with room for the collars after shrinking, use (1) above in its place. Its other inputs, namely the bounded parameters $ym/n\to yx$, L83 §2, L60 §§2–3, L78.3, A62 §2 step 4 and the positive-energy continuation of W2 step 4, hold at every positive ratio.

**⟨1⟩QED.** Step 1 is the assertion. ∎

## 2. Local preparation at every ratio

**Inputs.** Global inputs. Even $N_i\to\infty$ with joint (I). Even $m_i$ with $m_i/N_i\to x\in(0,\infty)$.

**Output SW2.** Joint (I) holds along the $m_i$.

**⟨1⟩1.** It suffices to prove (I) on a further extraction of an arbitrary subsequence of the $m_i$.

**Proof.** For a proper arc $J$ put $\gamma_i(\epsilon)=\operatorname{Tr}(R_{i,J}^{1-\epsilon}S_{i,J}^\epsilon)$. It is log-convex on $(0,1)$ by expansion in the two eigenbases, and its upper limit at one is at most one. If (I) fails there are $\delta>0$, $\epsilon_j\downarrow0$ and $i_j\to\infty$ with $\gamma_{i_j}(\epsilon_j)\le1-\delta$. Log-convexity between $\epsilon_j$ and one gives $\gamma_{i_j}(\epsilon)\le(1-\delta)^{(1-\epsilon)/(1-\epsilon_j)}\le(1-\delta)^{1-\epsilon}$ for every fixed $\epsilon>\epsilon_j$. Then (I) also fails on every subsequence of the $i_j$.

**⟨1⟩2.** On an extraction with ordered heat and inner nets at $m_i$ and $N_i$, let $P$ be a stationary projection in the joint algebra of a proper arc at $m_i$. Then $P$ belongs to arbitrarily short arcs.

**Proof.** This is SEL1 ⟨1⟩4 / ⟨2⟩1 with $m_i$ in place of $N_i$. Its sources are the unit rings of $20m_i$ and $400m_i$ cells, which belong to the full schedule. It uses neither (S) nor (I).

**⟨1⟩3.** $P$ is zero or one.

> **⟨2⟩1.** $P=\Phi(Q)$ for a stationary projection $Q$ in the unit algebra of a proper arc at $N_i$.
>
> **Proof.** By step 2 take the arc of $P$ short enough for SW1a with source $N_i$ and joint target $m_i$.
>
> **⟨2⟩2.** $Q$ is zero or one.
>
> **Proof.** (I) at $N_i$ and the heat bound give [PR2 V4](../vacuum.md) there, so $\Omega$ separates proper arcs. Stationarity puts $Q\Omega$ in the kernel of $D$, which is $\mathbb C\Omega$ by (G). Hence $Q\Omega=q\Omega$ and $Q=q1$.
>
> **⟨2⟩QED.** $\Phi$ is unital.

**⟨1⟩QED.** By step 3 the hypothesis of SEL1 ⟨1⟩QED holds on this extraction, namely that every stationary projection in a proper joint arc is zero or one. That step then gives (I) there. Apply step 1. ∎

## 3. The first modes at every ratio

**Inputs.** Global inputs and the sparse input. Even $m_i$ with $\rho_i=m_i/N_i\to x\in(0,\infty)$. Work in the unit puncture with $H_l=D_{1,l}/v$ and the fields of [PR126 (39)](../rg/physical.md),
$$
 E_l(g)=\frac lv\Big(\sum_jg(j/l)h_j+\Lambda_l\widehat g_0\Big),\qquad
 \mathcal T_l(g,w)=\int w(t)\,e^{itH_l}E_l(g)e^{-itH_l}\,dt ,
$$
for smooth $g$ on the circle in turns and $w\in C_c^\infty(\mathbb R)$. Put $g_t(s)=g(s-t/2\pi)$, $\partial=(2\pi i)^{-1}d/ds$, $e_k(s)=e^{2\pi iks}$. By [PR59 §3](../order-quantization.md), PR2 V4–V5 and [PR4 Q1–Q4](../wave.md) pass to an extraction with stress laws at $N_i$ and charges $c_\pm$. On a further one $a_{m_i}$ and $a_{N_i}$ converge to $a^{\rm tar}$ and $a^{\rm src}$, and all matrix entries of $E_l(e_k)$ converge at $l=N_i$ and at $l=m_i$. Write $E_k$, $H$, $\Omega$ for the limits at $m_i$, with $E(g)=\sum\widehat g_kE_k$.

**Output SW3.** At $m_i$ every $E_k$ has only energy transfers $\pm k$, and
$$
 \|E_1\Omega\|^2+\|E_{-1}\Omega\|^2
     =\Gamma(1-x^2)-\frac2v\big(a^{\rm tar}-x^2a^{\rm src}\big),
 \qquad \Gamma=\frac{c_++c_-}{12}.                                   \tag{3}
$$

No wave law and no preparation are assumed at $m_i$. For $1/4\le x\le1/2$ this is PR126 P10 steps 1–5. The proof below isolates what the ratio is used for.

**⟨1⟩1.** On each ring $l$ separately, finite products of fields $\mathcal T_l(g,w)$ with bounded smooth data, of their adjoints, and of further bounded time translations or smooth averages, have uniformly bounded output on each fixed energy band, also in every power of $1+H_l$. On the extraction they converge in full output norm on bounded bands when the data converge smoothly.

**Proof.** PR126 P9 steps 1–2. They use only (II) and the heat bound on one ring.

**⟨1⟩2.** Let $g$ be supported within a fixed small distance of the common origin, and let $w$ have small support. Put $g^\rho(s)=g(s/\rho)$ on the chart, $w^\rho(t)=w(t/\rho)/\rho$. Up to errors smaller in norm than any inverse power of $m$, the operators
$$
 \mathcal T_m(g,w)\quad\text{and}\quad
 \rho\,\mathcal T_N(g^\rho,w^\rho)+b\,\widehat g_0\!\int\!w,\qquad
 \rho=\tfrac mN,\quad b=\frac{a_m-\rho^2a_N}{v},                       \tag{4}
$$
are the same word evaluated on the two rings, on at most $\kappa\min(m,n)$ cells with $n=N$. The same holds for finite products and further short averages, with an outer time $t$ on the $m$ ring read as $\rho t$ on the $N$ ring.

**Proof.** On the chart $g^\rho(j/N)=g(j/m)$ and $\widehat{g^\rho}_0=\rho\widehat g_0$. Hence $E_m(g)-\rho E_N(g^\rho)$ is the scalar $\frac{\widehat g_0}v(m\Lambda_m-\rho^2N\Lambda_N)$, in which the terms $fm^2$ cancel. This is $b\widehat g_0$. The restricted evolutions at time $t$ and $\rho t$ have the same microscopic duration $mt/v$. L83 §2 replaces the full evolutions by restricted ones with exponentially small error against polynomial norms. The segment is short on both rings once the supports are small compared with $\min(1,1/x)$.

**⟨1⟩3.** Let $A_m$ and $A_N$ be matched in this way by step 2. If $\|A_N1_{[0,L]}(H_N)\|\to0$ for every $L$, then $\|A_m1_{[0,L]}(H_m)\|\to0$ for every $L$.

**Proof.** Let $A$ be the common word, $Z=A^*A$ and $B=Z(1+Z)^{-1}$, so $0\le B\le1$ and $B\le Z$. Fix $y>0$ and $T=ym$. On the $N$ ring $f_1^N(B)\to0$ by the assumption on bands, $B\le1$ on the heat tail and T-B (3). By (1), $f_1^m(B)\to0$. Since the heat dominates a fixed positive multiple of $1_{[0,L]}(H_m)$, $\langle\xi,B\xi\rangle\to0$ uniformly for unit $\xi$ in that band. Finally
$$
 \|A\xi\|^4=\langle B^{1/2}\xi,(Z(1+Z))^{1/2}\xi\rangle^2
      \le\langle\xi,B\xi\rangle\,(\|A\xi\|^2+\|A^*A\xi\|^2),
$$
and the last factor is bounded by step 1.

**⟨1⟩4.** The transfers of $E_k$ at $m_i$ are $\pm k$.

> **⟨2⟩1.** For $g$ of short support, small $u$ and $w$ of small support, the operator $e^{iuH_l}\mathcal T_l(g,w)e^{-iuH_l}+e^{-iuH_l}\mathcal T_l(g,w)e^{iuH_l}-\mathcal T_l(g_u+g_{-u},w)$ tends to zero on every band at $l=m_i$.
>
> **Proof.** By (4) it is matched with $\rho$ times the same expression at $N_i$ with data $g^\rho,w^\rho$ and shift $\rho u$, because $(g_u)^\rho=(g^\rho)_{\rho u}$. The scalars cancel since translation preserves the integral. At $N_i$ the limiting modes have transfers $\pm k$ by PR4 Q1, so the limit vanishes, in full output norm on bands by step 1. Use step 3.
>
> **⟨2⟩QED.** Partition $e_k$ into finitely many short profiles, recutting the ring at a nearest cell for each. This is legitimate because translation by whole cells preserves energy bands. At a matrix entry of energy difference $d$ choose $w$ with $\int we^{itd}\,dt\ne0$. The entry vanishes unless $\cos(du)=\cos(ku)$ for all small $u$, that is $d=\pm k$. For $k=0$ use $E_0=H$.

**⟨1⟩5.** With $p(g,h)=-(\partial^2g)h+(\partial g)(\partial h)$ one has, on finite-energy vectors at $m_i$ and for all smooth $g,h$ on the circle,
$$
 [[H,E(g)],E(h)]=E(p(g,h))-\Gamma\!\int(\partial^4g)h
       +(\Gamma x^2+2b_\infty)\!\int(\partial^2g)h,\qquad
 b_\infty=\frac{a^{\rm tar}-x^2a^{\rm src}}v .                          \tag{5}
$$

> **⟨2⟩1.** At $N_i$ the limiting fields satisfy (5) with $\Gamma x^2+2b_\infty$ replaced by $\Gamma$.
>
> **Proof.** By Q4 $E_k=L_k^++L_{-k}^-$. Hence $[[H,E_k],E_j]=-k(k-j)E_{k+j}-\Gamma(k^4-k^2)\delta_{k+j,0}$. Sum against the Fourier coefficients, using the polynomial bounds of Q1.
>
> **⟨2⟩2.** For $l=m_i$ or $N_i$ and an even real $w$ with $\int w=1$, put $G=\int w(t)g_t\,dt$. In the limit $\mathcal T_l(g,w)\to E(G)$ and $i\mathcal T_l(g,w')\to[H,E(G)]$.
>
> **Proof.** By step 4, or Q1 at $N_i$, mode $k$ has transfers $\pm k$, and the even kernel multiplies both by $\int w(t)e^{ikt}dt$. Integrate by parts for the second.
>
> **⟨2⟩3.** Let $g,h$ be supported in one short interval and let $u,w$ be even real kernels of integral one with small support. Put $G=\int w\,g_t\,dt$ and $J=\int w\,h_t\,dt$. Then at $l=m_i$
> $$
>  \int u(s)\,e^{isH_l}\big[i\mathcal T_l(g,w'),\mathcal T_l(h,w)\big]e^{-isH_l}ds
>   -\mathcal T_l(p(G,J),u)+\Gamma\!\int(\partial^4G)J
>   -(\Gamma\rho^2+2b)\!\int(\partial^2G)J                              \tag{6}
> $$
> tends to zero on every band, with $\rho=\rho_i$ and $b=b_i$ of (4).
>
> **Proof.** Match by (4). The kernel $(w')^\rho$ equals $\rho(w^\rho)'$ and $\int w'=0$, so the first term becomes $\rho^3$ times the same term at $N_i$ with data $g^\rho,h^\rho,w^\rho,u^\rho$. The additive scalar in the second factor commutes. Next $\int w^\rho(t)(g^\rho)_t\,dt=G^\rho$ and $p(G^\rho,J^\rho)=\rho^{-2}p(G,J)^\rho$, so $\mathcal T_m(p(G,J),u)$ becomes $\rho^3\mathcal T_N(p(G^\rho,J^\rho),u^\rho)+b\int p(G,J)$. Integration by parts gives $\int p(G,J)=-2\int(\partial^2G)J$. This cancels the terms in $b$. Finally $\int(\partial^4G^\rho)J^\rho=\rho^{-3}\int(\partial^4G)J$ and $\int(\partial^2G^\rho)J^\rho=\rho^{-1}\int(\partial^2G)J$. Thus (6) is matched with $\rho^3$ times the expression at $N_i$ in which $\Gamma\rho^2+2b$ is replaced by $\Gamma$ and all data are scaled. That expression tends to zero on bands by ⟨2⟩1, ⟨2⟩2, step 1 and the average over $u$ of ⟨2⟩1. Use step 3.
>
> **⟨2⟩QED.** Take matrix entries of (6) at $m_i$ using ⟨2⟩2 and step 1. Then shrink $u$, and after it $w$, to zero width. On a finite-energy vector each mode has at most two transfers and the bounds are polynomial, so this gives (5) for $g,h$ in one short interval. For $g,h$ with disjoint supports the two time averages have disjoint restricted supports for small kernels. The commutator tends to zero by L83 §2, and so do all terms on the right of (5). Partition arbitrary $g,h$ into short profiles so that every pair either lies in one short interval or is disjoint.

**⟨1⟩QED.** Put $g=e_1$, $h=e_{-1}$ in (5). Then $p(g,h)=-2$, and $E(1)=H$ has zero ground expectation. The left side has ground expectation $-\langle E_{-1}\Omega,HE_{-1}\Omega\rangle-\langle E_1\Omega,HE_1\Omega\rangle$, because $E_1^*=E_{-1}$ on finite-energy vectors and $H\Omega=0$. By step 4 and $H\ge0$ both vectors have energy one. The right side has ground expectation $-\Gamma+\Gamma x^2+2b_\infty$. This is (3). ∎

## 4. The theorem

**Inputs.** Global inputs, the sparse input, [SEL1 and SEL4](../rg/selection.md) of PR134, SW2 and SW3.

**Output SW4.** Let $m_i$ be even with $0<\inf m_i/N_i\le\sup m_i/N_i<\infty$. Then along the $m_i$ joint (I) holds and (III) holds at the same $v$. Hence all four conditions of PR1 §2 hold along the $m_i$. On every extraction on which the $N_i$ carry limiting charges,
$$
                    a_{m_i}\longrightarrow\frac v{24}(c_++c_-).         \tag{7}
$$

**⟨1⟩1.** It suffices to find, in every subsequence, a further one with $m_i/N_i\to x\in(0,\infty)$ on which the assertions hold.

**Proof.** (III) and (7) are ordinary limits. For (I) use SW2 ⟨1⟩1.

**⟨1⟩2.** Joint (I) holds on it.

**Proof.** SW2.

**⟨1⟩3.** There is $a_0>0$ such that, on a further extraction, $a_{l_i}\to a_0$ for **every** sequence of even $l_i$ with $l_i/N_i$ convergent in $(0,\infty)$.

**Proof.** The sparse input is that of PR134. Take its DIL1 extraction. By SEL4 ⟨1⟩3 the locally uniform limit $\alpha(y)=\lim N_i(\Lambda_l-fl)$ at $l/N_i\to y$ equals $a_0/y$ for all $y>0$. Multiply by $l/N_i\to y$.

**⟨1⟩4.** $a_0=v\Gamma/2$ with $\Gamma=(c_++c_-)/12$.

**Proof.** Apply SW3 on further extractions to the even sequences $l_i=2\lfloor N_i/4\rfloor$ and $l_i=2N_i$, with ratios $\frac12$ and $2$. Step 3 turns the right side of (3) into $(1-y^2)(\Gamma-2a_0/v)$ at $y=\frac12$ and $y=2$. The left side is nonnegative. The two factors $1-y^2$ have opposite signs, so $\Gamma=2a_0/v$. This is (7) by step 3.

**⟨1⟩5.** At $m_i$ one has $E_{\pm1}\Omega=0$, and $E_k\Omega$ has energy $|k|$ in units of $H$.

**Proof.** Insert steps 3–4 in (3). The second assertion is SW3 with $H\ge0$.

**⟨1⟩6.** (III) holds along this extraction of the $m_i$ at every fixed $a,t>0$.

**Proof.** On the output band $D\in[j,j+1)$, (II) bounds $\|E_{k,m}\Omega_m\|$ by $C(2+j+|k|)^2$. After the factor $e^{-aj}$ the tails are uniformly small, so entry convergence gives norm convergence of $e^{-aD_m}E_{k,m}\Omega_m$ in ordered coordinates, as in PR1 §3 step 4. Its limit has $D$-energy $v|k|$, and is zero for $k=\pm1$.

**⟨1⟩QED.** Steps 2 and 6 with step 1 give (I) and (III). (II) is T-B step 3. The gap and heat parts of PR1's first condition are (G) and T-C (5). Its remaining part, bounded lowest energies in the punctures, is PR59 §3 on the schedule $m_i$. ∎

## 5. Consequences

**Inputs.** Global inputs. SW4. For the third item [PR126 P11 steps 1–2](../rg/physical.md) and [PR63](../velocity-selection.md). For the fourth SEL3 and SEL5.

**Output SW5.**

1. **Windows.** Under the sparse input, for every $R\ge1$, every fixed $a,t>0$ and $k\ne0$, the norms in (III) tend to zero uniformly over even $m\in[N_i/R,RN_i]$, and $\lim_{\epsilon\downarrow0}\liminf_i\inf_m\operatorname{Tr}(R_{m,J}^{1-\epsilon}S_{m,J}^\epsilon)=1$ over the same $m$ for every fixed proper $J$.
2. **Bounded gaps.** If moreover the $N_i$ increase and $\sup_iN_{i+1}/N_i<\infty$, all four conditions of PR1 §2 hold on the full late even schedule. In particular (S) and (P) on the sizes $r2^i$, for one even $r$, are equivalent to PR1 on all late even sizes.
3. **No prescribed speed.** Assume (I) on the $N_i$, and let the static responses $F,A,J,Q$ of PR63 satisfy $F_{N_i}\to0$ and $[A_{N_i}Q_{N_i}-J_{N_i}^2]_+\to0$. Then $v_l=\frac13\sqrt{J_l/Q_l}$ is defined for late $l=N_i$, stays in a compact subset of $(0,\infty)$, and for every $R$
$$
 \sup_{m\in[N_i/R,RN_i]\ \rm even}\left|\frac{v_m}{v_{N_i}}-1\right|\to0 .
$$
   Every sequence of even $m_i\in[N_i/R,RN_i]$ has a subsequence $i_j$ along which $v_{N_{i_j}}$ converges to some $v>0$ and PR1 §2 holds at the sizes $m_{i_j}$ with this $v$.
4. **One unit net.** For $m_i$ as in SW4 with $m_i/N_i\to x$, on a further extraction a unitary identifies the unit nets at $m_i$ and $N_i$, for all circle intervals, with the vacuum line and the time generated by $D/v$. The sums $c_++c_-$ agree.

**⟨1⟩1.** Item 1 holds.

**Proof.** A failure for a norm in (III) gives $m_i$ in the window, along a subsequence, on which that norm stays above a positive constant, contrary to SW4. A failure for (I) gives $\delta>0$, $\epsilon_j\downarrow0$, $i_j\to\infty$ and $m_j$ in the $i_j$ window with $\gamma_{m_j}(\epsilon_j)\le1-\delta$. By SW2 ⟨1⟩1 this contradicts (I) along $m_j$.

**⟨1⟩2.** Item 2 holds.

**Proof.** Every late even $m$ lies in $[N_i,RN_i]$ for some $i$ if $R=\sup N_{i+1}/N_i$. Item 1 gives (I) and (III) on the full schedule. The first condition and (II) hold as in SW4 ⟨1⟩QED. Conversely PR1 on the full schedule contains (I) and (III) on $r2^i$, and there (P) by PR1 §3 and (S) by the necessity in PR11 W3.

**⟨1⟩3.** Item 3 holds.

**Proof.** P11 step 1 is an extraction statement on any even schedule with the preliminary estimates and (I). It gives $\liminf J_{N_i}>0$ and $\liminf Q_{N_i}>0$. The gap and PR34 bound both from above. Thus $v_{N_i}$ stays in a compact set. On an extraction with $v_{N_i}\to v$, P11 step 2 gives (III) at $v$. SW4 gives (I) and (III) at $v$ along any $m_i$ in the window. There $F_{m_i}\to0$ by (III), so P11 step 1 applies again and the third harmonic has energy $3v$, whence $J_{m_i}/Q_{m_i}\to9v^2$. A failure of the uniform statement would persist on such an extraction.

**⟨1⟩4.** Item 4 holds.

**Proof.** Choose even $l_i$ with $l_i/N_i\to y$, $0<y<\frac12\min(1,x)$. By SW4 both $N_i$ and $m_i$ satisfy the sparse input. SEL3 and SEL5 apply with each of them as source and $l_i$ as target, on one further extraction. Compose one unitary with the inverse of the other. By (7), applied with either source, $c_++c_-=24a_0/v$ for both.

**⟨1⟩QED.** Steps 1–4. ∎

**Remark on PR126.** Given (I) and (III) on the doubling sequence, item 2 shows that the pressure floor (45) of P10 holds automatically and that the additional rays of P11 are not needed. (I) is also needed only on the doubling sequence.

## 6. What this does not do

* **Unequal speeds.** The Fibonacci layers of [PR14 F-A](../families.md) with unequal rates satisfy the global inputs and (I), hence every comparison in §§1–2. They fail (III) at every common speed on every subsequence. The theorem is a statement about propagation **across** scales. It produces no sharp speed where there is none. [A second note](finite-speeds.md) describes what the energy density looks like when finitely many speeds are present.
* **Unbounded gaps.** If $N_{i+1}/N_i\to\infty$, sizes far from all $N_i$ are not reached. Item 1 gives windows of every fixed ratio and no more. In particular, fix $a,t,r,v$ in (P) and suppose (I) holds on all late even sizes. For each $\epsilon,R$ there are $\delta>0$ and $n_0$ such that a size $N\ge n_0$ with (P) norm at most $\delta$ forces (P) norm at most $\epsilon$ at all even sizes in $[N/R,RN]$. No rate for $\delta(\epsilon,R)$ is known, and the estimate alone gives no uniform iterative bound. Missing is a contraction of a defect at every late doubling with vanishing errors, as in P11 (51) for the static residual, or a quantity monotone in the size together with a proof that its limit forces the wave defect to vanish.
* **Slow drift.** Item 3 does not exclude that the speed varies slowly without converging. No reflected interaction with this behaviour is known here. A fixed $v$ on the full schedule needs convergence of $v_{N_i}$.
* **Scope.** Reflected bonds, the full late even schedule for (R), (H), (G), and extractions for the charges. No existence of a passing bond is claimed, and no comparison of charged endpoints or marked height observables between sizes.
