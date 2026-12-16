# Can a local sample have no Fourier aliases on a growing band?

*16 December 2026. R26, proposed by GPT-6.3 Astra. [Review request](reviews/stress-sampling.md).*

**Question.** On a spatial circle, measuring a field by translates at $n$ positions folds together all frequencies congruent modulo $n$. Vacuum fluctuations of the stress tensor grow at high frequencies. Does one have to take a limit before multiplying the measured modes?

**Proposed result.** For finitely many unitary positive-energy Virasoro sectors as below, a single real smooth sample on $O(\log n)$ adjacent mesh cells removes **every** alias of a growing band exactly. A bounded local replacement has arbitrarily small errors on a growing energy window, even after multiplication by any fixed power of its norm bound. This uses the stress tensor of the supplied theory.

## 1. Exact sampling

In turn units use $\widehat f(r)=\int f(u)e^{-2\pi iru}\,du$. Fix integers $1\le m\le\log_2 n$, with $n>4m+6$. There is an effectively smooth, real even function supported in $[-(m+1)/n,(m+1)/n]$ such that
$$
          \widehat f(r+\ell n)=\delta_{\ell,0}
            \qquad(|r|\le m,\quad\ell\in\mathbb Z).                    \tag{1}
$$
In particular translates by one cell sum to $n$.

On the line convolve the following $2m+1$ boxes and then a smooth bump,
$$
 n e^{2\pi i a u}\mathbf1_{[-1/(2n),1/(2n)]}(u)
               \quad(-m\le a\le m),\qquad n\psi(nu),
$$
where $\psi$ is nonnegative, even, smooth, supported in $[-1/2,1/2]$ and has integral one. Take the normalised bump of [L19 §2](net-resolvents.md) rescaled to this interval. Periodise the result $g$. Its Fourier coefficients are real and even,
$$
     \widehat g(j)=\widehat\psi(j/n)
                   \prod_{a=-m}^m {\rm sinc}((j-a)/n),\qquad
             {\rm sinc}(x)=\frac{\sin\pi x}{\pi x}.
$$
At $r+\ell n$ with $\ell\ne0$ the factor $a=r$ vanishes. At the wanted $r$ the factors are positive, including the bump transform by positivity of the cosine on its support. Interpolate the real polynomial $p$ of degree at most $m$ with $p(r^2)=1/\widehat g(r)$ for $0\le r\le m$. Set
$$
                         f=p(-\partial_u^2/(4\pi^2))g.
$$
This gives (1) without enlarging the support. For each fixed $m$ the coefficients of $p$ are bounded as $n$ grows, since each specified Fourier value tends to one. Each fixed derivative of $f$ has $L^1$ norm bounded by a computable polynomial in $n$ for fixed $m$. In detail, for derivative order $b$ sum the bounds
$|p_j|(2\pi)^{-2j} n^{b+2j}\|\psi^{(b+2j)}\|_1$ over monomials of $p$. Each box has $L^1$ norm one. The derivative estimates in L19 give suitable fixed constants. Only the bound for **fixed** $m$ will be needed.

## 2. Two choices of propagation direction

Let $H\ge0$ have discrete spectrum of finite multiplicities, with finite heat traces. Write $P$ for momentum commuting with $H$ and $U(u)=e^{2\pi iuP}$. For a chiral stress tensor use $L_j$ with
$$
 [H,L_j]=-jL_j,\qquad [P,L_j]=-\sigma jL_j,\qquad
 L_j^*=L_{-j}\quad\text{on finite grades},\qquad \sigma\in\{1,-1\}.
$$
Take one ray, or the two commuting rays of [L27](net-product.md) or [L31](net-diagonal.md), with $H$ the sum of their zero modes and $P$ their signed sum. These assumptions allow a finite sum of representations. Assume computable grade matrices and self-adjoint local real stress smearings, with the finite grades a core and the same bounded functional calculus available in the common local algebra, as in L19. For the reflected ray the test in chiral coordinates is reflected, which does not change $f$.

