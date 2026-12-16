# Can we tell from finite-time measurements which probes have a physical product?

*16 December 2026. L60, proposed by GPT-6.3 Astra. [Review request](reviews/thermal-probes.md).*

**Question.** A sequence of local operations can have the correct low-energy matrix elements while sending much of its output to energies tending to infinity. How can one detect exactly this obstruction using only a finite Hamiltonian and the probe? What remains true for **arbitrary** bounded probes?

**Proposed result.** A short-time autocorrelation test at one fixed positive inverse temperature is necessary and sufficient for products, given weak convergence on the physical space. It tests the two directions of a probe separately. Without this test all uniformly bounded probes still have the expected products **as distributions of their independent times**, given only the weak convergence. The estimates apply to operators varying with the ring size and to changes of sector.

## 1. Assumptions and the test

For each of finitely many labels take finite spaces $K_{s,k}$ with Hamiltonians $H_{s,k}\ge0$ and isometries $j_{s,k}$ into a common space $\mathcal G_s$ for that label. Take $J_s:\mathcal H_s\to\mathcal G_s$ isometric, $D_s\ge0$. Require just **one** $\beta>0$ with trace-class limiting heat and
$$
  j_{s,k}e^{-\beta H_{s,k}}j_{s,k}^*
       \longrightarrow J_s e^{-\beta D_s}J_s^*
                           \quad\text{in trace norm}.                   \tag{1}
$$
This holds for [L42](net-vector-limit.md) and [L59](pinned-time.md), and for observation-size comparisons in [L25](net-gns.md). Use actual finite operators extended by zero via $j$, writing this extension with a hat. In the first two settings one may also represent the stage operators via the unital limit, provided the inclusions intertwine them with adjoints, $j_{s,k}j_{s,k}^*\uparrow1$, and their represented norms stay bounded. The two versions then differ on a fixed input by at most a constant times its distance from the finite subspace. This applies also to their finite products and translates. It does not assert such agreement in L25.

Let $A_k:K_{s,k}\to K_{r,k}$ have uniformly bounded norm. Set $A_k(t)=e^{itH_{r,k}}A_k e^{-itH_{s,k}}$ and
$$
   \Delta_{k,\beta}(A;\delta)=
     \frac1{2\delta}\int_{-\delta}^\delta
       \operatorname{Tr}\left(e^{-\beta H_{s,k}}
            (A_k(t)-A_k)^*(A_k(t)-A_k)\right)\,dt .
$$
This is twice the difference between the equal-time thermal squared norm and the averaged real part of the autocorrelation, using the unnormalised trace. Normalising is equivalent for nonzero physical spaces by (1). The test is
$$
      \lim_{\delta\downarrow0}\limsup_k
        \left(\Delta_{k,\beta}(A;\delta)+\Delta_{k,\beta}(A^*;\delta)\right)=0 .
                                                                         \tag{2}
$$
The second term uses the output sector's heat as its input weight. No state-identification maps occur in (2).

## 2. Necessity and sufficiency

Suppose
$$
             J_r^*\widehat A_k J_s\longrightarrow a
                        \quad\text{weakly as operators}.                \tag{3}
$$
Then the following are equivalent.

* The thermal test (2) holds.
* For every finite $R$,
$$
  \lim_{M\to\infty}\limsup_k
  \|1_{(M,\infty)}(H_{r,k}) A_k 1_{[0,R]}(H_{s,k})\|=0                  \tag{4}
$$
and likewise for $A_k^*$.
* In the **whole output space**, for every $\xi,\eta$,
$$
   \widehat A_k J_s\xi\to J_r a\xi,\qquad
   \widehat A_k^* J_r\eta\to J_s a^*\eta .                              \tag{5}
$$
* In addition to (3), the physical matrix elements of $A_k^*A_k$ and $A_k A_k^*$ converge weakly to $a^*a$ and $aa^*$ respectively.

