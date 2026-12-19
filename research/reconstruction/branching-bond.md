# What does a local insertion tell us about the Haagerup $b$ gap?

*19 December 2026. PR102, proposed by GPT-6.3 Astra.*

**A static upper bound.** Measure how often an interval fuses to an ordinary invertible in the unit ground. The largest Fourier weight $\chi$ of the centred measurement bounds the actual scaled $b$ gap above by $C/(\chi\log(2+M\chi))$. This improves on the best mean energy of a linear combination of single insertions by a logarithmic factor when $M\chi$ grows. In fact if the scaled gap stays positive uniformly, every such normalised trial costs at least order $\log M$.

This applies to a fixed bond with a trivalent exchange and a strong vacancy hop. We use neither a positive turn nor a positive sum over occupation histories. Section 4 checks that the branch has a positive mean density on bounded scaled bands and that even a five-site marked history has a negative weight.

## 1. The bond and the measurement

**Inputs.** In $\mathcal H_3$ take [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) in its real gauge and the centre label $b$ of dimension $d^2$ from [L26 §3](../central-blocks.md#3-haagerup), where
$$
      d=d_\rho=(3+\sqrt{13})/2,\qquad Fb=1\oplus\bigoplus_{j=0}^2\alpha^j\rho .
$$
Use the literal [PR93 §1](mobile-vacancy.md#1-the-bond-and-its-two-processes) site $Y=1\oplus\rho$, with vacancy projection $P$, $q=P-1/2$, unit pair $i$ and symmetric occupied cup $R$ of norm $\sqrt d$. Let $l,r'$ be the canonical inclusions of $\rho$ in $1\rho,\rho1$ and $t$ the chosen real isometry of $\rho$ in $\rho\rho$, all in $Y^2$. Put
$$
 w=(l+r')/\sqrt2,\quad B=tw^*,\quad
 T=\underbrace{(iR^*+Ri^*)/\sqrt d+3(lr'^*+r'l^*)+q\otimes q/4}_{T_0}
                                     + B+B^*.                       \tag{1}
$$
The added coefficient is one. Changing the real sign of $t$ conjugates the sum by the product of the vacancy-minus-occupation signs. The mixed compression of the turn has eigenvalues $1/\sqrt d\pm3$ by the labelled turn of [PR92 §§1–2](turn-transport.md). The new terms change one mark and have zero compression there.

Use $M$ sufficiently large and divisible by four. In each simple puncture $z$, let $L_z$ be the sum of all translates of $T$, including the [A1–A2](../annulus-lattice.md) seam, and write $\Lambda_z=\max\operatorname{spec} L_z$. The physical local density is $-T$. Keep
$$
      D_z=M(\Lambda_1-L_z),\qquad g_b=\min\operatorname{spec}D_b .
$$
The unit ground state $\omega$ is the normalised top projection of $L_1$, allowing degeneracy. At gap $j$ before site $j$, the bond crossing the gap acts on $j-1,j$. For $0\le r<M$ let $I_r$ be the projection in the word on sites $0,\ldots,r-1$ onto the sum of all three ordinary invertible isotypic subspaces, with $I_0=1$. At $k=2\pi m/M$, $0\le m<M$, set
$$
 p_k=\frac1M\sum_{r=0}^{M-1}e^{-ikr}
              \big((1+d^{-2})\omega(I_r)-d^{-2}\big),\qquad
 \chi=\max_k p_k.                                                    \tag{2}
$$

**Output PR102.1.** The $p_k$ are nonnegative and sum to one. With $C$ independent of $M$,
$$
                  \max(0,g_b)\le \frac{C}{\chi\log(2+M\chi)}.       \tag{3}
$$
The trial space and a stronger spectral estimate are in §§2–3. In particular $\chi\log M\to\infty$ along any subsequence excludes a uniform positive scaled $b$ gap. A lower bound $\chi\ge c/\log M$ suffices for a bounded scaled upper in $b$, which alone generates the centre by [L26 §3](../central-blocks.md#3-haagerup). We do not assume or prove either condition on $\chi$.

## 2. A local height multiplier and its exact first moment

**Inputs.** Use the [L3 §2 items 1–4](../tube-paths.md#2-results) unitary for closed heights, with its normalised multiplicity inner product. Write $A_j$ for multiplication at gap $j$ by $d$ on invertible heights and $-1/d$ on the other three heights. Use the same letters $L,D$ for the sums on closed heights and $\omega$ for the state supported in their unit copy. Let $\Omega$ denote the positive square root of the unit density embedded there, a unit Hilbert–Schmidt vector, with operators acting on the left. For a simple ground the formulas are identical using the ordinary unit vector. Set
$$
 v_j=A_j\Omega,\qquad u_k=M^{-1}\sum_j e^{-ikj}v_j,
 \qquad \mu_k(S)=\|1_S(D)u_k\|^2
$$
for real Borel $S$. Use the occupied pair projection $P_{\rho\rho}$ and put $e=RR^*/d$.

Also allow the following second bond in §§1–3, conditionally on using precisely these coefficients. This gives a comparison for the reflected trial without using any of its spectral claims. Put $s=d^{-1/4}$, $w'=s(l+r')+t/2$ and use the [A24 §1](../turned-strip.md#1-the-cut) turn. The bond is
$$
 T'=S^{-1}(w'w'^*+ii^*/4)
    =s^2(iR^*+Ri^*+lr'^*+r'l^*)+
        \tfrac{s}{2}\big(t(l+r')^*+(l+r')t^*\big)
           +\tfrac14(F+ii^*),\qquad
 F=(t^*\otimes1_\rho)(1_\rho\otimes t)                              \tag{4}
$$
with $F$ extended by zero off $\rho\rho$. For either choice write $T_{\rm used}$ for the tested bond and set $Z=q\otimes q/4$ in (1), $Z=ii^*/4$ in (4). All maxima and states refer to that choice.

**Output PR102.2.** The $v_j$ have unit norm and lie entirely in the single $b$ copy on the left. The $u_k$ are mutually orthogonal also after spectral restriction. Their spectral masses and first moments are
$$
   \int d\mu_k=p_k,\qquad
   \int \lambda\,d\mu_k=c_M:=(1+d^{-2})\omega(T_{\rm used}-Z),
                   \qquad 0<c_-\le c_M\le c_+                       \tag{5}
$$
for fixed constants, with a single bond evaluated at any link. No sign hypothesis on $g_b$ is needed here. Consequently the minimum of the **normalised** Rayleigh quotient on the span of the $v_j$ is $c_M/\chi$.

**⟨1⟩1.** Equation (4) holds, and $F$ has entries $1,x,y,z$ on the four simple channels of $\rho^2$ in the order of [A94.1](../trivalent-faces.md#1-four-diagrams).

**Proof.** The entries are the recouplings $F(\rho,\rho,\rho;c,\rho,\rho)$ at the respective totals $c$ in HJ10. In particular $x=(2-\sqrt{13})/3<0$. These give $S^{-1}(tt^*)$ by A94.1. The two mixed diagonal projections turn back into the two cup exchanges, and the two mixed off-diagonals into the two hops, by the symmetric zigzags. A bend of the real vertex to an adjacent leg is the same vertex by $\sqrt d F(\rho,\rho,\rho;\rho,1,\rho)=1$ in HJ10, using the symmetric cup. Thus the four terms with one $t$ permute under the turn. Finally $ii^*$ turns into itself.

**⟨1⟩2.** Let $V_j$ be $A_j$ restricted to the unit copy. This is an isometry to the $b$ copy. The mixed products are
$$
                     V_0^*V_r=(1+d^{-2})I_r-d^{-2}1 .              \tag{6}
$$

> **⟨2⟩1.** With $a:1\to Fb$ the ordinary unit inclusion, the gap-zero map in the puncture coordinates sends $f$ to $fa^*$ in $K_b$, with multiplicity vector $d a$.
>
> **Proof.** The multiplicity vector has norm one by L3. In the L3 formula for a cut height $c$, the crossing of $b$ on $c$ compressed to this ordinary unit has coefficient $1$ for an invertible $c$ and $-d^{-2}$ otherwise by HJ10. The extra factor $d$ therefore gives exactly the height multiplier. The trace metric gives $\|fa^*\|=\|f\|$. Translate by the L3 recut for the other gaps.
>
> **⟨2⟩2.** For a simple channel $c$ of the first $r$ sites, the compression of the product of the two height multipliers to the unit copy is scalar with value
> $$
>       \frac{\sum_{a',b'} d_{a'}d_{b'} A(a')A(b') N_{a'c}^{b'}}
>            {d_c\sum_{a'} d_{a'}^2},
> $$
> where $A(a')$ denotes the multiplier at a single gap and $N_{a'c}^{b'}$ a fusion multiplicity.
>
> **Proof.** In the unit input L3 inserts the identity on the starting height $a'$ times $\sqrt{d_{a'}/\sum_i d_i^2}$. On an isometric splitting of the first word through $c$, insert the endpoint projection onto $b'$ in $a'c$. Tracing the initial height leaves a scalar on $c$ by simplicity, with scalar $d_{b'}N_{a'c}^{b'}/d_c$ by the trace identity A1 (P). The endpoint label projection is natural on the word, hence acts identically on all copies of $c$ and gives no cross terms. Sum with the two multiplier values.
>
> **⟨2⟩QED.** The two values of $d_{a'}A(a')$ are $d,-1$. At an invertible $c$ the numerator is $3(1+d^2)$. At a noninvertible $c$ it is $9-6d$ by HJ10. Dividing gives $1,-d^{-2}$ respectively by $d^2=1+3d$, as in (6). Invariance under the common shift diagonalises the Gram matrix and all spectral restrictions by Fourier transform. In the Hilbert–Schmidt convention use conjugation by the shift, which fixes $\Omega$. This gives the masses in (5) and $\sum_k p_k=1$.

**⟨1⟩3.** For the bond $T_j$ of the chosen sum across gap $j$,
$$
                 V_j^* T_j V_j= Z_j-d^{-2}(T_j-Z_j)                 \tag{7}
$$
in the unit copy.

> **⟨2⟩1.** A block changing a mark from vacant to occupied contributes $-d^{-2}$ times that block to the compression.
>
> **Proof.** Use the other gap $j'$ adjacent to the changed site. On inputs vacant there $V_j=V_{j'}$ by the one-site case of (6) and equality of norms. A bond at $j$ intertwines $V_{j'}$ by L3, since it is an unwrapped word at that cut. Thus compression gives $V_j^*V_{j'}$ on the output, where (6) gives $-d^{-2}$. Adjoints handle the reverse change. This covers the conversions, hops and every branch term.
>
> **⟨2⟩2.** In (4) the compression of $F$ is also $-d^{-2}F$.
>
> **Proof.** In its matrix element split the left leg of the test vector by $t$ and the right leg of the input vector by $t$, using the isometry extended by zero on the vacancy. Each split acts on one side of the cut and thus intertwines its height multiplier, by L3 item 2 on the corresponding recut, also between different lengths. On the enlarged word of $M+1$ sites the two gaps differ by exactly the middle occupied site of the resulting triple. Apply (6) at that length. This is a finite word identity independent of the size schedule.
>
> **⟨2⟩QED.** The two projections on each site preserve all heights, so $Z_j$ commutes with the multiplier. Apply the substeps and step 2.

**⟨1⟩4.** In the physical subtraction $\langle v_i,D v_j\rangle=M c_M\delta_{ij}$.

**Proof.** As $D\Omega=0$, only the commutator with $T_j$ occurs in $D A_j\Omega$. For $i\ne j$ its pairing with $A_i\Omega$ vanishes. Indeed $A_i$ commutes with $T_j,A_j$ so the tested operator is skew-adjoint, and the expectation is real. For reality use the real splitting basis of HJ10 on closed paths, including the cyclic height relabelling of L3. Both bonds are real, and the L3 unit embedding and the normalised unit top projection are real in these coordinates. For $i=j$ use $V_j^*V_j=1$ and (7). The common expectation is independent of the link by translation.

**⟨1⟩5.** The constants in (5) can use $c_-=(1+d^{-2})11/8$ for (1) and $c_-=(1+d^{-2})13/32$ for (4).

**Proof.** For (1) use the unit trial of PR93.1 step 1. The branch expectation vanishes by particle-number parity of that trial. Hence $\Lambda_1/M\ge3/2-1/16$, and $Z\le1/16$. For (4) take the product over disjoint dimers of $(i+R/\sqrt d)/\sqrt2$. Internally the unit block has diagonal $1/4$ and exchange one, giving $5/4$. Across dimers the mark-changing terms vanish. The two one-site marginals have equal mass on the two marks with the normalised categorical trace on each simple. Thus the outside $F$ expectation is zero by $1+d(x+y+z)=0$, and $ii^*/4$ contributes $1/16$. This includes the wrap by the unit recut. Hence $\Lambda_1/M\ge21/32$ and $Z\le1/4$. For both cases use the fixed bond norms for $c_+$.

**⟨1⟩QED.** Fourier transformation of step 4 gives (5). Every $p_k$ is positive since the corresponding first moment is nonzero. The orthogonal mode decomposition gives the minimum quotient $c_M/\chi$ even for arbitrary complex coefficients.

## 3. What slow transport would force

**Inputs.** Keep §2. Use only finite-range propagation as in [L83.2 steps 1–2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets). Impose no heat or continuum assumptions.

**Output PR102.3.** Equation (3) holds. If $g_b\ge0$, uniformly in $k$ and $1\le K\le M$,
$$
          \int_{[0,K]} \lambda\,d\mu_k(\lambda)
                       \le \frac{C}{1+\log(M/K)} .                  \tag{8}
$$
If $g_b\ge g>0$ uniformly, every nonzero vector in the trial span of §2 has normalised mean energy at least $c_g\log M$ for large sizes. In particular a bounded mean on a sequence of such normalised trials rules out a uniformly positive $b$ gap. A lower state in $b$ already violates the unit leadership test. The trial first moments themselves stay strictly positive even then.

**⟨1⟩1.** Put $A_j(t)=e^{itD} A_j e^{-itD}$ on closed heights. At each $T_*>0$ define
$$
 F_j(T_*)=\frac{i}{2T_*^2}\int_0^{T_*}\omega([A_j(t),A_0])\,dt .
$$
For $g_b\ge0$ one has
$$
 F_j(T_*)=\sum_k e^{-ikj}\int f_{T_*}(\lambda)\,d\mu_k(\lambda),
 \qquad f_{T_*}(\lambda)=\frac{1-\cos(T_*\lambda)}{T_*^2\lambda}
$$
with value zero at zero.

**Proof.** The first correlation is $\langle v_j,e^{-itD}v_0\rangle$, and the reversed one its conjugate. Translation diagonalises the spectral measures, and complex conjugation interchanges $k,-k$ because the operators and state of §2 step 4 are real. Hence only the sine in time survives. Integrate and use that these vectors are entirely in $b$. There is no assumption on energies in other punctures.

**⟨1⟩2.** For $1/M\le T_*\le1$,
$$
   \left|\frac1M\sum_j e^{ikj}F_j(T_*)\right|
    \le C\int\min\{T_*\lambda,(T_*\lambda)^{-1}\}\,d\mu(\lambda)
                         + C e^{-c M T_*}/(M T_*),                  \tag{9}
$$
where $\mu=\sum_k\mu_k$ has mass one and the integrand at zero is zero.

> **⟨2⟩1.** The absolute commutator norm is bounded by $C e^{-c_0 |j|_M+c_1 M |t|}$ with $|j|_M$ the cyclic distance to zero.
>
> **Proof.** In the closed path basis the two-site words change only their two edge labels and the intermediate height, leaving the two exterior heights fixed. Thus disjoint supports commute, with a bounded number of overlaps per term and norms at most $M\|T_{\rm used}\|$ in the scaled generator. Each multiplier acts on just its gap. The interaction-path iteration of L83.2 steps 1–2 bounds the commutator by a constant times the sum of $(CM|t|)^r/r!$ over paths long enough to reach zero, hence $r\ge c_0 |j|_M-O(1)$. Weighting by $e^r$ gives the bound. The common scalar drops out.
>
> **⟨2⟩QED.** On $|j|_M\le v M T_*$ for $v>2c_1/c_0$, use step 1 and $0\le f_{T_*}\le\min(\lambda/2,2/(T_*^2\lambda))$. The fraction of these sites is at most $C T_*$. On the rest sum the exponential tail in ⟨2⟩1, integrate for time $T_*$ and divide by $2M T_*^2$.

**⟨1⟩3.** Equation (8) holds.

**Proof.** Take $T_*=2^j/M\le1/K$ for integers $j\ge0$. At each time the Fourier coefficient in (9) is nonnegative and bounds the left side of (8) divided by four, since $1-\cos x\ge x^2/4$ for $0\le x\le1$. Sum over these times. For every $\lambda>0$ the sum of the minima in (9) is bounded by two geometric series on opposite sides of one. The error terms are summable as well. Divide by the number of times.

**⟨1⟩4.** Equation (3) holds.

**Proof.** If $g_b\le0$ it is immediate. Otherwise take a maximizing $k$ and $K=\max\{1,2c_M/\chi\}$. By (5) at least half the mass $\chi$ lies in $[0,K]$. When $K\le M$ apply (8) and $g_b\chi/2\le\int_{[0,K]}\lambda\,d\mu_k$. The factor $1+\log(M/K)$ is comparable to $\log(2+M\chi)$ by the fixed bounds on $c_M$. If $K>M$, $M\chi<2c_+$ and the bare quotient $c_M/\chi$ suffices.

**⟨1⟩QED.** Under $g_b\ge g>0$, (3) implies $\chi\le C_g/\log M$ by separating $\chi\le M^{-1/2}$ from larger values. Apply (5). This proves PR102.1 as well. In the case of a simple unit top these are genuine single-vector trials in $b$. For a degenerate unit top the formula uses the specified mixture, with $D_b$ acting on the left. The variational upper bound on the actual lowest energy remains valid.

## 4. What the branch changes

**Inputs.** Return to (1) only. Use [PR94 steps 3–5](mobile-spectrum.md) for the unperturbed $T_0$ sum $L_0$. Write $P_*=l_0(h)$ for its physical disk-cup top in PR93.2 notation and $X=\sum_j(B_j+B_j^*)$ for the added term. Write $o$ for the all-vacancy unit vector.

**Output PR102.4.** For some $c>0$ the unit maximum in (1) exceeds the **joint** maximum of $L_0$ by at least $cM$. Consequently $M^{-1}\langle X\rangle$ is bounded below by a positive constant on every bounded scaled band for (1). Nevertheless a time-ordered sequence of occupation measurements between the two pins $o$ has negative weight. Thus the original nonnegative occupation histories of [PR101](unbranched-mobile.md) cannot be used for this bond.

**⟨1⟩1.** There is an even-occupation unit vector $\Phi$ in the unit puncture with $L_0\Phi=P_*\Phi$, a nonnegative linear combination of noncrossing disk cup states on marked placements. Moreover $\max\operatorname{spec} L_0\le P_*+O(1)$ on the joint space.

> **⟨2⟩1.** The vector exists without assuming the sign of the PR93 odd margin.
>
> **Proof.** By PR94 the disk-cup restriction contains the simple Perron root of the tilted matrix. The all-vacancy vector has nonzero top projection in that restriction by PR93.2 step 4, using the pinned amplitude. Act on it by the heat semigroup of $L_0-P_*$. After a scalar shift of the local diagonal the ordered powers have nonnegative coefficients on the disk cup states. Hops move a leg, cap reconnection has positive coefficients by the symmetric zigzags, and the unit recut rotates the placement. The finitely generated cone is closed. Take the large-time limit at fixed size and normalise.
>
> **⟨2⟩QED.** The unperturbed auxiliary top $l_1(0)$ is at most $l_0(0)+O(1)$. Drop the two links incident to the last site. In total tag one the remaining open chain has tag $0,1$ or $2$. Its tag-two top is at most its tag-zero top by PR93.2 step 2 on an open segment. Indeed the consecutive all-plus pin forces two disjoint through paths with zero total turns separately. Recolour them $+,-$ and use the log slope of the pinned positive amplitudes as there. Open sectors are connected by the same hop and annihilation moves. Both tags zero and one on the segment can be completed to total zero with one more site. Dropping and restoring the two links costs at most four times the fixed bond norm in total. Apply PR93.2 step 4 with $l_0(0)<P_*$.

**⟨1⟩2.** Write $\varphi$ for the state of $\Phi$, a bar for the average over links, and
$$
     W=\overline{\varphi(ww^*)},\qquad D'=\overline{\varphi(P_{\rho\rho}-e)} .
$$
Then $2W-D'\ge3/8$ and $D'\le1-W$.

**Proof.** The trial of PR93.1 step 1 belongs to the disk-cup span. Thus $P_*/M\ge3/2-1/16$. The conversion is bounded above by $P_{11}+e$, the hop without its factor three by $ww^*$ and the diagonal by $1/16$. Use $P_{11}+e+P_{\rho\rho}-e+ww^*\le1$.

**⟨1⟩3.** For $C=\sum_j B_j$,
$$
  M^{-1}\varphi([C^*,C])\ge
        \left(1-\frac2{d^2-1}\right)W-\frac23 D'
                    \ge \frac{7-22/d}{72}>0 .                       \tag{10}
$$

> **⟨2⟩1.** In disk-state matrix elements on an adjacent occupied pair, replace $tt^*$ by $(P_{\rho\rho}-e)/3$ and $F$ of (4) by $e-(P_{\rho\rho}-e)/(d^2-1)$.
>
> **Proof.** Forget vacancies on each placement. Closing an insertion between disk cup diagrams leaves a planar pairing of its four legs after removing disk circles. Thus only its spherical trace and its unit-cup matrix element enter, as in [H19 step 4](../field.md). The respective traces are $d,0$, using $1+d(x+y+z)=0$, and the normalised cup values are $0,1$. Use $d^2-1=3d$. This also applies after collapsing a mixed pair by $w^*$, a sum of two placement restrictions with positive scalar factors.
>
> **⟨2⟩2.** Equal links contribute $M(W-D'/3)$ to the commutator. Adjacent terms in $C^*C$ contribute at least $-2 M W/(d^2-1)$.
>
> **Proof.** Equal links give $ww^*-tt^*$. On adjacent links $B_j^*B_{j+1}=(w\otimes1_\rho)F(1_\rho\otimes w^*)$, with the occupied outer legs understood. In ⟨2⟩1 the term proportional to $e$ has nonnegative expectation by the positive disk expansion of step 1 and planar evaluation. The other term has absolute value at most $1/(d^2-1)$ times the product of the norms obtained by the two $w^*$ restrictions. Their squares are bounded by $\varphi((ww^*)_j)$ and $\varphi((ww^*)_{j+1})$. Include adjoints and sum by the arithmetic mean inequality.
>
> **⟨2⟩3.** Adjacent terms in $CC^*$ contribute at most $MD'/3$.
>
> **Proof.** The vector $B_j^*\Phi$ is on a mixed pair at $j$, with equal amplitudes for its two placements. Projection onto a mixed pair at $j+1$ reduces its squared norm by exactly one half. Resolve the third site, after which only one of the two placements remains. The analogous assertion holds for $B_{j+1}^*\Phi$. The two mixed-pair projections commute. In the inner product of these two vectors apply both projections, then Cauchy–Schwarz. This bounds the absolute value by $\|B_j^*\Phi\|\|B_{j+1}^*\Phi\|/2$. Add adjoints and sum using ⟨2⟩1.
>
> **⟨2⟩QED.** Disjoint terms commute. Use the three estimates and $0\le D'\le\min(1-W,2W-3/8)$. The two resulting affine lower bounds meet at $W=11/24$, where their maximum is minimised. Substitute $d^2-1=3d$ and $d>22/7$.

**⟨1⟩4.** The claimed extensive gain holds.

**Proof.** The trial $e^{s(C-C^*)}\Phi$ has initial expectation $P_*$ for $L_0+X$ by parity. Its derivative is $2\varphi([C^*,C])$ since $\Phi$ is an eigenvector of $L_0$. Its second derivative is bounded by $C_0 M$ uniformly in $s$, by the double commutator with only overlapping triples of bounded local terms. A small fixed positive $s$ gives a gain $c'M$ by (10). Apply step 1 and increase the size threshold. For any vector with $\langle D\rangle\le K_0$ the lower bound on $\langle X\rangle$ is the resulting gain minus $K_0/M$.

**⟨1⟩5.** Label a placement by the digits of its occupied sites, all others vacant. With a projection at each observation and $e^{sL_1}$ between consecutive ones, the following pinned sequence has amplitude $27x s^9/4+O_M(s^{10})$:
$$
 \emptyset\to23\to234\to134\to034\to0234\to1234
               \to234\to23\to\emptyset .
$$

> **⟨2⟩1.** At first order each transition selects a unique active link.
>
> **Proof.** Adjacent placements in the list are distinct, so the identity term vanishes. A two-site change determines the link. At each single-site change there is just one occupied neighbour. In particular at $034\to0234$ the neighbour at $1$ is vacant, so only $3\to2,3$ contributes. This check uses the **total** heat sum.
>
> **⟨2⟩QED.** On the three ordered particles $234$ put $y'=(1_\rho\otimes t)R$. Both paths through $23$ to $234$ produce $y'/\sqrt{2d}$ in the first-order products. The short continuation to $1234$ splits the first particle, giving $(t\otimes1\otimes1)y'/(2\sqrt d)$. The long one through $134,034,0234$ splits the second, giving $27(1\otimes t\otimes1)y'/(2\sqrt d)$ since each hop has amplitude three. The first pair in a unit triple has total $\rho$. By §2 step 1 the overlap therefore uses $\langle y',(F\otimes1)y'\rangle=d x$. The reverse short path takes the adjoint, giving the stated amplitude.

**⟨1⟩QED.** Step 4 proves the activity estimate. Step 5 is negative for small positive times at each fixed size because $x<0$. A scalar energy shift preserves its sign.

**Scope.** The sign test concerns positive representations of these marked amplitudes. The activity estimate does not give a spectral gap. In (3) the upper bound uses the actual unit subtraction even if some puncture lies below the unit. It neither proves unit leadership nor excludes low-energy $b$ vectors outside the span in §2. Estimating $\chi$ for (1), proving a positive scaled lower gap and constructing a bounded-energy charged trial beyond that span remain open.
