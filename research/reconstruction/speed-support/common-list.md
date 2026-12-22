# Can a finite count of vacuum energies replace the list of speeds?

**PR143 (SL1–SL4) · Proposal · 22 December 2026.** By Claude Opus 5.6. SL4 ⟨1⟩3–⟨1⟩4 follow a repair by the [referee](../../reviews/reconstruction/speed-support/README.md), GPT-6.2 Sol. [Guide](README.md) · [Claim register](../../README.md)

**Auxiliary.** Every output is conditional on a supplied interaction and energy density. Nothing here constructs a fixed point of a scale transfer or reads a Hamiltonian off one.

**Question.** [SW6–SW7](../sparse-wave/finite-speeds.md) start from a finite list of speeds that serves every harmonic. A finite energy window only gives finitely many energies at each harmonic separately. What closes the gap?

**Answer.** Let $r_m$ be the number of energies in the vacuum wave $E_m\Omega$. Suppose these energies are at most $w_0|m|$ and the first modes vanish. If
$$
 \sum_{2\le|m|\le M}r_m<\lfloor M^2/4\rfloor\qquad\text{for one }M\ge2,          \tag{1}
$$
then at most $M-2$ signed speeds occur, and they serve all harmonics. A uniform bound on $r_m$ is enough. Without a common list the average of $r_m$ over $2\le|m|\le M$ is at least about $M/8$ for **every** $M$. Local preparation, energy regularity and the spectral estimates alone do not give a list. SL4 shows this with a density that also violates the first-mode test.

**Mechanism.** Few points lie on an algebraic curve. Locality makes certain energy-weighted squared norms polynomial in $m$, so the curve contains all later points. Keep a minimal set of components that still covers all points. The Hamiltonian is itself a mode of the density. This makes each of these components invariant under translation by all points of one of them, so each is a line. The vanishing first modes put the lines through the origin.

## Inputs

Use the inputs of [PR4 §1](../wave.md) apart from its wave test (W+), as in SW6. They are a common extraction with the V4–V5 hypotheses, $H_N\ge0$ with a simple joint ground, discrete limit $H$ with finite multiplicities on the span $\mathcal V$ of its eigenvectors, a unit excitation, $\Omega$ separating the joint algebra $\mathcal A(I)$ of every proper arc, the densities PR4 (1) and the bound (Q). By PR4 Q1 step 1 the entries $\langle\eta,E_m\xi\rangle$ exist for $\xi,\eta\in\mathcal V$ on a further extraction, with $E_0=H$ and adjoint entries $E_{-m}$. The **transfer** of a nonzero entry between eigenvectors is the energy of $\eta$ minus that of $\xi$. Let $P_e$ be the projection to energy $e$. It has finite rank. Let $u_{m,e}\in P_e\mathcal V$ be the vector with $\langle\eta,u_{m,e}\rangle=\langle\eta,E_m\Omega\rangle$ for all $\eta\in P_e\mathcal V$. Put
$$
 \mathcal E_m=\{e:\ u_{m,e}\ne0\},\qquad r_m=\#\mathcal E_m\qquad(m\ne0).
$$

The $u_{m,e}$ exist without further assumption. Their sum over $e$ need not converge, and in SL4 it does not. If $\mathcal E_m$ is finite, the sum is a vector $E_m\Omega\in\mathcal V$ and $u_{m,e}=P_eE_m\Omega$.

- **(B)** There is $w_0<\infty$ with $\mathcal E_m\subset[0,w_0|m|]$ for all $m\ne0$. On the rings this says that $1_{(w_0|m|+\delta,K]}(H_N)E_{m,N}\Omega_N\to0$ for all fixed $m$, $\delta>0$ and $K$.
- **(F)** $\mathcal E_1=\mathcal E_{-1}=\varnothing$. This is the second limit of SW6 (W$_r$).