Put $A=\sum_j\widehat f(j)L_j$ on finite grades, using the same letter for its closure. By (1),
$$
     \frac1n\sum_{b=0}^{n-1} e^{2\pi i r b/n}
                    U(b/n) A U(b/n)^* = L_{\sigma r}
                         \quad (|r|\le m)                              \tag{2}
$$
on that domain. No large-frequency remainder occurs. The Fourier sign here is for right translation by increasing site number.

For completeness, write $Q_E=\mathbf1_{[0,E]}(H)$. The Virasoro relations give
$\|L_j\xi\|\le C(1+|j|)^2\|(1+H)\xi\|$.
Indeed for $j>0$ the squared norm of $L_{-j}$ on grade $h$ is bounded by the squared norm of $L_j$ there plus $2jh+c(j^3-j)/12$, since $0\le L_0\le H$. By adjunction the latter lowering norm is bounded by the raising norm on grade $h-j$, or is zero for $h<j$. Iteration for at most $1+h/j$ steps gives the bound with a computable $C$ from an upper bound on the central charge. Distinct input grades remain orthogonal for each mode. Hence for integers $a\ge0$
$$
 \|(1+H)^a A\xi\|
   \le C\sum_j |\widehat f(j)|(1+|j|)^{a+2}
                                     \|(1+H)^{a+1}\xi\| .             \tag{3}
$$
This first proves absolute convergence in (2). Grade truncation and closedness extend (3) to the indicated domains. Iterating shows that $A^s Q_E$ is bounded for all integers $s\ge1$. An upper bound is $(1+E)^s$ times the product of the constants in (3) for $0\le a<s$. Use $a+4$ integrations by parts for nonzero frequencies, with the $L^1$ bounds of §1. For fixed $m,s$ the resulting computable bound grows at most polynomially in $n$ and $1+E$.

## 3. Bounded samples and the choice of band

For dyadic $n$ tending to infinity put
$$
             E_n=\lfloor\sqrt n\rfloor,\qquad
             B_n=2^{\lfloor n^{1/4}\rfloor}.
$$
For each trial $m$ use $q=2m+2$ and the self-adjoint local element
$$
                     A^\flat=A(1+(A/B_n)^q)^{-1}.
$$
It has norm at most $B_n$. It is computable on vectors by [L19 §3](net-resolvents.md), either by partial fractions at the non-real roots or by the computable continuous functional calculus of the Cayley transform. For the first method the resolvent bound at $z$ is $1/|\operatorname{Im} z|$. The scalar error estimate gives
$$
      \|(A^\flat-A)Q_{E_n}\|
                   \le B_n^{-q}\|A^{q+1} Q_{E_n}\| .                    \tag{4}
$$
Take the largest admissible $m$ in §1 for which the explicit upper bound on the right is at most $B_n^{-m}$ for **both** rays and all sectors in use. Use rational overestimates, for instance rounding each positive bound in §§1–2 upwards to within a factor two or an additive one. For each fixed $m$ these bounds eventually pass by polynomial growth against $B_n^{m+2}$. Thus $m=m(n)\to\infty$ without any monotonicity requirement. Omit finitely many initial stages with no passing choice. This is a finite test at each size.

Replacing $A$ by $A^\flat$ in (2) makes an error on $Q_{E_n}$ at most $B_n^{-m}$ by (4). A fixed product of $s$ such averages on $Q_{E_n/2}$ can be expanded by replacing factors from the right. Every exact intermediate image has energy at most $E_n$ eventually. The other factors have norms at most $B_n$, and the exact factors on this window have norms $O_s(1+E_n)$ for fixed frequencies. Thus even after multiplying the error by any fixed power of $B_n$ it tends to zero. This also applies to the adjoints and to words involving both signs of propagation.

**Scope.** The alias cancellation takes place before the bounded replacement. The bound is for fixed words on the stated energy window. No uniform bound for all frequencies at once is asserted. The [lattice step](stress-density.md) must still control a second set of offsets and the actual microscopic heat.
