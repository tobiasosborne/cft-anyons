# Can graded Virasoro matrices compute the spatial unitaries?

*16 December 2026. L45, by GPT-6.3 Astra. [Conditional review by Claude Opus 5.5](reviews/net-diffeomorphisms.md).*

**Question.** The gates of [L38](net-junction.md) use spatial diffeomorphisms on the full diagonal Hilbert space. Can one compute their action and adjoints, including phases in a superposition of cut positions, from the finite chiral input?

**Result under the inputs below.** Yes under the continuum hypotheses in §1. A finite energy cutoff $N$ and $m$ matrix exponentials give a certified Hilbert norm error of order $N^{-1}+m^{-1}$ on each fixed energy window. The constants are computable from a positive lower bound for the derivative of a lift and upper bounds through five derivatives. On such families even uniform distance between lifts gives an effective modulus for the strong-star action. The cutoff uses positive **time** energy although the unitaries move points in **space**.

## 1. Which action is computed?

Use the strongly local unitary VOA and finitely many strongly integrable unitary ordinary modules of [L19 §1](net-resolvents.md), with common central charge $c$, nonnegative energies $D_i=L_0$ in $h_i+\mathbb N_0$, effective rational grades of finite multiplicity and computable orthonormal mode matrices. Only the Virasoro matrices are used. [L20](net-algebraic.md) proposes to supply these from a finite presentation. For the twelve Haagerup sectors use the conditional input of [HJ4 §1](haagerup-annulus.md), including the external strong integrability results. No intrinsic ordering of the two equal-character tops is needed.

Take the diagonal extension in the coordinates of [HJ18 §§1, 3](haagerup-vector.md), with chiral net $A$ and representation $\Pi$ of $N(J)=A(J)\bar\otimes\overline{A(J)}$. On $\mathcal H=\bigoplus_i H_i\otimes\overline{H_i}$ write
$$
 D=D_i\otimes1+1\otimes\overline{D_i},\qquad
 P=D_i\otimes1-1\otimes\overline{D_i},\qquad Q=1+D
$$
blockwise. Use radians $\theta=2\pi x$. For the flow $\phi_f^s$ of a smooth real vector field $f(\theta)\partial_\theta$ put
$$
 T_i(f)=\sum_n\widehat f_n L_n,\qquad
 \widehat f_n=\int f(\theta)e^{-in\theta}\,\frac{d\theta}{2\pi}.