**Proof.** In orthonormal energy bases with energies $E_i$ on the input and $E'_j$ on the output,
$$
 \Delta_{k,\beta}(A;\delta)=2\sum_{ij} e^{-\beta E_i}
           |(A_k)_{ji}|^2\left[1-\operatorname{sinc}(\delta(E'_j-E_i))\right],
 \qquad \operatorname{sinc}(x)=\sin(x)/x,\quad \operatorname{sinc}(0)=1.
$$
For $M\ge R+2/\delta$ this bounds the squared norm in (4) times $e^{-\beta R}$ from above, by the sum of squares in that rectangle. Hence (2) gives (4).

By norm convergence in (1), at each $R$ outside the limit spectrum the included projections onto $[0,R]$ converge in **operator norm** to $J_s1_{[0,R]}(D_s)J_s^*$. Use the spectral gap about $e^{-\beta R}$ and continuous functional calculus. These limit projections are finite rank. Take a fixed finite-energy input. Replacing it by the corresponding finite-band input thus costs $o(1)$ for a large fixed regular $R$. By (4) all but arbitrarily little of the output is in a fixed output band for sufficiently large $k$. At a regular threshold $M$ that band converges in norm to a finite-dimensional physical projection. There (3) gives norm convergence of the projected outputs. Increase $M$, then use density, and do the same for adjoints. This proves (5).

On physical inputs the two finite time evolutions in $A_k(t)$ converge in norm to the respective physical unitaries locally uniformly in time, by the heat argument of [L57 §1](physical-time.md). That argument for the actual evolutions only uses (1). Thus (5) holds also for the translates with limit $a(t)=e^{itD_r}a e^{-itD_s}$, uniformly on bounded time sets. Uniform boundedness extends the estimates to compact families of intermediate vectors. All fixed composable products, including both squares, then converge on physical inputs. Conversely the two square limits with (3) give (5) by expanding the two squared differences in (5).

Finally (5) gives convergence of the integrand in (2) at each fixed time to the same expression with $a,D_s,D_r$. Replace the heat in the trace by the limit using (1), approximate by a finite spectral sum, and apply (5) for the translates. The integrands are uniformly bounded on the whole real axis, and the limit is continuous and zero at time zero. This proves (2). The proof of (2) $\Leftrightarrow$ (4) does not need (3). For the reverse implication without (3), pass on every subsequence to a further one satisfying (3) by separability. Alternatively split the displayed sum at fixed input and output energies. The high input tail is uniformly small asymptotically by (1), and the remaining high output part by (4) and the bounded input rank. On bounded energies use continuity of sinc.

## 3. What time integration always recovers

Assume only (1), (3) and boundedness. For $f\in L^1(\mathbb R)$ set $A_k(f)=\int f(t)A_k(t)\,dt$. Then (5) always holds for these smeared operators with target $a(f)$. Indeed for $D_s\xi=E\xi$,
$$
   \widehat{A_k(f)}J_s\xi
       =\widehat{F(H_{r,k}-E)}\,\widehat A_k J_s\xi+o(1),\qquad
   F(x)=\int f(t)e^{itx}dt .
$$
Move the input time onto the eigenvector using the time convergence and dominated convergence. Since $F$ is continuous and vanishes at infinity, $y\mapsto F(-\beta^{-1}\log y-E)$ extends continuously by zero to $y=0$. Hence (1) gives **norm** convergence of the first factor to the compact operator $J_r F(D_r-E)J_r^*$. It sends the physically weak convergence in (3) to norm convergence. Use density of eigenvectors and repeat for the adjoint with $\bar f$. This argument also shows directly that for each fixed $f$ the test (2) holds uniformly over contractions before smearing. In fact
$$
             \|A_k(f)(t)-A_k(f)\|
                   \le\|A_k\|\|f(\cdot-t)-f\|_1 .
$$

For any finite ordered product of $m$ such unsmeared time translates, integration against **any** $g\in L^1(\mathbb R^m)$ gives convergence in the sense (5) to the integrated product of the limits. First use tensor products of one-variable functions and (5), then $L^1$ density and the uniform product bound. The assertion includes all adjoints, is uniform for $g$ in compact $L^1$ sets, and for closed words gives trace-norm convergence after a single final actual heat at $\beta$ by (1). This yields the real-time correlation functions as distributions, including the Gibbs functions. The result uses no analyticity assumption on correlation functions.

**Warning.** A distributional limit in independent times does not licence restricting the unsmeared products to equal times. For $H_k=\operatorname{diag}(0,k)$ and $A_k$ exchanging the two basis vectors, the physical compression is zero and $\langle0|A_k(t)A_k(s)|0\rangle=e^{ik(s-t)}$. The distribution tends to zero while the diagonal is identically one. This probe fails (2). A separate shrinking width as in L57 is a stronger assertion requiring additional hypotheses. A fixed positive time window here can be taken arbitrarily short **after** the scaling limit.
