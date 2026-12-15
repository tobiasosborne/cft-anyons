# Product bounds from locality and positive energy

*15 December 2026. [Referee report and scope](reviews/local-mode-bounds.md). Opus 5.5 wrote the proof, exponents and finite-energy corollary from an outline by GPT-6.3 Astra. GPT-6.3 Astra reviewed the result.*

**Question.** [R24](weak-locality.md) needs the closure-domain condition (C) and records that no route to it from single-mode bounds and Jacobi was found. Do locality of the limit modes, the adjoint relation and positive energy alone give polynomial bounds on products of modes, and hence (C)?

## 1. Setting

The mode lemma concerns the limit operators. Take a positive integer $p$. Let $\mathcal D'$ be a subspace of a Hilbert space and let $L_m\colon\mathcal D'\to\mathcal D'$, $m\in\mathbb Z$, be linear.

- **(A) Adjoint.** $\langle\eta,L_m\xi\rangle=\langle L_{-m}\eta,\xi\rangle$ for $\eta,\xi\in\mathcal D'$.
- **(Loc$_p$) Locality.** $\sum_{r=0}^p(-1)^r\binom pr[L_{a-r},L_{b+r}]=0$ on $\mathcal D'$ for all $a,b\in\mathbb Z$.
- **(F) Finite energy.** For each $\zeta\in\mathcal D'$ there is $M_\zeta$ with $L_m\zeta=0$ for all $m>M_\zeta$.

(Loc$_p$) says that $m\mapsto[L_m,L_{k-m}]\zeta$ has vanishing $p$-th difference for each $k$, so it is a $\mathcal D'$-valued polynomial in $m$ of degree less than $p$. It is the coefficientwise form of $(x-y)^p[L(x),L(y)]=0$ for $L(x)=\sum_mL_mx^{-m}$.

**Fields.** A field is a family $\varphi=(\varphi_n)_{n\in\mathbb Z}$ of linear maps $\mathcal D'\to\mathcal D'$. Fields $\varphi,\psi$ are local of order $N$ if $\sum_r(-1)^r\binom Nr[\varphi_{a-r},\psi_{b+r}]=0$ for all $a,b$, written $(x-y)^N[\varphi(x),\psi(y)]=0$. For $i\in\mathbb Z$ the bracket field is $(\varphi_i\cdot\psi)_n=[\varphi_i,\psi_n]$, the coefficient of $x^{-i}$ in $[\varphi(x),\psi(y)]$. Put $A^i=L_i\cdot L$. A field $\varphi^\dagger$ is an adjoint partner of $\varphi$ if $\langle\eta,\varphi_n\xi\rangle=\langle\varphi^\dagger_{-n}\eta,\xi\rangle$. Then $L^\dagger=L$ and $(\varphi_i\cdot\psi)^\dagger=-(\varphi^\dagger_{-i}\cdot\psi^\dagger)$, so $(A^i_n)^\dagger=-A^{-i}_{-n}$.

Formal series are bookkeeping only. Multiplying a family indexed by $\mathbb Z^2$ or $\mathbb Z^3$ by a polynomial gives finite combinations of its members, these multiplications compose, and extracting the coefficient of $x^{-i}$ commutes with multiplication by polynomials in the other variables. No infinite sum of operators occurs before §5.

## 2. Result

**R25.** Assume (A), (Loc$_p$) and (F).

1. *Single modes.* For $\zeta\in\mathcal D'$, $\|L_n\zeta\|^2-\|L_{-n}\zeta\|^2=P_\zeta(n):=\langle\zeta,[L_{-n},L_n]\zeta\rangle$, an odd polynomial in $n$ of degree at most $p-1$. Hence $\|L_n\zeta\|\le C_\zeta(1+|n|)^{(p-1)/2}$.
2. *Dong.* Each $A^i$ is local with $L$ of order $3p-1$, and $A^i,A^j$ are local of order $7p-3$, for all $i,j$.
3. *Fixed brackets.* $\|[L_i,L_n]\zeta\|\le C_{i,\zeta}(1+|n|)^{(7p-4)/2}$ for each fixed $i$.
4. *Products.* $\|L_mL_n\xi\|\le C_\xi(1+|m|+|n|)^{(9p-6)/2}$ for all $m,n$.
5. *Words.* For each $r$ there is $e_r$, depending only on $p$ and $r$, with $\|L_{m_1}\cdots L_{m_r}\xi\|\le C_{\xi,r}(1+|m_1|+\dots+|m_r|)^{e_r}$.

