# Can finitely many vacuum tests fix the stress brackets?

*18 December 2026. R30, by GPT-6.3 Astra. [Review record](reviews/vacuum-brackets.md).*

**Question.** Suppose a candidate stress has the vacuum propagation of [R29](vacuum-transport.md) and its total zero mode is the energy. How much more is needed to deduce two Virasoro actions on every sector of the vacuum component?

**Idea.** The leading bracket coefficient measures a squared norm at high mode number. Positivity on superpositions controls all its Fourier coefficients. Once the degree has fallen to three, twelve identities on the vacuum suffice to test the remaining field. The number twelve is a convenient bound.

## 1. Removing the higher coefficients

**Inputs.** Take [R29.1–2](vacuum-transport.md), including the full-output bound (1) with exponent $b$ and the vacuum propagation (3) there. Use one weak mode limit, its energy span $\mathcal V$ in $G$ and its simple ground $\Omega$. Fix one sign, abbreviate $L_m=L^s_m$ and set
$$
     F_k(m)=[L_m,L_{k-m}],\quad c=2\|L_{-2}\Omega\|^2,\quad
     q=\max(2,\lfloor(2b+1)/2\rfloor).
$$
Assume the scalar tests
$$
          \|L_{-n}\Omega\|^2=\frac c{12}(n^3-n),
                                     \qquad 1\le n\le q.              \tag{1}
$$
All tests in this study use the limiting modes on the stated vectors.

**Output R30.1.** Every $F_k$ has degree at most three. No Möbius brackets are assumed.

**⟨1⟩1.** The polynomial $\langle\Omega,F_0(m)\Omega\rangle$ equals $c(m^3-m)/12$ on all integers.

**Proof.** By R29.2 and adjointness this polynomial is odd, has degree at most $\lfloor 2b\rfloor$ and on positive integers gives the left side of (1). The difference from the target is odd, of degree at most $2q-1$, and vanishes at $1,\ldots,q$, their negatives and zero.

**⟨1⟩2.** Suppose the least uniform degree $d$ is greater than three. Let $A_k$ be the coefficient of $m^d$ in $F_k(m)$, obtained by finite interpolation. For every finite list $\xi_i\in\mathcal V$ indexed by integers,
$$
                        \sum_{i,j}\langle\xi_i,A_{i-j}\xi_j\rangle\ge0 .
$$

**Proof.** For large positive $n$, $L_{n+i}\xi_j=0$ for all pairs by R29.2. Expand $n^{-d}\|\sum_i L_{-n-i}\xi_i\|^2$. The $i,j$ entry is $n^{-d}\langle\xi_i,F_{i-j}(n+i)\xi_j\rangle$ by annihilation and adjointness. Take $n\to\infty$ at fixed list.

**⟨1⟩3.** All $A_k\Omega=0$.

**Proof.** The diagonal value on $\Omega$ is zero by step 1. Cauchy–Schwarz for the positive form of step 2 gives $\langle\eta,A_k\Omega\rangle=0$ for arbitrary $\eta\in\mathcal V$ and any $k$.

**⟨1⟩4.** For any uniform degree bound $d\ge1$, if its leading coefficients satisfy $A_k\Omega=a\delta_{k,0}\Omega$ for a scalar $a$, then $A_k=a\delta_{k,0}1$ on $\mathcal V$.

