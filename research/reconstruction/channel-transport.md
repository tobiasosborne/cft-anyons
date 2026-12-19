# How much low-energy current must use the fusion channels?

*19 December 2026. PR72, by GPT-6.3 Astra. [Review](../reviews/reconstruction/channel-transport.md).*

A winding of the orientation phases costs at most a constant times the mean exchange in [PR61](interaction-seed.md). Some of that cost can come from high energies. We vary the phases of the individual exchange terms independently, then correct the winding vector by the high-energy part of the uniform current. This bounds the second unit energy by the current response **remaining at bounded scaled energies**. A separate estimate limits how much of that response can come from specified channels.

For the Haagerup trial (PR61 §5), the only hop that preserves both ordered simple labels and acts as a scalar on their fusion space is one particular component of the second exchange. Its entire response has a small explicit upper bound. Deleting that component gives a second fixed interaction. With a positive scaled unit gap, this variant necessarily has low-energy current from changes of simple labels or a traceless matrix acting on their fusion. These are assertions about the microscopic current on the unit ring. The gap hypothesis for a positive lower bound remains open.

## 1. Independent phases on the bonds

**Inputs.** Use the two orientations of [PR61 §1](interaction-seed.md#1-choosing-the-two-orientations) with $u=V\oplus\bar V$, $q=\tfrac12(1_V\oplus(-1_{\bar V}))$, the symmetric standard cup $R$, and $Y=u^2$ generating. Use $M=2N$ fine strands, $N$ large even, all punctures with their actual bends. For a finite list of positive $D_a\in\operatorname{End}(V^2)$ put
$$
     X_a=S^{-1}(D_a\text{ on }++),\qquad
     J_a=X_a+X_a^*,\quad J=\sum_a J_a,\qquad T=J-q\otimes q .        \tag{1}
$$
In the turn, extend by zero on the other orientations. By PR61.1 step 2, $X_a$ sends $-+$ to $+-$, and $S(X_a^*)$ is $D_a^\vee$ on $--$. The direct heat generator is $L=\sum_i T_i$, where $i$ denotes the link $i,i+1$. For independent real angles $\theta_{ia}$ replace $J_{a,i}$ by
$$
                 e^{i\theta_{ia}} X_{a,i}+e^{-i\theta_{ia}}X_{a,i}^*
$$
in $L(\theta)$. Write $F_z(\theta)=\operatorname{Tr}_z e^{\beta L(\theta)}$ at arbitrary microscopic inverse temperature $\beta>0$. Use [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace), the positive unit rows and both alternating layers of [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Let $\Lambda=\max\operatorname{spec} L$ and $D_N=N(\Lambda-L)$, with $\Lambda$ attained in the unit copy.

**Output PR72.1.** At every such size,
$$
 F_1(\theta)\le F_1(0),\qquad
 \sum_z d_z F_z(\theta)\le\sum_z d_z F_z(0),\qquad
                  N(\Lambda-L(\theta))\ge0 .                         \tag{2}
$$
The list $D_a$ need not be orthogonal or commuting.

**⟨1⟩1.** For time step $h=\beta/l$, each turned deformed gate has form $H^{1/2} U H^{1/2}$ with $\|U\|\le1$, where $H=S(1+hT)\ge0$.

**Proof.** By PR61.1 step 3 the undeformed $H$ is the sum of $RR^*$, $hvv^*$ for $v=(1\otimes q)R$, and the positive pieces $h D_a,h D_a^\vee$ on their respective blocks. Deformation multiplies these pieces separately by phases. If $H=\sum H_b$, define the column with components $H_b^{1/2} H^{-1/2}$ using the inverse on the support. Its adjoint square is the support projection. Compress the diagonal phase matrix by that column for $U$ and multiply on both sides by $H^{1/2}$.

**⟨1⟩2.** In each turned puncture the modulus of the checkerboard trace is at most the undeformed trace.

> **⟨2⟩1.** Each turned column is $A^{1/2} U_i A^{1/2}$ or $B^{1/2} U_i B^{1/2}$ on the two alternate parities, with $A,B$ the undeformed positive layers and $U_i$ contractions.
>
> **Proof.** Use PR10 T-A step 2. At fixed parity the single-gate factors are on disjoint pairs, with a common recut. Apply step 1 on every pair and use the star action of [A1–A2](../annulus-lattice.md) on that recut.
>
> **⟨2⟩QED.** By cyclicity the trace is of $2N$ contractions alternating with $2N$ factors $A^{1/2}B^{1/2}$ and $B^{1/2}A^{1/2}$ in turn. Use the trace Hölder inequality of [PR61 §3 step 3](interaction-seed.md#3-gaussian-bound-for-the-conserved-charge) with operator norm on contractions and Schatten exponent $2N$ on the other factors. The product bound is $\operatorname{Tr}(A^{1/2} B A^{1/2})^N$, exactly the undeformed trace.

**⟨1⟩QED.** The positive inverse unit row and the turned unit trace give the first and second inequalities of (2) by step 2 and the fixed-size Trotter limit of T-A step 1. The scalar normalisation of the second comparison is the same on both sides. Take logs of the second inequality, divide by $\beta$ and send $\beta$ to infinity at fixed size to obtain the third.

## 2. Current in a selected list

**Inputs.** Keep §1 on the unit ring and suppose its ground $\Omega$ is simple. Write $\omega$ for its state. Let $U$ be the one-strand shift there. It preserves the ground line by uniformity, and $Q=\sum_i q_i$ kills it by [PR61 §3 (5)](interaction-seed.md#3-gaussian-bound-for-the-conserved-charge). Indeed (1) gives conservation, $T=T^\vee$, $S(T)\ge vv^*$ and $S(T)R=0$ by the same calculation as PR61.1. Let $R_N$ be the inverse of $D_N$ on the complement of the ground, zero on the ground.

For any sublist $E$ put
$$
    j_{E,i}=i_{\mathbb C}\sum_{a\in E}(X_{a,i}-X_{a,i}^*),\qquad
    j_E(m)=\sum_{i=0}^{M-1} e^{2\pi i_{\mathbb C} mi/M} j_{E,i},
       \qquad w_E=\omega\left(\sum_{a\in E} J_{a,0}\right),
$$
where $i_{\mathbb C}=\sqrt{-1}$. Omit $E$ for the complete list. For a Borel subset $I$ of positive energies put
$$
     \eta_{E,m,N}(I)=\tfrac12\sum_{\pm}
        \|1_I(D_N) R_N^{1/2} j_E(\pm m)\Omega\|^2 .                 \tag{3}
$$
These are inverse-energy weights with the current summed over the fine strands. Write $\eta_{E,m,N}$ without argument for the measure, and $\|\eta_{E,m,N}\|$ for its total mass.

**Output PR72.2.** For every $m$ and $E$ one has
$$
         \|\eta_{E,m,N}\|\le w_E,\qquad
                 \|\eta_{m,N}\|=w\quad(m\not\equiv0\bmod M).        \tag{4}
$$
Moreover on any sequence with a uniform positive scaled unit gap, pass to simultaneous weak limits of these measures on $[g,\infty]$ with $g>0$ the lower gap bound. For each fixed $E$ the mass at infinity is **independent of the fixed integer $m$**, including zero.

**⟨1⟩1.** For any real array $a_i$, $Y_E=\sum_i a_i j_{E,i}$ satisfies
$$
          \omega(Y_E)=0,\qquad
           \|R_N^{1/2}Y_E\Omega\|^2\le
                               \frac{w_E}{2N}\sum_i a_i^2 .
$$

**Proof.** In (2) take $\theta_{ib}=s a_i$ for $b\in E$ and zero otherwise. The derivative of the positive scaled operator at zero is $-N Y_E$ and the second derivative has ground expectation $N w_E\sum_i a_i^2$ by translation. The first expectation vanishes by both signs of $s$. Test on $\Omega+sN R_NY_E\Omega$ through order two at fixed size and divide by $N^2$.

**⟨1⟩2.** For the full list and $\sum a_i=0$ the second inequality of step 1 is an equality.

**Proof.** Choose periodic real $b_i$ with $a_i=b_i-b_{i+1}$. The change of phases is conjugation by $\exp(i_{\mathbb C} s\sum_i b_i q_i)$ since every $X_a$ raises the left charge by one and lowers the right by one. This includes the wrap by the recut. Differentiate the conjugated exact ground equation at zero. The orthogonal part of its derivative vector is $N R_N Y_E\Omega$, and the parallel part can be set to zero by a phase. This gives zero second-order cost in step 1 since terms involving the second derivative of the vector pair against $D_N\Omega=0$.

**⟨1⟩3.** Equation (4) holds.

**Proof.** Apply steps 1–2 to the cosine and sine arrays. Their sums of squares add to $M=2N$. Summing their two squared norms equals the average over the complex modes of the two signs.

**⟨1⟩4.** On an extraction as in the output let $c_m$ be the mass at infinity for one fixed $E$. The Fourier distribution with coefficients $c_m$ is supported at zero.

**Proof.** Use the integrated commutator argument of [PR63 §3 steps 1–2](velocity-selection.md#3-contact-at-infinity-and-the-first-finite-moment) with the current in place of energy and the uniform bound (4) in place of PR34. In detail, for even real smooth $f,h$ with separated supports the sums of $f(i/M) j_{E,i}$ and $h(i/M)j_{E,i}$ have norm $O(M)$ and fixed local range. Their short-time commutator tends uniformly to zero by [L83.2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets) on whole cells with positive clearance. Integrate time from zero to $u$ and average $u$ from zero to $\delta$ within that interval. By the fine shift, momenta pair only at equal residues. Up to the factor $-2i_{\mathbb C}$ this gives in the limit
$$
  \sum_m\widehat f_m\widehat h_m
        \int (1-\operatorname{sinc}(\delta e))\,d\eta_{E,m}(e)=0
$$
where $\operatorname{sinc}(x)=\sin(x)/x$ and its value at infinity is zero. Cauchy–Schwarz with (4) bounds all paired terms uniformly, including aliases, so the Fourier tails vanish before the size limit. Send $\delta\downarrow0$ after that limit and take even approximate identities for $f$ near zero with clearance from $h$. This gives the support assertion since the coefficients are even.

**⟨1⟩QED.** By the point-support argument of [R39.1 QED](../three-harmonics.md#1-the-limiting-first-moment), the $c_m$ are polynomial in $m$. They are bounded by $\sum_a\|J_a\|$ by step 3 and so constant. Subsequential compactness uses the same bound and the fixed gap.

## 3. Correcting a winding at high energies

**Inputs.** Keep §2. Let $g_N$ be the second unit energy of $D_N$ counting multiplicities. Denote $w=w_N$ for the complete list. In (3) write $\eta_{m,N}(>K)$ for the mass strictly above $K$. Use the winding and fine shift of [PR61 §4 steps 1–2](interaction-seed.md#4-a-twist-and-a-spectral-moment).

**Output PR72.3.** For $K\ge1$ and all sufficiently large $N$,
$$
        g_N\le \pi^2\big(w_N-\eta_{0,N}(>K)\big)
                              +C(K^{-1/2}+N^{-1}) .                   \tag{5}
$$
The constant depends only on the fixed bond. If $G=\liminf_N g_N>0$, then for each fixed $m\ne0$
$$
                \lim_{K\to\infty}\liminf_N\eta_{m,N}((0,K])
                                        \ \ge\ G/\pi^2 .              \tag{6}
$$
For a sublist $E$, in (3) replace the squared norm by the real inner product of the selected output and the complete output with the same sign, weight and cutoff. Denote this mixed response by $B_{E,m,N}(I)$. If $\limsup_N w_{E^c}\le b<G/\pi^2$, put $a=G/\pi^2$. Then
$$
     \liminf_{K\to\infty}\liminf_N B_{E,m,N}((0,K])
                          \ge a-\sqrt{a b}>0 .                       \tag{7}
$$
Thus the selected current contributes to the response of the conserved charge current itself.

**⟨1⟩1.** Put $D(t)=N(\Lambda-L(t))$ for the common angle $t/M$ on every link and channel. With $H=D(0)$,
$$
 D'(0)=-j(0)/2,\qquad
 \sup_t\|D''(t)\|\le C_0,\qquad
 \sup_t\|D'''(t)\|\le C_0/M,\qquad
                    \omega(D''(0))=w_N/2 .
$$
Also
$$
      |\langle \xi,D'(0)\xi\rangle|
             \le \sqrt{2C_0}\,\|\xi\|\,\|H^{1/2}\xi\|.              \tag{8}
$$

**Proof.** Differentiate the link phases, using $N/M=1/2$. Apply the norm triangle inequality for the uniform bounds. Equation (2) ensures that $\langle\xi,H\xi\rangle+t\langle\xi,D'(0)\xi\rangle+C_0t^2\|\xi\|^2/2$ is nonnegative for every real $t$. Minimise in $t$.

**⟨1⟩2.** For $P=1_{(K,\infty)}(H)$ and $\xi=-R_N P D'(0)\Omega$, the vector $\Omega+2\pi\xi$ for the operator $D(2\pi)$ is orthogonal to its ground.

**Proof.** The exchange $X_{a,i}$ decreases the signed position sum $\sum_j j q_j$ by one modulo $M$, including at the seam. Thus $D(2\pi)=V^* H V$ with $V=\exp(2\pi i_{\mathbb C}\sum_j j q_j/M)$. Both terms in the trial vector have $Q=0$ and the same fine shift character as $\Omega$, because $H,D'(0)$ commute with $Q,U$. Applying $V$ changes that character by a minus sign by PR61.4 step 1, proving the assertion.

**⟨1⟩3.** The trial energy gives (5).

> **⟨2⟩1.** $\|H^{1/2}\xi\|^2=\eta_{0,N}(>K)/4\le w_N/4$ and $\|\xi\|=O(K^{-1/2})$.
>
> **Proof.** Use step 1, the spectral theorem and (4). The fixed bond bounds $w_N$ uniformly.
>
> **⟨2⟩2.** For $t=2\pi$ the unnormalised trial expectation is
> $$
>  \langle\Omega+t\xi,D(t)(\Omega+t\xi)\rangle
>      = t^2\big(\tfrac12\omega(D''(0))-\|H^{1/2}\xi\|^2\big)
>                                  +O(K^{-1/2}+N^{-1}).
> $$
>
> **Proof.** Expand the operator through second order by step 1. Its norm remainder is $O(1/N)$ at this fixed angle. The linear vacuum derivative vanishes by §2 step 1 and $\langle\xi,D'(0)\Omega\rangle=-\|H^{1/2}\xi\|^2$. The remaining $D'(0)$ term between two $\xi$'s costs $O(K^{-1/2})$ by (8), as do all terms of $D''(0)$ involving $\xi$ by its bounded norm.
>
> **⟨2⟩QED.** The squared trial norm is at least one by orthogonality and the energy is nonnegative. Use the Rayleigh bound of step 2 and both substeps. No uniform bound on $\|D'(0)\|$ was assumed.

**⟨1⟩4.** Equation (6) holds.

**Proof.** On any further extraction as in §2 with $w_N\to w_*$, let $c_\infty$ be the common escaping mass of the full current. Pass in (5) at continuity cutoffs $K$ and then let them increase. This gives $w_*-c_\infty\ge G/\pi^2$. For $m\ne0$ the total mass tends to $w_*$ by (4). Thus every such limit has the indicated finite mass. If (6) failed, take increasing cutoffs and then increasing sizes where the truncated masses remain below $G/\pi^2$ by a fixed amount. On a further extraction this would hold for every fixed continuity cutoff by monotonicity, a contradiction.

**⟨1⟩QED.** Put $x=\eta_{m,N}((0,K])$. Subtract the complementary current in the mixed response and use (4) and Cauchy–Schwarz. This gives $B_{E,m,N}((0,K])\ge x-\sqrt{x w_{E^c}}$. By step 4, for sufficiently large fixed $K$ and then sufficiently large sizes, $x\ge a-\epsilon$ while $w_{E^c}\le b+\epsilon$. The lower bound is increasing in $x$ for $x>b+\epsilon$. Send $\epsilon$ down to zero.

## 4. Haagerup with and without the scalar exchange

**Inputs.** Use [PR61 §5](interaction-seed.md#5-choosing-labels-and-testing-haagerup), $V_0=\alpha$, $V_1=\rho$ in $\mathcal H_3$, $d_\rho=(3+\sqrt{13})/2$, and the normalised splitting-basis sums for $D_1$. Here $D_0,D_1$ and $J_0,J_1$ have the meanings of PR61 (1). In $V^2$ let $P_1$ project to its unique unit, inside $\rho^2$. Compare the original PR61 bond with the following fixed variant:
$$
        D_1^\circ=D_1-P_1,\qquad J_1^\circ=S^{-1}(K(D_1^\circ)),\qquad
        J^\circ=J_0+\frac{J_1^\circ}{4\|J_1^\circ\|},\qquad
                     T^\circ=J^\circ-q\otimes q .                    \tag{9}
$$
For an orientation exchange compare the two **ordered** underlying simple labels before and after the hop, forgetting only the signs distinguishing the two copies of $\rho$. By the scalar part we mean, on a block where these two labels stay the same, the multiple of the identity obtained by normalised categorical trace after identifying the copies. All changes of labels and the trace-zero remainder on unchanged labels form the other part. This is a fixed microscopic decomposition.

**Output PR72.4.** For (9), if $G>0$ then at every fixed nonzero harmonic the current in (6) is entirely from changes of underlying simple labels or a trace-zero matrix on $\rho^2$. In the original trial, (7) holds for this part whenever
$$
               G>\pi^2 b_\rho,\qquad
        b_\rho=\frac{1+d_\rho}{4d_\rho(2+3d_\rho)} .                  \tag{10}
$$
In either trial (7) holds for $J_0$ alone when $G>\pi^2/4$. That term changes both type labels. For a test with complementary bound $b$ above, absence of the indicated positive mixed response at some fixed $m\ne0$ implies for every $s>0$
$$
   \liminf_N\frac{\operatorname{Tr}_{1} e^{-2sD_N}}
                         {(\operatorname{Tr}_{1} e^{-sD_N})^2}
                   \le \frac{1+e^{-2s\pi^2 b}}{(1+e^{-s\pi^2 b})^2}.  \tag{11}
$$
Use $b=0$ for the full current in (9). The right side in (11) then equals $1/2$.

**⟨1⟩1.** Both trials satisfy the hypotheses of §§1–3 whenever the unit ground is simple. They also retain the energy-density estimate of PR61.2.

**Proof.** By PR61.5 the site contains every simple and the two types have disjoint support after taking duals. In $V^2=\alpha^2+1+r_0+2r_1+2r_2$ only $\rho^2$ contributes the unit. Thus $D_1^\circ$ is a nonzero sum of positive projections and the turn is invertible. It retains the $r_1$ cross term with $\alpha\rho$ and $\rho^2$ of PR61.5 step 3. Use the positive list in (1), including $D_0$ and each retained summand divided by the common denominator. As in PR61.1, the sign exchange guarantees conservation of $Q$, $S(T^\circ)\ge vv^*$ and $S(T^\circ)R=0$, with Hermitian $T^\circ=(T^\circ)^\vee$. Thus PR61.3 gives $Q\Omega=0$. The dimer comparison in PR61.2 uses only the unchanged $J_0$, the nonnegative cup expectation of the added exchange and its norm bound $1/4$. All hold for (9). In particular $w_{\{0\}}\ge1/8$ even without any gap. The present argument does not require the structure factor test of PR62.

**⟨1⟩2.** The only scalar part is the exchange obtained from $P_1$ in the original bond. Before the denominator its norm is $1/d_\rho$.

> **⟨2⟩1.** In a $-+\to+-$ exchange, the only unchanged ordered pair is $\rho,\rho$. On that block the turn takes the identity exchange to $d_\rho P_1$ up to a phase.
>
> **Proof.** The two orientations have simple sets $\{\alpha,\rho\}$ and $\{\bar\alpha,\rho\}$ with intersection $\{\rho\}$. Insert their $\rho$ inclusions on all four legs of the turn of [A24 §1](../turned-strip.md#1-the-cut). In this block the first and closing cups are the two standard cups of $\rho$ under the unitary identification $\bar\rho\simeq\rho$. They agree up to a phase since $\dim\operatorname{Hom}(1,\rho^2)=1$ and have squared norm $d_\rho$. Hence the assertion by A24.1 step 2. The reverse hop is the adjoint, so the two-way off-diagonal matrix has the norm of either block.
>
> **⟨2⟩2.** The inverse turn of any retained $++$ matrix has trace zero on the unchanged block.
>
> **Proof.** Only its four-$\rho$ block enters that block of the inverse rotation by the sign and type rule in PR61.1 step 2. The retained compression is killed on the left by $P_1$. By A24.1 with the cut depth zero, multiplying the turn by this cup projection is turning the normalised full trace times identity. The same relation holds with the common phase in ⟨2⟩1. Invert the turn to conclude. The $--$ block gives the adjoint.
>
> **⟨2⟩QED.** The $D_0$ term changes the two types by PR61.2 step 3. Apply ⟨2⟩1–2 to all other terms.

**⟨1⟩3.** In the original trial the scalar part satisfies $0\le w_{\rm scalar}\le b_\rho$. In both trials the sublist complementary to $J_0$ satisfies $0\le w_{\{0\}^c}\le1/4$.

**Proof.** The $D_1$ cup expectation of PR61.2 step 1 gives
$$
             \|J_1\|\ge\operatorname{Tr}(D_1)/(1+d_\rho)
                     =(2+3d_\rho)/(1+d_\rho),
$$
since $D_1$ selects one copy of each output. Use step 2 with the denominator $4\|J_1\|$. For the second upper bound use the normalisation directly. Nonnegativity follows from (4) for each positive turned sublist.

**⟨1⟩4.** The asserted current bounds and (11) hold.

**Proof.** Apply (6)–(7) with step 3. Failure of the positive mixed response forces $\liminf_N g_N\le \pi^2 b$. This implication also covers repeated finite ground degeneracy by taking the second energy with multiplicity. For ordered weights $1,e^{-s g_N},\ldots$ the purity can only decrease on appending successively smaller nonnegative weights. Indeed for a sum $S$ and square sum $T_2$ a new weight $w$ satisfies $w\le T_2/S$, so $(T_2+w^2)/(S+w)^2\le T_2/S^2$. Use the first two weights along a subsequence attaining the lower energy limit, and monotonicity of their purity in the gap.

**⟨1⟩QED.** Steps 1–4 prove the output. The result at fixed positive gap concerns genuine bounded-energy matrix elements. For example (7) forces positive selected inverse mass at large fixed cutoff by Cauchy–Schwarz and (4), hence positive squared norm there since the gap is bounded below.

**What remains.** Neither a positive $G$ nor a passing purity is established for either Haagerup bond. A nonzero response of the specified exchange matrices does not exclude an effective spin degree of freedom dressed by high-energy fusion labels. In particular no nonunit puncture is shown by this argument to have bounded lowest energy, and no assertion is made about preparation of all charges. The [PR62 spin control](seed-estimates.md) illustrates the distinction between current in the unit sector and survival of charged sectors.