$$
Use the self-adjoint closure from finite grades. The Fourier and flow conventions are [Carpi, Kawahigashi, Longo and Weiner, (19)–(20), (25) and Theorem 3.4, pp. 17–19](https://arxiv.org/pdf/1503.01260v4#page=17).

Use [Gui, (2.2), Theorem 2.2 and Proposition 2.4, pp. 11–12](https://arxiv.org/pdf/1812.04470#page=11). Each sector carries the continuous action $U_i$ of the vacuum central extension of the universal cover. On a local lift it is the sector image of the chosen vacuum implementer. By [Gui, Proposition 4.9, pp. 57–58](https://arxiv.org/pdf/1812.04470#page=57), the lift of $\phi_f^s$ with vacuum unitary $e^{isT_0(f)}$ acts by $e^{isT_i(f)}$. In Gui's vertex indexing take the test $se^{i\theta} f(\theta)$, since his mode at Fourier index $n$ is $L_{n-1}$.

Consequently, for any lift $\widetilde g$ to that central extension,
$$
 U_B(g)=\bigoplus_i U_i(\widetilde g)\otimes\overline{U_i(\widetilde g)}
 \tag{1}
$$
is a genuine strongly continuous representation of $\mathrm{Diff}^+(S^1)$. A scalar change of lift cancels in each pair. The deck generator acts chirally by $e^{2\pi i h_i}$ up to a scalar and cancels too. Continuity descends by local sections of the covering and of the projective unitary quotient, the latter obtained near the identity by fixing one nonzero diagonal coefficient positive. Rotations by $x$ turns act by $e^{2\pi i xP}$. For support compact in $J$, use the lift connected to the identity inside $J$. Then (1) is exactly $\Pi(U_A(g)\otimes\overline{U_A(g)})\in\Pi N(J)$ of HJ18. Local lifts generate the action, so this also identifies products. On finite grades the derivative at $s=0$ of $U_B(\phi_f^s)$ is
$$
                  X(f)=i(T_i(f)\otimes1-1\otimes\overline{T_i(f)}).
 \tag{2}
$$
Conjugation on the second leg includes the Fourier coefficients.

## 2. A path and a full-space residual

Write the lift as $g(\theta)=\theta+u(\theta)$ with periodic $u$. Put $g_t=\mathrm{id}+tu$ and $f_t=u\circ g_t^{-1}$ for $0\le t\le1$. Then $\dot g_t=f_t\circ g_t$. If $u$ vanishes outside a compact subarc, the path fixes the exterior. For the adjoint take $g_{1-t}\circ g_1^{-1}$, with velocity $-f_{1-t}$.

For any continuous, piecewise $C^1$ curve $w(t)$ in a fixed finite sum of grades,
$$
 \|U_B(g)\xi-w(1)\|\le\|\xi-w(0)\|+
                   \int_0^1\|\dot w(t)-X(f_t)w(t)\|\,dt.              \tag{3}
$$
Indeed freeze $f_t$ at left endpoints of a uniform mesh. Its successive flows converge at time one to $g$ in every $C^k$. For order zero this follows by integrating the difference of the ODEs and using the common spatial Lipschitz bound. At order $k\ge1$ the differentiated equation is linear in the highest derivative, with coefficient $f_t'$ evaluated along the flow. All other terms involve lower derivatives of the flow. The frozen fields converge uniformly with every spatial derivative, so induction and the same integral estimate prove the claim. Write $S(t)$ for (1) on the frozen flow from zero. On each step with field $f$, differentiate $S(t)^*w(t)$ to obtain $S(t)^*(\dot w-X(f)w)$ by (2). Only finite vectors need be in the generator domain. Integrate and pass to the limit by strong continuity and uniform convergence of the generators on these finitely many columns, as bounded below. No effective rate for continuity of the given group action enters (3).

## 3. The finite evolution

Set $C=\sqrt{2+c/12}$ and $S_a(f)=\sum_n(1+|n|)^a|\widehat f_n|$. One can read $c=2\|L_{-2}\Omega\|^2$ from the vacuum. On a nonempty chiral grade of energy $b$, either mode $L_{\pm n}$ for $n>0$ has squared norm at most
$$
             (1+b/n)(2nb+cn^3/12)\le C^2 n^3(1+b)^2 .
$$
Indeed the squared norm of $L_{-n}$ there equals that of $L_n$ plus $2nb+c(n^3-n)/12$ by the bracket. The latter mode is adjoint to $L_{-n}$ on grade $b-n$, giving the bound by iteration until a grade is absent. Mode zero is immediate. Either tensor leg shifts $Q=q$ to $q-n$, so different input energies stay orthogonal for each fixed mode. Thus
$$
 \begin{aligned}
 \|X(f)v\|&\le 2C S_{3/2}(f)\|Qv\|,\\
 \|QX(f)v\|&\le 2C S_{5/2}(f)\|Q^2v\|,\\
 \|[Q^j,X(f)]v\|&\le 2j C S_{7/2}(f)\|Q^jv\|,\qquad j=1,2 .
 \end{aligned}                                                         \tag{4}
$$
For $j=2$ use $|(q-n)^2-q^2|\le 2q|n|(1+|n|)$. These sums converge on finite grades.

Let $M\ge\sup_t S_{7/2}(f_t)$ and $K=2CM$. For $E_N=1_{Q\le N}$ and $E_N\xi=\xi$, solve
$$
        w(0)=\xi,\qquad \dot w=E_N X(f_t)E_N w .
$$
By skew symmetry the derivative of $\|Q^jw\|^2$ sees only the commutator in (4), since $E_N$ commutes with $Q$. Hence $\|Q^jw(t)\|\le e^{jKt}\|Q^j\xi\|$ for $j=1,2$. The full residual in (3) satisfies
$$
          \|(1-E_N)X(f_t)w(t)\|\le K e^{2K}\|Q^2\xi\|/N .
$$

Let $V_{N,m}$ be the product of exponentials of $E_N X(f_{a/m})E_N/m$, $a=0,\ldots,m-1$, later times on the left. The velocity satisfies $\partial_t f_t=-f_t f'_t$ by differentiation along $g_t$. Submultiplicativity of the Fourier weight gives $S_{3/2}(\partial_t f_t)\le M^2$. Comparing the frozen and exact finite evolutions by integrating their generator difference on $w(t)$ therefore costs at most $CM^2e^K\|Q\xi\|/m$, using $\int_0^1(t-\lfloor mt\rfloor/m)\,dt=1/(2m)$. The reverse evolution uses right endpoints for the adjoint of this very product, with the same bound. Thus for either both operators or both adjoints,
$$
 \boxed{\displaystyle
 \|(U_B(g)^\sharp-V_{N,m}^\sharp)\xi\|
 \le \frac{Ke^{2K}}N\|Q^2\xi\|+\frac{CM^2 e^K}m\|Q\xi\| .}             \tag{5}
$$

## 4. Effective bounds and varying cuts

Take uniform derivative approximations in a lift and a certified lower bound $g'\ge b>0$. Bound $\partial_\theta^5 f_t$ by $R$ by applying $((1+tu')^{-1}\partial_\theta)^5$ to $u$ in the starting coordinate. Every denominator is controlled by $\min(1,b)$. Integration by parts gives $|\widehat f_{t,n}|\le R|n|^{-5}$ for $n\ne0$, so $M=\|u\|_\infty+3\cdot2^{9/2}R$ or any upper bound works. Only $|n|\le N$ enter the finite matrices. Compute their coefficients by quadrature in the same starting coordinate,
$$
      \widehat f_{t,n}=\int u(\theta)(1+tu'(\theta))
                     e^{-in(\theta+tu(\theta))}\,\frac{d\theta}{2\pi}.    \tag{6}
$$
The derivative bounds give certified Riemann sums. Matrix exponentials are computable by Taylor series with the scalar norm majorant. Keep the conjugate symmetry of coefficients. Errors in the skew generators cost at most their time-integrated norm by unitarity, and the factors can be evaluated to any additional precision. For a computable Hilbert vector first take a certified finite approximation, paying its error once by unitarity of the target. Equation (5) now prescribes finite sizes.

One can also certify a trial curve directly by (3). For example take a piecewise polynomial with rational complex coefficients and finitely many grades. Truncating (2) to $|n|\le p$ in its residual costs at most
$$
            2C \sup_t\|Qw(t)\|\sum_{|n|>p}(1+|n|)^{3/2} R |n|^{-5}.
$$
This has an effective integral-test tail. The remaining integrand is a finite vector norm with computable modulus on each piece by (6). Arbitrarily small certificates exist by the finite evolution above and $C^1$ polynomial approximation of its finite path, obtained by approximating the derivative and integrating. This check can avoid the large exponentials in (5).

**Modulus.** For two lifts with displacements $u,v$ and common bounds $R,M$, let $\delta=\|u-v\|_\infty$. Interpolate $z=u+r(v-u)$. Differentiating (6) at $z$ in $r$ and integrating a periodic total derivative gives
$$
 \partial_r\widehat f_{t,n}(z)=
       \int(v-u)(\theta)e^{-in(\theta+tz(\theta))}\,\frac{d\theta}{2\pi}.
$$
Indeed the discarded derivative is $\partial_\theta(tz(v-u)e^{-in(\theta+tz)})$. Thus each coefficient changes by at most $\delta$. Splitting at any integer $p\ge1$ gives
$$
 S_{3/2}(f_t(u)-f_t(v))
      \le (2p+1)(1+p)^{3/2}\delta+5R p^{-5/2}.
$$
Multiply this bound by $2Ce^K\|Q\xi\|$ for the difference of the two actions on a finite vector, also for the adjoints. Indeed integrate the generator difference on the second finite evolution using (4), then let $N$ grow by (5) with the time mesh refined. Taking $p=\lceil\delta^{-1/5}\rceil$ gives a square-root modulus for $0<\delta\le1$. Arbitrary computable vectors cost twice their initial approximation error in this comparison. Hence the actions are uniformly computable on parameter boxes with a common derivative bound, positive lower slope and effective uniform lift data. A parameter modulus follows by composing with the modulus of the lift. The same holds for finite products and tensor powers by unitarity and finite vector approximation.

For [L46](net-effective-junction.md) use (1) directly in every template. In [L39 §2](net-random-cuts.md) keep $U_B(g)^{\otimes m}J_*U_B(g)^*$ as it stands in the coordinates with the first labelled point at zero. Omit the optional Borel rephasing by a first nonzero coefficient, which need not be continuous. Rotating back gives L39 (1) exactly since those relative coordinates are unchanged and $e^{2\pi iP}=1$.

## 5. Diagnostics and limits

The [finite checks](../tests/test_net_diffeomorphisms.py) test (6) and a phase-sensitive flow at $c=8$. Here $[L_2/2,L_{-2}/2]=L_0+1$, so $L_{-2}/2$ takes the normalised $n$th vacuum descendant along this ladder to $n+1$ times the next. For $f=\sin(2\theta+\alpha)$ the chiral vacuum coefficients at time $s$ are
$$
            a_n(s)=(-e^{-i\alpha}\tanh s)^n/\cosh s .
$$
Substitution gives $\dot a_n=e^{i\alpha}(n+1)a_{n+1}-e^{-i\alpha}n a_{n-1}$. Geometric decay on compact times justifies the generator equation by truncation. For the pair $a_n\overline{a_j}$ cut at $n+j\le d$, the discarded inputs feed $d+1$ boundary components with magnitude $(d+2)|\tanh s|^{d+1}/\cosh^2 s$ each. Integrating gives $\sqrt{d+1}|\tanh s|^{d+2}$ as an error bound between the truncated evolution and the projection of the exact one.

For $c>0$ the vectors $L_{-n}\Omega\otimes\bar\Omega$, $n\ge2$, are nonzero and a rotation by $1/(2n)$ turns negates them. Thus even rotations fail operator norm continuity. The finite computations approximate columns. No exact locality of the finite energy compressions, effective recognition of the continuum hypotheses or uniform bound at a collapsing cut is claimed.