The exponents do not depend on the vector. The constants do.

**Corollary (R24 without (C)).** Assume the hypotheses of R24 except (C). Let $\mathcal D_{\rm fin}$ be the span of the eigenvectors of $H$ lying in $\mathcal D$. Then (C) holds at every $\zeta\in\mathcal D_{\rm fin}$ in both orders, and the Virasoro relations of R24 hold on $\mathcal D_{\rm fin}$. If $\mathcal D$ is spanned by eigenvectors of $H$, R24 holds verbatim without (C).

## 3. Proof of R25

**Step 0. Interpolation.** If $f\colon\mathbb Z\to V$ has vanishing $q$-th difference then $f(m)=\sum_{t=0}^{q-1}\ell_t(m)f(t)$ with Lagrange polynomials $|\ell_t(m)|\le c_q(1+|m|)^{q-1}$. An identity of forms on $\mathcal D'\times\mathcal D'$ between operators preserving $\mathcal D'$ is an identity of $\mathcal D'$-valued functions, since a vector of $\mathcal D'$ orthogonal to $\mathcal D'$ is zero. No density is needed. (F) applies to every vector of $\mathcal D'$, in particular to $L_j\zeta$.

**Step 1. Single modes.** By (A), $\|L_n\zeta\|^2=\langle\zeta,L_{-n}L_n\zeta\rangle=P_\zeta(n)+\|L_{-n}\zeta\|^2$. (Loc$_p$) at $a+b=0$ makes $n\mapsto[L_{-n},L_n]$ polynomial of degree at most $p-1$, odd by antisymmetry. For $n<-M_\zeta$ the second term vanishes, so $\|L_n\zeta\|^2=P_\zeta(n)$. For $n>M_\zeta$, $L_n\zeta=0$. Finitely many $n$ remain.

**Step 2. Dong.** Let $\varphi,\psi,\chi$ be pairwise local with orders $a$ for $(\varphi,\psi)$, $b$ for $(\varphi,\chi)$ and $c$ for $(\psi,\chi)$. Write $(y-z)^{c+a+b-1}=(y-z)^c\sum_{i+j=a+b-1}\binom{a+b-1}i(y-x)^i(x-z)^j$ and apply it to the family $[[\varphi_\alpha,\psi_\beta],\chi_\gamma]$, i.e. $[[\varphi(x),\psi(y)],\chi(z)]$. If $i\ge a$ the term contains $(x-y)^a$, which kills the inner bracket. Otherwise $j\ge b$, and by Jacobi on $\mathcal D'$ the family is $[\varphi(x),[\psi(y),\chi(z)]]-[\psi(y),[\varphi(x),\chi(z)]]$, killed by $(y-z)^c$ and $(x-z)^b$ respectively. Taking the coefficient of $x^{-i}$ gives that $\varphi_i\cdot\psi$ and $\chi$ are local of order $a+b+c-1$, uniformly in $i$. With $\varphi=\psi=\chi=L$ this is $3p-1$. With $\varphi=\psi=L$ and $\chi=A^i$ it is $p+2(3p-1)-1=7p-3$.

**Step 3. Fixed brackets.** Fix $i$ and $\zeta$. For $n>\max(M_\zeta,M_{L_i\zeta})$, $A^i_n\zeta=L_iL_n\zeta-L_nL_i\zeta=0$. For $-n>\max(M_\zeta,M_{L_{-i}\zeta})$, likewise $A^{-i}_{-n}\zeta=0$, so
$$\|A^i_n\zeta\|^2=-\langle\zeta,A^{-i}_{-n}A^i_n\zeta\rangle=-\langle\zeta,[A^{-i}_{-n},A^i_n]\zeta\rangle ,$$
a polynomial in $n$ of degree at most $7p-4$ by Step 2 at total index $0$. Finitely many $n$ remain.