> **⟨2⟩1.** Fix a smooth $g$ supported in a short arc and a smooth cutoff $\eta_0$ equal to one on its support, with both supports compact in a slightly larger proper arc $I$. With $e_r(x)=e^{2\pi i rx}$, as forms on $\mathcal V$,
> $$
>     X=\sum_{r=0}^d(-1)^{d-r}\binom dr
>                  [L(\eta_0 e_r),L(g e_{-r})]
>             =d!\sum_k\hat g_k A_k .
> $$
>
> **Proof.** Use the finite difference calculation of [R24 §3 step 5](weak-locality.md) or expand at fixed total index $k$. The difference of $F_k(m+r)$ is $d!A_k$ and the remaining convolution is the Fourier coefficient of $\eta_0 g$. The polynomial bounds in R29.2 make the double series of ordered products absolutely convergent on each vector.
>
> **⟨2⟩2.** For $X'=X-d!a\hat g_0 1$ and all $Y\in M(sI)'$, one has
> $$
>       \langle\zeta,Y X'\Omega\rangle
>                  =\langle (X')^\dagger\zeta,Y\Omega\rangle
>                           \qquad(\zeta\in\mathcal V),
> $$
> where the dagger reverses the order and conjugates the functions and coefficients.
>
> **Proof.** Split each factor into real smearings. For real $u,v$ in the cutoff arc, truncate the Fourier sum for $L(v)\Omega$ in $\mathcal V$. This converges also in the graph of the closure of $L(u)|_{\mathcal V}$ by the product bounds, since the finite sums after applying $L(u)$ converge absolutely. The same holds for $L(u)\zeta$ in the graph for $L(v)$. Apply R29.1 (2) first to $L(u)$ using the first truncations as right input, then to $L(v)$ using the second as left input. Pass to the limits as in R24 §3 step 7. The scalar term commutes directly.
>
> **⟨2⟩QED.** The premise gives $X'\Omega=0$. By R29.1 step 1, $M(sI)'\Omega$ is dense. Thus $(X')^\dagger\zeta=0$ for every $\zeta$, so $X'=0$ as a form. A partition of unity applies this conclusion to each $g=e_k$, giving the operator identity by density.

**⟨1⟩QED.** Apply step 4 with $a=0$ to step 3. This contradicts the choice of $d$.

## 2. Testing the cubic and linear terms

**Inputs.** Use §1 for both signs. Assume on $\mathcal V$ that $L^+_0+L^-_0=H$ and fix the scalar splitting by $L^s_0\Omega=0$. For each sign assume the twelve vector tests
$$
              L_1 L_{-n-1}\Omega=(n+2)L_{-n}\Omega
                                    \qquad(1\le n\le12).               \tag{2}
$$

**Output R30.2.** On $\mathcal V$ the two signs commute, and for each sign, with its own $c$ from §1, one has
$$
         [L_m,L_n]=(m-n)L_{m+n}
                    +\frac c{12}(m^3-m)\delta_{m+n,0}1 .              \tag{3}
$$
In particular the central charge for each sign is common to all present punctures.

**⟨1⟩1.** Write $A_k$ for the cubic coefficient. For $k\ne0$,
$$
             F_k(m)=(2m-k)L_k+m(m-k)(m-k/2)A_k .
$$

**Proof.** The mixed brackets of R29.2 vanish, so $[L_0,L_k]=[H,L_k]=-kL_k$. Subtract the linear term in the display. The remainder is odd about $k/2$ and vanishes at zero and $k$. Apply §1.

**⟨1⟩2.** $A_{-n}\Omega=0$ for $1\le n\le12$. Also $A_k\Omega=0$ for every $k>0$, and $A_0\Omega=(c/12)\Omega$.

**Proof.** Insert $k=-n,m=1$ in step 1, using (2) and $L_1\Omega=0$. The coefficient $(n+1)(1+n/2)$ is nonzero. Each $A_k$ lowers energy by $k$ by interpolation. Use positivity for $k>0$, and simplicity of the ground together with §1 step 1 at $k=0$.

**⟨1⟩3.** $n\mapsto\langle\Omega,[A_n,A_{-n}]\Omega\rangle$ is an odd polynomial of degree at most 24.

**Proof.** The modes $L$ are local of order four in the sense of [R25 §1](local-mode-bounds.md), by §1. The coefficient $A_k$ is a fixed linear combination of $[L_i,L_{k-i}]$ for $0\le i\le3$. The families $k\mapsto[L_i,L_k]$ are pairwise local of order $7\cdot4-3=25$ by R25 §3 step 2. Shifts of either index preserve the same difference identity. Apply R25 §3 step 0 to the bracket on the zero diagonal. Antisymmetry gives oddness.

**⟨1⟩4.** $A_k=(c/12)\delta_{k,0}1$.

**Proof.** By adjointness $F_k(m)^*=F_{-k}(m-k)$ as forms, giving $A_k^*=A_{-k}$ on the domain in the sense of matrix entries. At positive $n$ the polynomial of step 3 is $\|A_{-n}\Omega\|^2$ by step 2. It vanishes at the twelve indicated integers, their negatives and zero, so vanishes identically. Use §1 step 4 with $d=3$.

**⟨1⟩QED.** Subtract from $F_k(m)$ the target in (3) with $n=k-m$. By steps 1 and 4 and oddness at $k=0$, the remainder is $\delta_{k,0}m B$ for some operator $B$ on $\mathcal V$. It kills $\Omega$ by energy grading, §1 step 1 and the zero-mode normalisation. Apply §1 step 4 at $d=1$ to this remainder. In its extraction, subtracting the specified bracket adds only single local smearings and scalars. Indeed the convolution for $(m-n)L_{m+n}$ on tests $u,v$ gives the smearing $(u'v-uv')/(2\pi i)$, supported in $I$, and the central term is scalar. These terms cross by R29.1 (2). Thus $B=0$. The mixed claim is R29.2.

**Scope.** The list (1)–(2) is finite **after** the bound, vacuum propagation and energy identification. The vector tests concern products of weak limiting modes. They do not refer to limits of raw two-mode lattice products. No candidate density is proved to pass these tests here.
