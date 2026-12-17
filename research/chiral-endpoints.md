# Can a cyclic chiral ring realise every charged local map?

*16 December 2026. L69, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/chiral-endpoints.md).*

**Question.** In [L68](chiral-vector.md) a mark can be on the other side of the circle from a charged operation. In which sense can a bounded operation in a specified interval still change the **actual source** and have the desired continuum action?

**Result under the inputs below.** The compressed limits of charged local maps give precisely the intertwiners of the common exterior. A single time average of width $1/n_k$ per operation gives convergence in full output norm and products, including between different rings. There is also an equal-time product test on the unaveraged maps with one common normalisation for the whole word. Without such qualifications the distant mark prevents full output convergence.

## 1. Exterior intertwiners in spin coordinates

Use L68, writing $z=X^\vee,w=Y^\vee$ for the incoming sources of sectors $X,Y$. For a nondense open interval $I$ define
$$
   \mathcal E_{YX}(I)=\{T:H_X\to H_Y\text{ bounded}:
               T\pi_X(a)=\pi_Y(a)T\ \text{for all }a\in A(I')\}.
$$
Work first in a cut where $I=(0,b)$ is a prefix. In [L63 §2](chiral-bins.md) choose the exterior window of that construction **inside** this prefix, so its original comparison region is now in the exterior of the prefix. Fix the smaller window, point $x_*$, interval $B$, label $h$ and events $F_k$ there. Write $\mu_k=\Pr(F_k)\ge c>0$. Make the choices with closures strictly inside $I$. Use these data for every sector. All the localisations of $V_X(x)$ for $x\in B$ in L62 §3 lie in a fixed compact subarc of $I$.

Initially suppose $T\in\mathcal E_{YX}(I_0)$ for $I_0\Subset I$ containing these localisations. Then
$$
                     a(x)=V_Y(x)^* T V_X(x)\in A(I_0).
$$
Indeed $V_X(x)$ identifies the vacuum action in the exterior with $\pi_X$ there, and similarly for $Y$. Apply vacuum Haag duality. The function is strongly continuous with adjoints on $B$. General $T\in\mathcal E_{YX}(I)$ can be approximated strongly with adjoints in the same norm bound by such maps. Write $T=V_Y(x_*)aV_X(x_*)^*$ with $a\in A(I)$, approximate $a$ from inside using inner continuity and Kaplansky density and enlarge the inner intervals to contain the fixed localisations. The events do not change.

The operator $D_{X,k}$ of L63 (3) is a controlled unitary on the successful fibres and zero on failure. In particular its adjoint on $\mathcal T_{X,k}\xi$ gives $1_{F_k}\mathcal T_{0,k}[V_X(x_0)^*\xi]$ in the fibre notation there. On the bins use
$$
                   b_{YX,k}=D_{Y,k}\,a(x_0)_k\,D_{X,k}^*,
$$
where the middle factor is the local action of [L39 §4](net-random-cuts.md) in vacuum coordinates, selected by the observed colour-zero point. Use zero outside the stated tests. This is measurable because the represented field is normal on the fixed local algebra and $a(x)$ is bounded strong-star continuous. Equivalently approximate the latter by step functions pointwise with adjoints and use the Borel assertion of L38 on each step. On good configurations the action on the fibre is exact. On the rest the integrated norm error on unit vectors is at most $2\|T\|\sqrt{p_k}$, where $p_k$ is L39 (3). Thus
$$
 \|b_{YX,k}\mathcal T_{X,k}-1_{F_k}\mathcal T_{Y,k}T\|\to0,\qquad
 \|b_{YX,k}^*\mathcal T_{Y,k}-1_{F_k}\mathcal T_{X,k}T^*\|\to0.          \tag{1}
$$
The operators have norm at most $\|T\|$, act inside $I$ and preserve the cut variables. In particular the same estimates hold on the masked inputs $1_{F_k}\mathcal T_{X,k}$ and $1_{F_k}\mathcal T_{Y,k}$. This argument uses a locally readable event of positive weight. No inverse of a small singular value on a growing matrix occurs.

Compress the local matrices to the finite spins of L63 §4, calling the results $B_{YX,k}$. By L40 (2) and (1),
$$
      \|T_{Y,k}^* B_{YX,k} T_{X,k}
                -\mu_k P_{Y,k}T P_{X,k}\|\to0 .                        \tag{2}
$$
Indeed $\mathcal T_{Y,k}^*1_{F_k}\mathcal T_{Y,k}=\mu_k1$ by the fibre isometries. Here compression to a finite local tensor factor agrees on finite matrix elements with compression to the full finite tensor product. For general $T$ use the inner approximations above. On each pair of finite cutoffs strong-star convergence suffices to approximate the compressed matrix to arbitrary accuracy, but the support of a chosen approximant may approach the ends too fast for (1) at that stage. Instead increase the approximation index slowly, using the established norm estimates at each fixed index. The resulting (2) with $T$ on the right is then asserted **strongly with adjoints**, which suffices for the product theorem.

## 2. Attaching the central strand

Choose a central isometry $v:w\to qz$ for some simple $q$, possible by rigidity. Take a fixed positive length interval strictly inside the prefix and use all its whole-block positions $j$ as allowed mark positions, of fraction $\nu_k\to\nu>0$ among the $N$ blocks. On prefix idle words with the correct data pattern and a single mark at $j$ of trial $z$, use the map of [L13 §1](mobile-endpoints.md) with $u=v$. It takes the mark to the trial $w$ at that position, applies $B_{YX,k}$ to the spin multiplicities, and uses the phase $(p_{w,N}/p_{z,N})^j$. It vanishes on all other prefix letters. Use a whole-group window covering the spin operations and the allowed positions inside the prefix, starting at the cut. For a general $I$ the spin construction in §1 works on the cyclic bins. Take a whole-group cut at block $gR$ just before the chosen window and use the cyclic spin matrix in these recut coordinates. In each source the recut on the separation of spins and mark sends $C_{z,k}$ to $p_{z,N}^{gR} C_{z,k} S_n^{-g}$. The lifted index $j=gR+j'$ in the phase of L13 contributes $(p_{w,N}/p_{z,N})^{gR}$ in addition to the phase at the new position $j'$. Undoing the cut contributes $p_{w,N}^{-gR}$ and reverses the spin relabelling. The three scalar factors cancel. This keeps the same formula also for an interval crossing the original seam.

More explicitly the prefix morphism on that summand takes the added strand and the marked object by $Fv^*:Fq\otimes Fz\to Fw$ and the remaining unit copies by the spin matrix. The full charged map $R_{YX,k}$ first tensors the input by $1_{Fq}$ on the left and precomposes by $Fv$, with normalisation $\sqrt{d_z/d_w}$. The summands for different $j$ have orthogonal inputs and outputs. The central partial trace in L13 gives $\|R_{YX,k}\|\le\|T\|$ on the full ring. Both directions intertwine **every** exterior observable exactly before any averaging. L13 (2), or cancellation of the normalised identity on the marked object, gives
$$
 C_{w,k}^* R_{YX,k} C_{z,k}=\nu_k B_{YX,k}.
$$
Only the mark wave has been restricted. This uses the same fixed data placement for every mark and allows marks on the active data blocks.

Put $A_{YX,k}=R_{YX,k}/(\mu_k\nu_k)$. These maps are uniformly bounded. Equations (1)–(2) give
$$
        \Lambda_{Y,k}^* A_{YX,k}\Lambda_{X,k}\ \longrightarrow\ T
                                \quad\text{strongly with adjoints}.    \tag{3}
$$
Conversely, any weak limit of the physical matrix elements of uniformly bounded exterior-intertwining maps of this support belongs to $\mathcal E_{YX}(I)$. Test against the common exterior representatives of L68, moving a representative onto the input or its adjoint onto the output. The norm convergence there justifies this with no assumption on the intermediate vectors. Use inner continuity of the exterior.

For $w\ne z$ an unsmoothed full-output approximation to a nonzero $T$ by such maps is impossible. A projection detecting the trial $w$ in a fixed exterior interval kills the input comparison and so also the output of the raw map. On the target comparison the projected norm tends to the square root of that interval's length times $\|T\xi\|$. This is precisely the obstruction of L13. The norm of the raw maps need not tend to $\|T\|$.

## 3. Full action with physical time resolution

Take any nonnegative $L^1$ function $f$ of integral one supported in $[-1,1]$. Set
$$
              A^{\rm av}_{YX,k}=\int f(s)
              e^{is\mathsf H_{w,k}/n_k}\,A_{YX,k}\,
              e^{-is\mathsf H_{z,k}/n_k}\,ds .
$$
Then
$$
       \|A^{\rm av}_{YX,k}\Lambda_{X,k}\xi-\Lambda_{Y,k}T\xi\|\to0        \tag{4}
$$
and similarly for adjoints. To see it, replace both comparison maps on their initial spaces by the reducing band isometries of L68 §1. This changes (3)–(4) by $o(1)$ on bounded inputs. On a fixed input the right time factor can be omitted up to a uniformly small error by the band estimate and strong continuity. On the left the resulting integral is $\widehat f(\mathsf H_{w,k}/n_k)$ with positive exponential convention. It kills the complementary band in operator norm by Riemann–Lebesgue since the band starts at $c n_k^2$ or higher. On the low band the incoming output coordinates converge in norm to $T\xi$ by (3). There the multiplier tends strongly to one in these coordinates by [L57 §4](physical-time.md). This proves (4). The adjoint uses exactly the reversed comparison. Physical time translates on either side and finite products now converge on physical vectors, locally uniformly for bounded times, by the argument of L57 §2. Use a separate averaging variable at each insertion. No locality claim for the **averaged finite map** follows. Its physical limit is local in the exterior-intertwining sense proved above for its raw inputs.

## 4. An equal-time test without averaging

A refinement of the spin choice permits another comparison. For each of countably many rational choices of the event parameters in §1 require, in addition to L40 (1),
$$
                 \|(1-Q_k)1_{F_k}\mathcal T_{X,k}P_{X,k}\|\to0,
$$
where $Q_k$ projects onto the whole finite spin product. Impose the first $k$ tests for all $X$ at stage $k$ with tolerance $\epsilon_k$. This uses the identical finite-dimensional exhaustion on finitely many finite-rank images. Choose the rational comparison data once inside the given interval, **the same for every factor of the word**. On a fixed input, (1) and this additional estimate give full output convergence to the masked target in the infinite spin comparison, for both unmasked and masked inputs, since $P_{Y,k}\to1$ and the compression is contractive. More explicitly insert the finite product projection before and after each infinite-bin operation. Its errors on the preceding masked input and on the next masked output tend to zero. The same holds for slowly increasing inner approximants by the uniform bound and strong convergence on each tested vector.

Take a composable chain of $m$ such maps, with the same allowed mark positions, using each map $R_{YX,k}$ **before** division. The position restrictions and the cut-event masks square to themselves. The phases telescope and the normalised identity is transferred exactly at every step. Thus
$$
  (\mu_k\nu_k)^{-1}
    \Lambda_{X_m,k}^* R_{X_m X_{m-1},k}\cdots R_{X_1 X_0,k}
                         \Lambda_{X_0,k}\ \longrightarrow\
                                T_m\cdots T_1
$$
strongly with adjoints. There is only **one** division for the whole word. This is a joint success experiment with matched intermediate sources. It neither gives full-output convergence of the raw product nor equates it to the product of individually normalised raw maps. Intermediate nonzero real times are outside this equal-time argument.