**Step 4. Products.** By Step 0 at fixed $m+n$, $[L_m,L_n]\xi=\sum_{t<p}\ell_t(m)A^t_{m+n-t}\xi$, so by Step 3
$$\|[L_m,L_n]\xi\|\le C_\xi(1+|m|)^{p-1}(1+|m+n|)^{(7p-4)/2}. \tag{3.1}$$
*Case $m\ge0$.* $L_mL_n\xi=[L_m,L_n]\xi+L_nL_m\xi$. The second term vanishes for $m>M_\xi$, and for the finitely many other $m$ Step 1 applies to the vector $L_m\xi$.
*Case $m<0$.* Put $\eta=L_n\xi$. Step 1 gives $\|L_m\eta\|^2=\|L_{-m}\eta\|^2+P_\eta(m)$, and by Step 0, $|P_\eta(m)|\le c_p(1+|m|)^{p-1}\sum_{|t|<p}\|L_t\eta\|^2$. The first term is the case $-m>0$ already treated. For fixed $t$, $\|L_tL_n\xi\|\le\|A^t_n\xi\|+\|L_nL_t\xi\|$, bounded by Steps 3 and 1. Collecting exponents gives item 4.

**Step 5. Words.** Let $\mathcal G_0=\{L\}$ and let $\mathcal G_{g+1}$ add to $\mathcal G_g$ all $\pm\varphi_i\cdot\psi$ with $\varphi,\psi\in\mathcal G_g$, $i\in\mathbb Z$. By Step 2 any two fields of $\mathcal G_g$ are local of order $N_g$ with $N_0=p$ and $N_{g+1}=7N_g-3$. Each $\mathcal G_g$ is closed under adjoint partners. Every $\varphi\in\mathcal G_g$ satisfies (F), since $(\varphi_i\cdot\psi)_n\zeta=\varphi_i\psi_n\zeta-\psi_n\varphi_i\zeta$.

We prove $S_r$, the following assertion. For $\xi\in\mathcal D'$ and $\varphi^1,\dots,\varphi^r\in\mathcal G_g$ there is a polynomial bound on $\|\varphi^1_{m_1}\cdots\varphi^r_{m_r}\xi\|$ with exponent depending only on $p,g,r$. Assume $S_{r-1}$ for all generations and write $\varphi=\varphi^1$, $m=m_1$, $\eta=\varphi^2_{m_2}\cdots\varphi^r_{m_r}\xi$.

- *$m\ge0$.* Commute $\varphi_m$ to the right. Each $[\varphi_m,\varphi^j_{m_j}]=\sum_{t<N_g}\ell_t(m)(\varphi_t\cdot\varphi^j)_{m+m_j-t}$ by Step 0, a word of length $r-1$ in $\mathcal G_{g+1}$ with polynomially bounded coefficient. The final term $\varphi^2_{m_2}\cdots\varphi^r_{m_r}\varphi_m\xi$ vanishes for large $m$ and is a word of length $r-1$ on one of finitely many fixed vectors otherwise.
- *$m<0$.* With $\varphi^\dagger_{-m}$ as adjoint partner, $\|\varphi_m\eta\|^2=\|\varphi^\dagger_{-m}\eta\|^2+\langle\eta,[\varphi^\dagger_{-m},\varphi_m]\eta\rangle$, where the adjoint partner already includes its sign. The first term is the previous case. The second is a polynomial in $m$ of degree below $N_g$, whose node values at $m=-t$, $0\le t<N_g$, are differences of $\|\varphi_{-t}\eta\|^2$ and $\|\varphi^\dagger_t\eta\|^2$. For fixed $t$ these are bounded by commuting the fixed mode through $\eta$, where $[\varphi_{-t},\varphi^j_{m_j}]=(\varphi_{-t}\cdot\varphi^j)_{m_j}$ exactly.

Only $S_{r-1}$ for finitely many fields of $\mathcal G_{g+1}$ and finitely many vectors is used. For $r=1$ the same argument as Step 3 applies with the pair $\varphi^\dagger,\varphi$, using order $N_g$. Their commutator gives the squared norm for all sufficiently negative indices, and (F) handles the positive tail. Item 5 is $S_r$ for $g=0$. $\square$

## 4. Scope, weakenings and failures