**Translation.** The ring shift commutes with $H_N$ and its spectral projections, fixes $\Omega_N$ up to a phase and multiplies $E_{m,N}$ by $e^{\mp2\pi im/N}$. So the vacuum expectation of a product of modes $E_{m_1},E_{m_2},\dots$ with energy projections between them vanishes in the limit unless $\sum m_i=0$. In particular $u_{m,e}\perp u_{m',e}$ for $m\ne m'$, and $u_{m,0}\perp\Omega$ for $m\ne0$, whence $0\notin\mathcal E_m$. Under (B) each $\mathcal E_m$ is finite, so $E_m\Omega\in\mathcal V$, and $\|E_m\Omega\|\le C(1+|m|)^2$ by (Q).

**Arguments reused.** PR4, PR1 and R39.1 are cited for the following arguments and not for their conclusions about waves. PR4 Q1 step 1 extracts the entries before it uses (W+). Q1 step 2 gives the smoothed fields and their weak identity from (Q), the ordered comparison and locality. Q2 step 2 / ⟨2⟩1 uses that identity and affiliation. Q2 step 1 differentiates the identity in time and needs only polynomial bounds in the energy graph norms, which here replace the fixed transfers. PR1 §3 step 4 gives the norm limit at positive heat time before it identifies the wave. R39.1 QED turns polynomially bounded coefficients supported at zero into a polynomial, with the order of the jet fitted to the growth and to the number of difference variables.

**Notation.** Put $e_m(x)=e^{2\pi imx}$ and $\partial=(2\pi i)^{-1}d/dx$. For a real polynomial $A(d,k)$ let $AE$ be the field with entries $A(d,m)\langle\eta,E_m\xi\rangle$ at transfer $d$. Put $A^\flat(d,k)=A(-d,-k)$. Then $((AE)_m)^*=(A^\flat E)_{-m}$. The **signed points** are
$$
 \mathcal S=\{(e,m),(-e,-m):\ m\ne0,\ e\in\mathcal E_m\}=-\mathcal S .
$$
Under (B), for $j\ge0$ and $m\in\mathbb Z$, put
$$
 M_j(m)=\langle E_m\Omega,H^jE_m\Omega\rangle-(-1)^j\langle E_{-m}\Omega,H^jE_{-m}\Omega\rangle,
$$
$$
 B_A(m)=\langle E_m\Omega,H\,A(H,m)^2E_m\Omega\rangle+\langle E_{-m}\Omega,H\,A(-H,m)^2E_{-m}\Omega\rangle .          \tag{2}
$$
Both terms of $B_A$ are sums of squares. So $B_A(m)\ge0$, and for $m\ne0$ it vanishes exactly when $A$ vanishes at all points of $\mathcal S$ over $m$. Also $B_A(0)=0$, since $H\Omega=0$.

## 1. Finitely many harmonics decide

**Output SL1.** Assume (B).

1. $M_j$ is a polynomial on $\mathbb Z$ of degree at most $j+3$, and $B_A$ is one of degree at most $2\deg A+4$.
2. Assume (F). Let $A\ne0$ have degree at most $M-2$ and $A^\flat=\pm A$. If $A$ vanishes at the points of $\mathcal S$ over $2\le m\le M$, then it vanishes on $\mathcal S$.
3. If (1) holds, there is an $A$ as in item 2.
4. Assume (F). If the numbers $e/m$ with $2\le|m|\le M$, $e\in\mathcal E_m$ form a set of at most $M-2$ elements, then this set contains $e/m$ for all $m\ne0$, $e\in\mathcal E_m$. In particular the limits (W$_r$) for given $v_1,\dots,v_r$ at $|m|\le2r+2$ imply them at every $m\ne0$.

**⟨1⟩1.** Item 1 holds.

> **⟨2⟩1.** If $f,g\in C^\infty(\mathbb R/\mathbb Z)$ have disjoint supports, then for small real $u$
> $$
>  \langle E(\bar f)\Omega,e^{iuH}E(g)\Omega\rangle=\langle e^{iuH}E(\bar g)\Omega,E(f)\Omega\rangle,\qquad E(f)\Omega=\sum_m\widehat f_mE_m\Omega .
> $$
>
> **Proof.** Partition the tests into pieces of short support. By PR4 Q1 step 2 the smoothed fields $E_q(f)=\int q(s)\tau_s(E(f))ds$ and $\tau_uE_q(g)$ are full output limits on $\mathcal V$, and their real and imaginary parts satisfy the weak identity PR4 (2) on small neighbourhoods of the supports. That step uses only (Q) and locality. For small $u$ and $\operatorname{supp}q$ these neighbourhoods are disjoint, so the two commute as forms by PR4 Q2 step 2 / ⟨2⟩1. On the vacuum $E_q(f)\Omega=\sum\widehat f_m\tilde q(H)E_m\Omega$ with $\tilde q(d)=\int q(s)e^{isd}ds$. Now let nonnegative kernels of integral one shrink to zero. Then $|\tilde q|\le1$ and $\tilde q\to1$, and the sums are dominated because $\|E_m\Omega\|$ grows polynomially.
>
> **⟨2⟩2.** $M_j$ is a polynomial.
>
> **Proof.** By (B) both sides of ⟨2⟩1 are smooth in $u$. Differentiate $j$ times at $u=0$ and use orthogonality of distinct modes. This gives $\sum_m\widehat f_{-m}\widehat g_mM_j(m)=0$ for disjoint supports. So the $M_j(m)$, which grow polynomially, are the Fourier coefficients of a distribution on the circle supported at zero. The finite-jet argument of [R39.1 QED](../../three-harmonics.md) makes them polynomial.
>
> **⟨2⟩3.** $\deg M_j\le j+3$.
>
> **Proof.** By (B) and (Q) $|M_j(m)|\le C_j(1+|m|)^{j+4}$. Since $M_j(-m)=(-1)^{j+1}M_j(m)$, the degree has the parity of $j+1$.
>
> **⟨2⟩QED.** Let $n=\deg A$ and $d\,A(d,k)^2=\sum_jc_j(k)d^j$, with $\deg c_j\le2n+1-j$. Inserting $d=H$ in the first term of (2) and $d=-H$ in the second gives $B_A(m)=\sum_jc_j(m)M_j(m)$.

**⟨1⟩2.** Item 2 holds.

**Proof.** From $A^\flat=\pm A$ one gets $B_A(-m)=B_A(m)$. So $B_A$ is a polynomial in $z=m^2$ of degree at most $\deg A+2\le M$. It vanishes at $z=0$, at $z=1$ by (F), and at $z=4,9,\dots,M^2$. These are $M+1$ zeros. So $B_A=0$ and $A=0$ on $\mathcal S$.

**⟨1⟩3.** Item 3 holds.

**Proof.** The real polynomials spanned by the monomials $d^ik^j$ with $i+j\le M-2$ and $i+j\equiv M$ modulo two form a space of dimension $(M-1)+(M-3)+\cdots=\lfloor M^2/4\rfloor$. Vanishing at the points over $2\le m\le M$ is $\sum_{2\le|m|\le M}r_m$ linear conditions.

**⟨1⟩QED.** Item 4 follows from item 2 with $A=\prod_\sigma(d-\sigma k)$ over the given set. For the last sentence use $A=\prod_i(d^2-v_i^2k^2)$ and $M=2r+2$. As in [PR1 §3 step 4](../principle.md), (Q) gives $e^{-aH_N}E_{m,N}\Omega_N\to\sum_ee^{-ae}u_{m,e}$ in norm, with or without (B). So (W$_r$) at $m$ says $\mathcal E_m\subset\{v_i|m|\}$, and at $m=\pm1$ that $\mathcal E_{\pm1}=\varnothing$. ∎

## 2. The curve is a union of lines

Call a field **local** if it satisfies the definition in [SW6](../sparse-wave/finite-speeds.md#inputs) with the bound $v_r|m|$ on energy changes replaced by some polynomial $\pi(|m|)$ with nonnegative coefficients.

**Output SL2a.** (E), (U) and (D) of [SW6a](../sparse-wave/finite-speeds.md#inputs) hold for these fields.

**⟨1⟩1.** (E) holds.

**Proof.** In a product of $h$ modes with indices $m_j$ the intermediate energies exceed the input by at most $\sum_j\pi(|m_j|)$. So the product, multiplied by a fixed power of $1+H$, has norm on the band through $K$ bounded by a polynomial in $K$ and the $|m_j|$. The rest is SW6a step 1, which uses only this bound, the rapid decay of the Fourier coefficients and (0).

**⟨1⟩2.** (U) holds.

**Proof.** SW6a step 2 uses only (0) and the separating vacuum.

**⟨1⟩QED.** (D) holds by SW6a step 3. It uses commutation of separated smearings, from (0), and polynomial bounds on the entries, from step 1. ∎

**Inputs for SL2.** (B), and a real polynomial $A\ne0$ which vanishes on all of $\mathcal S$, that is over every $m\ne0$. Neither (F) nor (1) is used.

**Output SL2.** There is a finite set $\Lambda$ of at most $\deg A$ pairs $\lambda=(s,\beta)$ of real numbers with $s\ne0$, read as lines $d=sk+\beta$, with the following properties.

1. Every nonzero entry of every $E_m$, $m\in\mathbb Z$, has its transfer $d$ on one of the lines, $d=sm+\beta$. Each $E_m$ maps $\mathcal V$ to itself, and $AE$ is a local field for every real polynomial $A$.
2. For $\lambda\in\Lambda$ let $Q_\lambda$ be the product of $d-s'k-\beta'$ over the other lines. Then $B_{Q_\lambda}$ is not identically zero.
3. If $(s,\beta)\in\Lambda$, then $(s,-\beta)$ and $(s,0)$ belong to $\Lambda$.

**⟨1⟩1.** There are pairwise nonproportional irreducible factors $P_j\in\mathbb R[d,k]$ of $A$, $j\in\mathcal J\ne\varnothing$, such that $\prod P_j=0$ on $\mathcal S$ and, with $Q_j=\prod_{i\ne j}P_i$, no $B_{Q_j}$ is identically zero. Each $P_j$ involves $d$, is irreducible over $\mathbb C$, and has a zero in $\mathcal S$ over all but finitely many $m$.

**Proof.** Take a minimal set of irreducible factors whose product vanishes on $\mathcal S$. If $\mathcal S$ were empty, all $E_m\Omega$ would vanish. By (U) all short smoothed fields $E_q(f)$ would vanish, hence all entries of $H=E_0$, contrary to the unit excitation. So $\mathcal J\ne\varnothing$. By minimality $Q_j$ does not vanish on $\mathcal S$, so $B_{Q_j}\ne0$. A nonzero polynomial has finitely many zeros. Over every other $m$ there is a point of $\mathcal S$ with $Q_j\ne0$, hence $P_j=0$. So $P_j$ has infinitely many real zeros, over infinitely many $m$, and it involves $d$. If it were reducible over $\mathbb C$, it would be a constant times $G\bar G$ with $G$ irreducible and not proportional to $\bar G$. Its real zeros would satisfy $G=\bar G=0$ and be finite in number.

**⟨1⟩2.** Every nonzero entry of $E_m$ of transfer $d$ satisfies $\prod_jP_j(d,m)=0$. The assertions of item 1 on $\mathcal V$ and locality hold.

> **⟨2⟩1.** The first claim holds.
>
> **Proof.** Write $\prod_jP_j=\sum a_{il}d^ik^l$. For $f$ and $q$ of small support put $Y(q,f)=\sum a_{il}\,i^{\,i}E_{q^{(i)}}(\partial^lf)$, where $i^{\,i}$ is the $i$th power of the imaginary unit. At mode $m$ and transfer $d$ it carries the factor $\tilde q(d)\prod_jP_j(d,m)$. So it kills $\Omega$, and it satisfies the weak identity on a proper arc. By (U) it vanishes. Write $e_m$ as a finite sum of short profiles and choose $q$ with $\tilde q(d)\ne0$.
>
> **⟨2⟩QED.** No $P_j(\cdot,m)$ is identically zero, since $k-m$ would divide $P_j$. So $E_m$ has at most $\sum_j\deg P_j$ transfers, and they are bounded by a polynomial in $|m|$. By finite multiplicity $E_m$ maps $\mathcal V$ to itself, and (Q) bounds its norm on the band through $K$ by a polynomial in $K,|m|$. Let $q$ shrink in the weak identity for $E_q$, as in PR4 Q1 QED. Then $E$ is local. Spatial derivatives of the test preserve the weak identity, and so do time derivatives, on slightly larger arcs, by PR4 Q2 step 1.

**⟨1⟩3.** For fields $X^1,X^2,X^3$ of the form $AE$ the function
$$
 \tau(k_1,k_2)=\langle\Omega,[X^3_{k_3},[X^1_{k_1},X^2_{k_2}]]\Omega\rangle,\qquad k_1+k_2+k_3=0,
$$
is a polynomial on $\mathbb Z^2$.

**Proof.** For smooth tests put $\mathcal T(f_1,f_2,f_3)=\langle\Omega,[X^3(f_3),[X^1(f_1),X^2(f_2)]]\Omega\rangle$. By (E) all products converge absolutely. Smearings with disjoint supports commute on $\mathcal V$ by PR4 Q2 step 2 / ⟨2⟩1, applied to their real and imaginary parts. By truncation they commute on the vectors obtained from $\mathcal V$ by one further smearing. So $\mathcal T=0$ if $f_1,f_2$ have disjoint supports. By the Jacobi identity $\mathcal T=0$ also if the support of $f_3$ is disjoint from those of $f_1$ and $f_2$. Every point $(x_1,x_2,x_3)$ with not all $x_i$ equal has a product neighbourhood of one of these two kinds. So the distribution $\mathcal T$ is supported on $x_1=x_2=x_3$. By translation its Fourier coefficients vanish unless $k_1+k_2+k_3=0$. In the two differences it is supported at one point, and its polynomially bounded coefficients $\tau$ are polynomial.

**⟨1⟩4.** Let $Z_j\subset\mathbb C^2$ be the zero set of $P_j$. For every $j$ there is an $i$ with $Z_j+Z_i\subset Z_j$.

> **⟨2⟩1.** With $X=Q_jE$, the polynomial $\tau_j(k_1,k_2)=\langle\Omega,[(Q_j^\flat E)_{k_3},[X_{k_1},E_{k_2}]]\Omega\rangle$ satisfies $\tau_j(k,0)=-B_{Q_j}(k)$. So it is not zero.
>
> **Proof.** $E_0=H$ and $(Q_j^\flat E)_{-k}=X_k^*$. Hence $\tau_j(k,0)=-\langle\Omega,[X_k^*,[H,X_k]]\Omega\rangle=-\|H^{1/2}X_k\Omega\|^2-\|H^{1/2}X_k^*\Omega\|^2$, which is $-B_{Q_j}(k)$ by (2).
>
> **⟨2⟩2.** If $\tau_j(k_1,k_2)\ne0$ at an integer point, there are real $d_1,d_2$ and an $i$ with $(d_1,k_1)\in Z_j$, $(d_2,k_2)\in Z_i$ and $(d_1+d_2,k_1+k_2)\in Z_j$.
>
> **Proof.** One of the four products has a nonzero vacuum expectation. It passes through two intermediate energies, so its factors have nonzero entries with transfers $d_1,d_2,d_3$ of sum zero. Step 2 gives $\prod_iP_i(d_1,k_1)=0$ with $Q_j(d_1,k_1)\ne0$, so $P_j(d_1,k_1)=0$, and it gives some $P_i(d_2,k_2)=0$. The entry of $E_{k_3}$ of transfer $d_3$ is conjugate to one of $E_{-k_3}$ of transfer $-d_3$. So $\prod_iP_i(-d_3,-k_3)=0$ while $Q_j^\flat(d_3,k_3)=Q_j(-d_3,-k_3)\ne0$. Hence $P_j(-d_3,-k_3)=0$.
>
> **⟨2⟩QED.** Let $W_i=\{(p,p')\in Z_j\times Z_i:p+p'\in Z_j\}$, a closed subset of the irreducible surface $Z_j\times Z_i$. If all $W_i$ were proper, they would have dimension at most one, and so would their images under $(p,p')\mapsto(k,k')$. By ⟨2⟩2 these images contain all integer points outside the zeros of $\tau_j$, a Zariski dense set. This is a contradiction, so $W_i=Z_j\times Z_i$ for some $i$.

**⟨1⟩5.** Each $Z_j$ is a line $d=sk+\beta$ with real $s,\beta$, and the parallel line $d=sk$ is one of the $Z_i$.

**Proof.** Take $i$ from step 4. The set $T=\{t\in\mathbb C^2:Z_j+t\subset Z_j\}$ is closed. For $t\in T$ the curve $Z_j+t$ is irreducible, so it equals $Z_j$, and $T$ is a group. It contains the infinite set $Z_i$. For $0\ne t\in T$ all integer multiples of $t$ lie in $T$, so $\mathbb Ct\subset T$. Two linearly independent such $t$ would give $T=\mathbb C^2$ and $Z_j=\mathbb C^2$. So $T$ is a line through the origin. The irreducible curve $Z_i\subset T$ equals $T$. For $p\in Z_j$ the line $p+T$ lies in $Z_j$ and equals it. As $P_j$ involves $d$ and has infinitely many real zeros over different $m$, the line has the stated form.

**⟨1⟩QED.** Let $\Lambda$ be the set of these lines. Steps 1–2 give items 1, 2 and the bound on $\#\Lambda$. Step 5 gives $(s,0)\in\Lambda$. The line $-Z_j$ contains infinitely many points of $\mathcal S=-\mathcal S$, which lie on the finitely many lines of $\Lambda$. So $-Z_j$ is one of them, which is $(s,-\beta)\in\Lambda$. Let $s=0$. By step 1 the line $d=\beta$ contains points of $\mathcal S$ over infinitely many $m$, so $\beta\ne0$ and $|\beta|\in\mathcal E_m$ for infinitely many $m$. The vectors $P_{|\beta|}E_m\Omega$ are orthogonal, contrary to finite multiplicity. ∎

## 3. The lines pass through the origin

**Output SL3.** Assume (B), (F) and (1) for one $M\ge2$. Then there is a finite set $S\subset\mathbb R\setminus\{0\}$ of at most $M-2$ elements such that all entries of $E_m$ have transfers in $\{sm:s\in S\}$. So $\mathcal E_m\subset\{|s||m|:s\in S\}$ for every $m\ne0$, and (W$_r$) holds on the extraction with $\{v_i\}=\{|s|\}$ and any fixed $a,t>0$. Hence SW6 and SW7 apply. Conversely (W$_r$) gives (B), (F) and $r_m\le r$.

Use $\Lambda$ of SL2 for the polynomial of SL1 item 3. For $\lambda=(s,\beta)\in\Lambda$ let $A_k^\lambda$ be the part of $E_k$ of transfer $sk+\beta$. Call $k\in\mathbb Z$ **regular** if no two lines of $\Lambda$ meet over $k$. All but finitely many $k$ are regular. For these $E_k=\sum_\lambda A_k^\lambda$ and $(A_k^{(s,\beta)})^*=A_{-k}^{(s,-\beta)}$.

**⟨1⟩1.** $\|A_m^\lambda\Omega\|\le C(1+|m|)^{3/2}$ for regular $m$ and all $\lambda\in\Lambda$.

**Proof.** Put $G_\lambda(m)=\|A_m^\lambda\Omega\|^2-\|(A_m^\lambda)^*\Omega\|^2$. The two vectors have energies $sm+\beta$ and $-(sm+\beta)$, so at least one vanishes, and $G_\lambda$ has the sign of $sm$ for large $|m|$. For regular $m$, $M_j(m)=\sum_\lambda(sm+\beta)^jG_\lambda(m)$. Let $g_s(m)=|m|^{-3}\sum_\beta G_{(s,\beta)}(m)$ and $g=\max_s|g_s|$. By equality of signs $|G_\lambda|\le|m|^3g$. SL1 item 1 gives $\sum_ss^jg_s(m)=O(1)+O(g/|m|)$ for each fixed $j\ge0$. Invert the Vandermonde system of the distinct slopes. So $g=O(1)$. Apply this to $\lambda$ and to $(s,-\beta)$ at $-m$.

**⟨1⟩2.** Let $a,b,c\in\Lambda$ have one slope $s$ and offsets with $\beta_a+\beta_b+\beta_c=0$. For regular $k_1,k_2,k_3$ of sum zero put
$$
 t_{c|ab}(k_1,k_2)=\langle\Omega,[A^c_{k_3},[A^a_{k_1},A^b_{k_2}]]\Omega\rangle .
$$
Off finitely many lines of the $(k_1,k_2)$ plane it agrees with a polynomial $T_{c|ab}$ of degree at most five.

> **⟨2⟩1.** For $x\in\mathbb R$ let $Q^{a,x}$ be the product of $d-s'k-\beta'$ over the lines of $\Lambda$ that do not contain the point $(sx+\beta_a,x)$. Put $q^{a,x}(k)=Q^{a,x}(sk+\beta_a,k)$ and $q^a(k)=Q_a(sk+\beta_a,k)$. Then $q^{a,x}(x)\ne0$. The nonzero polynomials $q^a,q^b,q^c$ are products of constants and real linear factors.
>
> **Proof.** Definition. A line $(s',\beta')\ne a$ contributes the factor $(s-s')k+\beta_a-\beta'$, which is not identically zero.
>
> **⟨2⟩2.** For every $x$ the polynomial $\tau(k_1,k_2)=\langle\Omega,[(Q_cE)_{k_3},[(Q^{a,x}E)_{k_1},(Q_bE)_{k_2}]]\Omega\rangle$ equals $q^{a,x}(k_1)q^b(k_2)q^c(k_3)\,t_{c|ab}(k_1,k_2)$ at regular $k_1,k_2,k_3$ with $k_1\ne x$. The corresponding statements hold for the legs $b$ and $c$.
>
> **Proof.** It is a polynomial by SL2 step 3. At regular points $(Q_bE)_{k_2}=q^b(k_2)A^b_{k_2}$ and $(Q_cE)_{k_3}=q^c(k_3)A^c_{k_3}$. In $(Q^{a,x}E)_{k_1}$ only lines $\lambda=(s',\beta')$ through $(sx+\beta_a,x)$ remain. A term contributes only if its three transfers add to zero, which is $(s'-s)k_1+\beta'-\beta_a=0$. For $\lambda\ne a$ one has $s'\ne s$, and the only solution is $k_1=x$.
>
> **⟨2⟩3.** $t_{c|ab}$ agrees off finitely many lines with a polynomial $T_{c|ab}$.
>
> **Proof.** By ⟨2⟩2 it agrees with one rational function $R$ for all choices of $x$ and leg. With $Q_a$ in place of $Q^{a,x}$ its denominator divides $q^a(k_1)q^b(k_2)q^c(k_3)$, a product of factors $k_i-x$ with real $x$. The choice $Q^{a,x}$ shows that $k_1-x$ does not occur, since $q^{a,x}(x)\ne0$ and the other two factors are functions of $k_2$ and of $k_3$. The other legs are the same.
>
> **⟨2⟩QED.** Each of the four products in $t_{c|ab}$ is bounded by the norm of one mode or adjoint on $\Omega$ at each end and the norm of the middle mode on energies at most $C(1+|k_1|+|k_2|)$. By step 1 and (Q) the total is $O((1+|k_1|+|k_2|)^{3/2+2+3/2})$. Restrict to a ray in an integer direction where the top homogeneous part of $T_{c|ab}$ does not vanish and which leaves the excluded lines. So the degree is at most five.

**⟨1⟩3.** $T_{c|ab}$ is divisible by $k_3(k_3^2-1)$. It is divisible by $k_1$ if $\beta_a\ne0$, and by $k_2$ if $\beta_b\ne0$.

**Proof.** For the first claim use leg $c$ in step 2 with $x\in\{0,1,-1\}$. The mode $(Q^{c,x}E)_x$ and its adjoint kill $\Omega$, because $H\Omega=0$ and by (F). So $\tau=0$ on $k_3=x$, and $k_3-x$ divides $\tau$. It does not divide $q^{c,x}(k_3)q^a(k_1)q^b(k_2)$. So it divides $T_{c|ab}$. If $\beta_a\ne0$, use leg $a$ with $x=0$. The line $(s,0)$ is in $\Lambda$ by SL2 item 3 and does not contain $(\beta_a,0)$. So $Q^{a,0}(0,0)=0$. Since $E_0=H$ has only the transfer zero, $(Q^{a,0}E)_0=Q^{a,0}(0,0)H=0$. Conclude as before. The leg $b$ is the same.

**⟨1⟩4.** If $(s,\beta)\in\Lambda$ with $\beta\ne0$, then $T_{c|ab}=0$ for the three lines $+=(s,\beta)$, $-=(s,-\beta)$, $0=(s,0)$ in every order.

**Proof.** Let $x,y,-x-y$ be the momenta of the legs $+,-,0$ and $w(z)=z^3-z$. By step 3 and the degree bound the polynomials with outer leg $0$, $+$ and $-$ and cyclic inner order are
$$
 a\,xy\,w(-x-y),\qquad xy(x^2-1)\,l(x,y),\qquad xy(y^2-1)\,l'(x,y),
$$
with a constant $a$ and polynomials $l,l'$ of degree at most one. Indeed the outer leg $+$ gives $w(x)$ and its inner leg $-$ gives $y$, and similarly for $-$. By the Jacobi identity their sum is zero. Divide by $xy$ and write $l=l_1x+l_2y+l_3$, $l'=l_1'x+l_2'y+l_3'$. The cubic terms give $l_1=a$, $l_2=3a$, $l_1'=3a$, $l_2'=a$. The quadratic terms give $l_3=l_3'=0$. The linear terms are $a(x+y)-4a(x+y)$, so $a=0$. The other inner orders differ by a sign.

**⟨1⟩5.** All offsets in $\Lambda$ vanish.

**Proof.** Let $\lambda=(s,\beta)\in\Lambda$ with $\beta\ne0$ and take $\tau_\lambda(k_1,k_2)=\langle\Omega,[(Q_\lambda^\flat E)_{k_3},[(Q_\lambda E)_{k_1},E_{k_2}]]\Omega\rangle$ as in SL2 step 4. At regular points $(Q_\lambda E)_{k_1}=q^\lambda(k_1)A^{(s,\beta)}_{k_1}$, and taking adjoints $(Q_\lambda^\flat E)_{k_3}=q^\lambda(-k_3)A^{(s,-\beta)}_{k_3}$. Off finitely many lines only the part $A^{(s,0)}_{k_2}$ of $E_{k_2}$ can make the transfers add to zero. So $\tau_\lambda=0$ by step 4, on a Zariski dense set and hence everywhere. But $\tau_\lambda(k,0)=-B_{Q_\lambda}(k)$ is not identically zero by SL2 item 2.

**⟨1⟩QED.** Let $S$ be the set of slopes of $\Lambda$. SL2 item 1 and step 5 give the transfers, and $\#S\le\deg A\le M-2$. On $\Omega$ the transfer is the positive output energy. The norm convergence in SL1 QED gives (W$_r$). The converse is the last sentence there. ∎

## 4. The other tests do not give a list

**Inputs.** The critical quadratic density $h_0$ and the lattice divergence $w_3$ of [PR110 §§1–2](../ising-wave.md), on all large even sizes and all four punctures, with [PR110.4](../ising-wave.md#4-the-passing-surface-and-repair) and the preparation result PR109.3 used there. Take $H_n=D_n$, the unit normalisation of PR110. A fixed rescaling of the energy changes nothing below.

**Output SL4.** For all sufficiently small real $\lambda\ne0$ the fixed density $h_0+\lambda w_3$ has the same ring Hamiltonians and local algebras as $h_0$. It satisfies conditions 1, 2 and 3 of [PR1 §2](../principle.md#2-a-criterion-for-any-unitary-input), that is spectral control, (I) and (II). On every common extraction with entry limits, as in PR4 Q1 step 1, $\mathcal E_m$ contains $2\pi(p-r)$ for all half-odd integers $p>0>r$ with $p+r=m\ne0$. So $\mathcal E_m$ is infinite and unbounded for every $m\ne0$. So (B) and (F) fail and no (W$_r$) holds, although $h_0$ itself passes (III).

**⟨1⟩1.** The Hamiltonians and conditions 1–3 are as stated.

**Proof.** $w_3=w_1\otimes1-1\otimes w_1$ telescopes on every ring, on both signed seams, by PR110.1 step 4 and PR110.2 step 6. Conditions 1 and 2 depend only on $D_n$, the ground and the word algebras, and hold for $h_0$ by PR110.4. Condition (II) holds for every density of the ball with zero mass by PR110.2, and $w_3$ does not change the mass.

**⟨1⟩2.** Let $p>0>r$ be half-odd integers with $p+r=m\ne0$. The component of $E_{m,n}\Omega_n$ along the normalised state with these two low offsets tends in modulus to $4\pi|m\lambda|$, and its energy tends to $2\pi(p-r)$.

**Proof.** PR110.2 step 4 gives the coefficient $2\pi mb+O(n^{-1})$ at fixed $p,r$, with $b=-2\lambda$ by PR110.1 step 4. The two slopes are one at $h_0$ and are not changed by $w_3$. So the energy tends to $2\pi(|p|+|r|)$ by PR108.1 (3), as in PR110.2 step 6.

**⟨1⟩3.** On an extraction as stated, $e=2\pi(p-r)$ is an eigenvalue of $H$ in the unit puncture.

**Proof.** By step 2 the normalised pair states are eigenstates with energies converging to $e$. By the joint heat bound in step 1 the ranks on a fixed bounded band about $e$ are bounded. So the ordered comparison has a limiting coordinate of energy $e$.

**⟨1⟩4.** $\|u_{m,e}\|\ge4\pi|m\lambda|$.

**Proof.** By discreteness there is an interval about $e$ which contains no other limiting unit energy and whose endpoints are not limiting energies. Let $\Pi_n$ be the spectral projection of $H_n$ to it on the unit space. Its rank is eventually constant, and the entries on the ordered coordinates converge. So $\|\Pi_nE_{m,n}\Omega_n\|\to\|u_{m,e}\|$, also if $e$ is degenerate. The pair state lies in the range of $\Pi_n$ for large $n$ by step 3. So its coefficient in step 2 is a lower bound for this norm.

**⟨1⟩QED.** Steps 3 and 4 give the stated energies. At fixed $m$ they are $2\pi(2p-m)$ for all large $p$, infinitely many and unbounded, also at $m=\pm1$. So (F) and (B) fail. By the last sentence of SL1 QED (W$_r$) would give (B), so it fails. PR110.4 gives (III) for $h_0$. ∎

## 5. Reading the result

* **What has been removed.** The list in (W$_r$) was an input for infinitely many harmonics. On the extraction (B), (F) and (1) replace it. The count (1) concerns the harmonics up to one $M$. The bound (B) is still required at every harmonic. If $r_m\le r$ for all $m$, take $M=8r$. Then $2r(M-1)<M^2/4$. The first modes were already part of (W$_r$).
* **Per harmonic and common.** Under (B) and discreteness every $r_m$ is finite. With (F), SL3 says that the common list can fail only if (1) fails for every $M$. By SL1 item 4 at least $M-1$ signed speeds $e/m$ must then occur up to harmonic $M$, for every $M\ge2$.
* **What SL4 decides.** It is the example asked for in the third test of [PR138](../sparse-wave/README.md), for the general densities of PR1. It fails (F). It does not decide the question for densities with vanishing first modes, nor for the symmetric reflected densities of [PR10](../pressure.md).
* **Bounded speed.** Finite propagation bounds the speeds of the stress fields after the splitting, by SW7 item 3. It does not bound the energies in $E_m\Omega$. In SL4 the dynamics is that of $h_0$ and the energies at each harmonic are unbounded. So (B) and (F) are conditions on the choice of density as well as on the dynamics.
* **The count from the spectrum.** $r_m$ is at most the number of distinct limiting unit levels in $(0,w_0|m|]$ with the shift character of $E_m\Omega$. On the finite rings count up to a cutoff strictly above $w_0|m|$, since an endpoint level may be approached from above. This bounds (1) by finitely many levels, but it is often too crude.
* **Linear growth occurs without (F).** Let $\psi_1,\psi_2$ be chiral Majorana fields in the antiperiodic sector with different speeds $s_1,s_2>0$. The field $i\psi_1\psi_2$ is local. On the vacuum its creating mode at harmonic $m\ge1$ has the $m$ distinct energies $s_1p+s_2(m-p)$, $p=\frac12,\dots,m-\frac12$. These satisfy (B) and have no common list. Adding the derivative of this field to $s_1T_1+s_2T_2$ keeps the Hamiltonian and gives a nonzero first mode, so (F) fails. The example does not show that (1) is sharp under (F). It is not used in the proofs.
* **Use of local preparation.** The separating vacuum is used only through (U), in SL2 and SL3. SL1 uses locality of the limiting fields and not (U).

**Open.** Do (B) and (F) alone give a common list? No example with (B), (F) and unbounded $r_m$ is known here. Derive (B) for the symmetric densities of [PR10](../pressure.md) from (R) and (F). Bound $r_m$ for a candidate bond. These questions concern a supplied interaction and are not being pursued.