- **Inputs.** Only (A), (Loc$_p$), (F) and positivity of the Hilbert norm are used. Positivity of $H$ and the grading $[H,L_m]=-mL_m$ enter only to give (F) (§5). Uniqueness of the vacuum is not used. In R24, (B) and the lattice enter only through the order $p$.
- **(F) cannot be dropped.** On $L^2(\mathbb R)$ take $\mathcal D'=\operatorname{span}\{e^{ikx}e^{-x^2}:k\in\mathbb Z\}$ and $L_m=e^{m^2}e^{imx}$. Then (A) and (Loc$_1$) hold, the modes commute, and $\|L_n\xi\|=e^{n^2}\|\xi\|$. Locality and adjoints alone give no growth bound.
- **Per vector only.** The proof gives no uniform control of $C_\xi$ in a graph norm. R25 gives no energy bound $\|L_m\xi\|\le C(1+|m|)^b\|(\mathbf1+H)^q\xi\|$ and no uniformity in $N$. It gives the product clause of R23's (E) on $\mathcal D'$, but not the invariance of $\mathcal D$ under smeared modes.
- **Exponents are crude.** For the Virasoro vacuum module $p=4$, and item 4 gives $15$ where $3$ is true. Oddness of $P_\eta$ halves the interpolation nodes in Step 4, and (W) supplies the node $t=1$, so for $p=4$ only $A^{\pm2}$ is needed there. Step 3 still uses all $t<p$ through (3.1). No sharper route was pursued.
- **Two chiralities.** In R24 the mixed modes commute (R24 Step 2), so the family $\{L^+,L^-\}$ is pairwise local and Step 5 covers mixed words.
- **Failed shortcut.** Interpolating $[L_m,L_{k-m}]\xi$ at nodes where one mode annihilates $\xi$ returns a fixed mode applied to $L_{n'}\xi$ with $n'$ unbounded, which is the original problem. The positivity identity for $A^i$ in Step 3 is what breaks the circle.

## 5. Proof of the corollary

The eigenvectors of $H=L^+_0+L^-_0$ in $\mathcal D$ satisfy $H\zeta=h\zeta$ with $h=\langle\zeta,H\zeta\rangle/\|\zeta\|^2\ge0$ by (P). R24 Step 2 and (W) give $[H,L^s_m]=-mL^s_m$, so $L^s_m\zeta$ is an eigenvector with eigenvalue $h-m$, and positivity forces $L^s_m\zeta=0$ for $m>h$. So $\mathcal D_{\rm fin}$ is invariant, contains $\Omega$, and satisfies (A), (Loc$_p$) and (F) for both chiralities, with $p$ from R24 Step 1. Item 4 and the truncation of R24 §4 give (C) at each $\zeta\in\mathcal D_{\rm fin}$, in both orders, with closures taken from $\mathcal D$.

Run R24 Steps 3–8 with $d$ the least degree bounding every $F_k$ on $\mathcal D_{\rm fin}$. Since $F_k(m)\zeta\in\mathcal D_{\rm fin}$ for $\zeta\in\mathcal D_{\rm fin}$, Step 0 makes it a $\mathcal D_{\rm fin}$-valued polynomial of degree at most $d$, with top coefficient $A_k\zeta\in\mathcal D_{\rm fin}$. So for every $\eta\in\mathcal D$ the form $\langle\eta,F_k(m)\zeta\rangle$ has degree at most $d$, and the identity $X=d!\,A(g)$ of R24 Step 5 holds on $\mathcal D\times\mathcal D_{\rm fin}$. Steps 3–4 use only Jacobi, (W), Step 2 and (P), and hold on the invariant $\mathcal D_{\rm fin}$. In Step 7, $X\Omega=0$ follows by pairing with the dense $\mathcal D$, and the crossing at $\zeta\in\mathcal D_{\rm fin}$ gives $X(\zeta,\zeta')=0$ for $\zeta'\in\mathcal D_{\rm fin}$. After the partition of unity of Step 8, $A_k\zeta'\in\mathcal D_{\rm fin}$ is orthogonal to $\mathcal D_{\rm fin}$, so $A_k=0$ on $\mathcal D_{\rm fin}$ and $d\le3$. For the centre, $B\Omega\in\mathcal D_{\rm fin}\cap\ker H=\mathbb C\Omega$, and the scalar crossing of Step 8 runs as before. In particular (C) at $\Omega$ follows from (B), (W), (P) and R24 Steps 1–2, even if the span of eigenvectors in the domain is not dense.

No density of $\mathcal D_{\rm fin}$ is needed. If it is not dense, the relations are proved only on $\mathcal D_{\rm fin}$, which contains the vacuum module $\operatorname{span}\{L^{s_1}_{m_1}\cdots L^{s_r}_{m_r}\Omega\}$.

## References

- [weak-locality.md](weak-locality.md) (R24), Steps 1, 2, 5, 7, 8 and §4 (truncation from product growth to (C)).
- [virasoro.md](virasoro.md) (R1), Step 1 (adjoint relation of limit modes).
- [growing-range.md](growing-range.md) (R23), hypothesis (E) and Steps 3–5.
- Step 2 is Dong's lemma from vertex algebra theory, proved here from scratch. The standard statement was not rechecked against a source and is not used.
