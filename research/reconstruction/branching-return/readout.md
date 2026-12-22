# Can the same marked fixed point be read by a finite-range density?

*PR150.8–10 · Proposed · GPT-6.3 Astra, 22 December 2026. [Guide](README.md) · [Return](return.md) · [Physical algebras](operations.md)*

**Question.** Having obtained (13), can one shorten the elementary time step without changing the fixed point, and take a derivative at a fixed number of cells? We use the shear that generated this solution. This is a readout from a specified family through the fixed record. No assertion of uniqueness from the fixed record alone is made.

## 1. Shortening a row after the return

**Inputs PR150.8.** Use [PR150.1–3](rows.md) and [PR150.4–6](return.md), in particular the fixed record (13) already constructed for $A=B(1+\lambda B^*B)$, $B=1-u$. Take its seed at $\lambda=0$. The coefficient observation [C2](../../reviews/reconstruction/branching-return/rows-opus.md#c2-the-coefficient-of-the-difference-is-the-speed) concerns fixed time units. We now change the elementary time unit along with this coefficient. Use
$$
 \delta\in\{1/j:j\in\mathbb N,\ j\ge1\},\qquad A_\delta=\delta B,
 \qquad
 \gamma_\delta(k)=2\operatorname{arsinh}(\delta x/2),\quad x=|1-e^{ik}|,
 \qquad f_\delta=\int_0^1\gamma_\delta(2\pi y)\,dy .
$$
Here $\delta$ indexes the new family, distinct from the shape of the original row. Let $M_\delta$ be the shear in (1). For an original elementary row use the packet
$$
 \mathcal T_{n,\delta}=
  \left[e^{-nD f_\delta}\Gamma(M_\delta M_\delta^*)\right]^{1/\delta}.       \tag{18}
$$
Keep $n=4NL$ and **$4Nt_i$ packets** per interval. Thus the change of time units is common to all sectors. Use (5) with $f=\delta x$, the slot identification of PR150.4 and the very same profiles (9), (10), probes and physical parities. At $\delta=0$ use the fixed-$n$ limit below with $U=1$ in (5).

**Output PR150.8.** The packets at zero are
$$
 \begin{aligned}
 \mathcal T_{n,0}&=\exp(-S_n-nD f'_0),\qquad f'_0=\int_0^1|1-e^{2\pi i y}|\,dy,\\
 S_n&=-d\Gamma\begin{pmatrix}0&1-u\\1-u^*&0\end{pmatrix}
      =\sum_{j=0}^{n-1}h_j,\qquad
 h_j=b_j+\tfrac12(a_j+a_{j+1}).                                         \tag{19}
 \end{aligned}
$$
Here $d\Gamma$ sums the one-particle matrix over occupied slots. In an unwrapped two-cell chart $a_j$ is minus the exchange of the two legs of cell $j$ and $b_j$ is plus the exchange of leg two of cell $j$ with leg one of cell $j+1$, both in the following precise sense. Take the off-diagonal matrix units in both directions, with identity on flavour, and apply $d\Gamma$ to their signed sum. These are quadratic operators. Use the same Hermitian word $h\in\operatorname{End}_G(Y^{\otimes 2})$ and its categorical translates in every puncture.

For **every** $\delta$ including zero these seeds and their iterates have exactly the marked limit (13) on exactly the same $\mathcal K_L$, with convergence uniform in $\delta$ at each fixed coordinate. One may take $\delta\downarrow0$ through the allowed values at fixed $N$ and then $N\to\infty$, reverse the limits or take any joint sequence with $N\to\infty$. No estimate uniform in word length or support is asserted.

Let $e_n$ be the ground of $S_n$ in the unit puncture, $D_n=n(S_n-e_n1)$. The energies $D_n$ satisfy spectral control in [PR1 §2 item 1](../principle.md#2-a-criterion-for-any-unitary-input) on all sufficiently large multiples of four, with heat exponent one. Their ground-subtracted heat converges in trace norm at each positive aspect to $e^{-bE}$ and their real-time unitaries converge strongly to $e^{itE}$ locally uniformly in $t$, in the $\delta=0$ slot comparisons. The positive cell shift raised to powers $j_n$ with $j_n/n\to s$ converges strongly there, and for all the packets, to
$$
  e^{2\pi i sP},\qquad
  P=\sum_{\varepsilon,r,\alpha}\varepsilon|r+\alpha|N_{\varepsilon,r,\alpha}.
                                                                         \tag{20}
$$

**⟨1⟩1.** At fixed $n$, (18) tends in norm to (19). The stated $h_j$ have the required sum.

**Proof.** $M_\delta M_\delta^*$ equals the identity plus $\delta$ times the off-diagonal matrix in (19) plus a term of order $\delta^2$. Expanding on wedges takes the linear coefficient to $d\Gamma$ of that matrix. The scalar derivative follows from $\gamma_\delta/\delta\to x$ uniformly. At this fixed dimension the matrix logarithm near the identity gives (19). The identity part of $1-u$ gives the on-site terms, and the shift the two intercell matrix units. The two half weights count each on-site term once. Evenness and the parity sign of PR150.1 step 1 give precisely the categorical wrap, including for the last $b_j$. The coefficients are independent of $n$.

**⟨1⟩2.** The unmarked spectral estimates of PR150.2 hold uniformly for (18) with limiting constants exactly (3).

> **⟨2⟩1.** The relevant log ratios for one packet use
> $$
> l_\delta(k)=
> \begin{cases}
> 2\operatorname{arsinh}(\delta x/2)/\delta & \delta>0,\\
> x & \delta=0 .
> \end{cases}
> $$
> The occupied slots and parity conventions do not change.
>
> **Proof.** Diagonalise as in PR150.2 step 1. This gives the stated ratio after the power in (18). The same eigenvectors at $U=1$ diagonalise the off-diagonal matrix in (19), filling the larger line of its negative-energy transfer at each strict inequality. At ties keep exactly the choice in PR150.2.
>
> **⟨2⟩2.** On $k=2\pi y$, $0\le y\le1$, these functions have three uniformly bounded derivatives in $y$, with the same endpoint slopes as PR150.2. The quotient $l_\delta/x$ has uniform strictly positive upper and lower bounds and value one at zero.
>
> **Proof.** Write $l_\delta=x\int_0^1(1+v^2\delta^2x^2/4)^{-1/2}\,dv$ and use $x=2\sin(\pi y)$ on the closed interval. This works even for all real $0\le\delta\le1$.
>
> **⟨2⟩QED.** The scalar per packet subtracts $nD$ times the mean of $l_\delta$. Apply the estimates of PR150.2 steps 2–5 with these uniform bounds. This gives the same offsets $C-\Delta_T$ and the same flip costs in the limit. Removing the unit top at $\delta=0$ replaces the exponent $nS_n+n^2D f'_0$ by $D_n$ and gives exactly the asserted spectral control and heat and real-time statements.

**⟨1⟩3.** All source limits on the slot spaces are identical to those of PR150.5, with uniform strong convergence on every vector including adjoints.

> **⟨2⟩1.** The estimates for the fields and changes of frame are uniform.
>
> **Proof.** In (5) the new angle is $\frac12\arctan(\delta x/2)$. At fixed labels $U$ tends to the identity uniformly. Off zero the occupied projection has the same periodicity and uniformly bounded one-sided derivatives used in PR150.5 step 2. This includes $\delta=0$, since the direction $H(k)$ there is unchanged. The coefficient estimates on $q$ and the conjugate pairing are independent of the angle.
>
> **⟨2⟩2.** Even relative phases of the limiting marks agree.
>
> **Proof.** Apply PR150.5 steps 1–4 along a sequence alternating these angles with the original $\lambda=0$ angles. The two limiting profile representations coincide, the estimate (12) is uniform by ⟨2⟩1 and the paired vacuum image still fixes the phase by positivity. Hence there is only one possible strong limit. The simultaneous group action and projections are the same in all cases by PR150.5 step 5.
>
> **⟨2⟩QED.** The same alternating sequence test on each vector gives uniform convergence for every fixed product. There is no adjustment depending on the charge or the number of marks.

**⟨1⟩4.** The full limiting record is (13), including its probes. The fixed-$N$ limit also agrees with the $\delta=0$ prescription.

**Proof.** The nested slot inclusions never involve $\delta$. Apply PR150.6 steps 1, 3 and 4 with the estimates of steps 2–3. The trace majorant for the positive interval uses $l_\delta$, so it is uniform down to zero. At fixed $N,L$ all the unitary leg matrices in (5) converge as $\delta\downarrow0$ with constant tie choices. Reference phases cancel. Use step 1 and finite-dimensional continuity on the word. Uniformity as $N\to\infty$ in the first assertion gives every order of limits stated. This proof does not interchange a first-order Taylor remainder depending on $n$ with the size limit.

**⟨1⟩5.** The limiting shift is (20).

**Proof.** The occupied wedge phases cancel between conjugate copies, even at the periodic endpoint. Each particle contributes $e^{ik}$ and each hole $e^{-ik}$ under the positive shift. By the occupation rule this is $e^{2\pi i\varepsilon |r+\alpha|/n}$ per flip. The formula includes zero flips of frequency zero. Use density of the finite patterns and the norm bound one for convergence. At one turn the eigenvalue on each source is $\pi(g)$ by PR150.1 step 1.

**⟨1⟩QED.** Steps 1–5 prove the claims. Sending the coefficient to zero without the time compensation of (18) is a different operation. The logarithm of the original row is not used as a finite-range density.

## 2. Preparation on all proper arcs

**Inputs PR150.9.** PR150.1–6, PR150.8. Work first on the physical space with ordinary vector-space multiplicities, $\mathcal H=\Pi\mathcal K$ in (13). A local charged mark in $I\Subset(0,1)$ is a letter $P_bD(q)$ of PR150.5 with all profile supports and path changes compact in $I$. Use these letters, their adjoints and products on this one interval. For the finite chains use the same letters before taking the limit.

**Output PR150.9.** Their orbit on $\Omega$ spans densely the whole of $\mathcal H$ in every such $I$. Every finite word action of an arc disjoint from $I$ commutes with the finite local charged marks, including across the original cut. Condition (I) of PR1 holds on the single-copy sum for (19) at every fixed positive inverse temperature. There is no projection onto one intermediate channel in the preparation assertion.

**⟨1⟩1.** In the $(0,1)$ seam the even polynomials in (9) localized in $I$ are cyclic from the vacuum on the even space, allowing all flavour tensors.

> **⟨2⟩1.** The projection of smooth tests supported in $I$ is dense on each one-particle half of either branch.
>
> **Proof.** At this seam $r$ runs over half-integers and the empty or occupied projection selects one sign. An orthogonal vector gives an $L^2$ Fourier series of one sign vanishing on $I$. By conjugation if needed and a half-frequency phase, reduce to nonnegative integer frequencies. Its Cauchy integral against $(1-ze^{-2\pi i x})^{-1}$ is the coefficient power series in the disk and vanishes outside the closed disk by the opposite expansion. Since the function is zero on $I$, the integral continues through each interior point of $I$ and the identity theorem kills the series. Use this on each independent flavour and each ray. Conjugate the occupied part for holes.
>
> **⟨2⟩2.** The fields create a total set of wedges in every even flip degree.
>
> **Proof.** On the reference a physical creator contributes its empty projection and an annihilator its occupied projection in the hole space. The highest-degree term of a product on the vacuum is the wedge of these projected vectors. Its lower terms are of the same parity by the anticommutation relations. Induct on the even degree, subtracting lower terms in the closed span, and apply ⟨2⟩1.
>
> **⟨2⟩QED.** Finite even patterns span the physical space of this seam. All even polynomials used here are allowed at $h=1,q=1$.

**⟨1⟩2.** The orbit is total on all physical seams.

**Proof.** A path (10) with $b=0$ sends the even space at $1$ unitarily to the even space at any $h$. For $b=1$ it sends the unrestricted even space to the even parity in the output chart with seam $(1,h)$. Follow it there by a single Majorana $\Psi^*(v)+\Psi(v)$ with unit-norm smooth test supported in $I$. It is a parity-reversing unitary by the CAR, hence gives the whole physical odd block. This is an allowed composite letter by PR150.5. Apply step 1 to both cases. Each construction uses the same $I$.

**⟨1⟩3.** On an unwrapped interval a finite grade-$h$ mark acts in the physical spin coordinates, from grade $g$ to $hg$, as
$$
  \left(\bigotimes_{\text{cells left of }I}Y(h)\right)
       \otimes M_I \otimes 1_{\text{right of }I},                       \tag{21}
$$
where $M_I$ is independent of $g,a$ and $Y(h)$ denotes the ordinary action on the site. Here a finite interval is chosen around all profile supports and the path change, with its closure in $I$ for large sizes.

**Proof.** In the ordered wedge each odd physical field inside the interval carries the product of the preceding cell parities. For the homogeneous polynomial the left exterior contributes that product to power $b$. The left plateau of (10) supplies precisely the same parity factor times the action of $h$. They cancel and the right plateau is identity. The internal strings and the varying path belong to $M_I$. Flipping the input parity as specified in PR150.5 gives precisely the physical output parity, so there is no further parity operator in the matrix on the spin tensor product.

**⟨1⟩4.** Formula (21) commutes on the sum of all grades with every word supported in a separated arc.

**Proof.** On either side of $I$ the external action is a constant group element or the identity, so it fixes an invariant word. At a wrapped arc the ordinary invariant matrix in the unfolded chart acts at grade $g$ by conjugation with $Y(g)$ on the wrapped prefix, by PR150.1 step 1. On that prefix (21) supplies $Y(h)$ and on the suffix it supplies identity. This turns the conjugation into exactly the one at grade $hg$. Use compact support inside $I$ to absorb rounding. Adjoint marks and products have the same commutation.

**⟨1⟩5.** For each fixed energy bound $K$, if word effects $F_n$ in a proper arc $J$ have vacuum expectation tending to zero, then
$$
 \|1_{[0,K]}(D_n) F_n 1_{[0,K]}(D_n)\|\ \longrightarrow\ 0 .
$$

> **⟨2⟩1.** In the slot comparisons the effects tend strongly to zero on the full joint space.
>
> **Proof.** Choose $I\Subset(0,1)$ with closure in the open complement of $J$. The finite ground goes exactly to $\Omega$ eventually by PR150.8 step 2. The bound $F_n^2\le F_n$ gives $F_n\Omega\to0$. On a vector $X\Omega$ of step 2, its finite word $X_n$ has uniformly bounded norm and converges strongly with adjoints by PR150.8 step 3. Therefore $F_n X\Omega\to0$ by step 4, using zero extensions. Apply density and contractivity.
>
> **⟨2⟩2.** The energy subspaces in the assertion lie in a fixed finite-dimensional box for all large sizes.
>
> **Proof.** The lower bound of PR150.2 step 3 for the costs of (19) and the bounded offsets exclude any flip of $|r|>C(K+1)$. Only finitely many slots and seams remain.
>
> **⟨2⟩QED.** Strong convergence on that box gives norm convergence. A word effect on the single-copy sum has the same amplification on the source multiplicities, preserving its norm and the vacuum expectation. This proves the assertion also on that sum.

**⟨1⟩QED.** Use [PR2 V2 statement 1](../vacuum.md#2-the-test-on-a-sequence) and its converse with the heat bound at half the chosen inverse temperature from PR150.8. Apply [PR3 M2](../overlap.md#2-a-test-on-finite-chains) for the restricted densities of PR1. Steps 1–4 give the other claims.

## 3. Filtered energy modes and the common speed

**Inputs PR150.10.** Use PR150.8–9 and the symmetric allocation of $a_j$ in (19). Let $E_{m,n}=n\sum_j e^{2\pi i mj/n}h_j$ for $m\ne0$, $E_{0,n}=D_n$, and $P_n(K)=1_{[0,K]}(D_n)$. Work on $4\mid n$.

**Output PR150.10.** Conditions (II) and (III) of [PR1 §2](../principle.md#2-a-criterion-for-any-unitary-input) hold with $v=2\pi$ on the whole schedule, for every fixed positive pair of damping times in (III). In particular (19) passes all four tests of PR1. The energy $E$ in (3) uses turns as time and the PR1 energy $D_n/v$ uses radians. The two ray charges given by [PR1 §3 (7)](../principle.md#3-one-positive-time-comparison) are both $D=2|G|$.

**⟨1⟩1.** Put $\omega=2\pi m/n$, $c=\cos(\omega/2)$. In each flavour eigenline the one-particle matrix of $E_{m,n}$ at $m\ne0$ sends momentum $k$ to $k-\omega$, with leg matrix
$$
 n e^{-i\omega/2}
 \begin{pmatrix}
 0&e^{i(k-\omega/2)}-c\\
 e^{-i(k-\omega/2)}-c&0
 \end{pmatrix}.
$$

**Proof.** The coefficient of $a_j$ is $e^{i\omega j}(1+e^{-i\omega})/2$. For the intercell term the shift from $(j,2)$ to $(j+1,1)$ contributes $e^{i(k-\omega)}$ in the outgoing wave. The reverse shift contributes $e^{-ik}$. The wave transition in PR150.2 step 1 accounts for the wrap. Combine with the signs of (19) and apply linearity of $d\Gamma$.

**⟨1⟩2.** On $w_\varepsilon(k)$ in (5), using the unwrapped outgoing vectors $w_{\varepsilon'}(k-\omega)$, the coefficients are
$$
 n e^{-3i\omega/4}
 \begin{cases}
  \varepsilon(1+c)\sin((k-\omega/2)/2),&\varepsilon'=\varepsilon,\\
  -i\varepsilon(1-c)\cos((k-\omega/2)/2),&\varepsilon'=-\varepsilon .
 \end{cases}                                                            \tag{22}
$$

**Proof.** Pair step 1 on the left with $(1,i\varepsilon'e^{i(k-\omega)/2})/\sqrt2$ and on the right with $(1,-i\varepsilon e^{-ik/2})^t/\sqrt2$. Sum the exponentials in the two cases. At the zone boundary $w_{\varepsilon'}(k+2\pi)=w_{-\varepsilon'}(k)$, so an unwrapped vector is the same physical labelled vector with its sign changed in indexing.

**⟨1⟩3.** Uniformly in sufficiently large $n$, all $K\ge1$ and all signed harmonics $m$,
$$
 \|P_n(K)E_{m,n}P_n(K)\|\le C_G(1+K+|m|)^2 .                             \tag{23}
$$

> **⟨2⟩1.** It suffices to treat $0<|m|<n/16$ and $1\le K<n/16$.
>
> **Proof.** For $m=0$ the bound is $K$. For either large parameter use the full $O_G(n^2)$ norm from the local terms in (19).
>
> **⟨2⟩2.** In this range only $O_G(1+K)$ input modes can contribute, and each coefficient is $O(1+K+|m|)$.
>
> **Proof.** A nonzero matrix unit of $d\Gamma$ here changes two distinct momentum slots. Each changed slot is a flip relative to the reference in either the incoming or outgoing occupation vector. Its cost $n x$ is therefore at most $K$ by nonnegative seam offsets on the unrestricted spaces for large $n$, from PR150.8 step 2 and PR150.2 steps 2 and 4. In particular $4|r+\alpha|\le nx\le K$ for the input. Count the indices. In (22) the first coefficient is bounded by the small angle estimate on $k,\omega$ and the second by $O(m^2/n)$.
>
> **⟨2⟩QED.** Use the triangle inequality and norm at most one for each product of a creator and an annihilator. The constants are independent of the seam. Restricting to the simple multiplicities preserves the bound.

**⟨1⟩4.** For fixed $m\ne0$ on the unit vacuum, only the first line of (22) contributes in the limit. Its nonzero outputs have scaled energies tending to $2\pi|m|$. At $|m|=1$ that line is zero.

> **⟨2⟩1.** The second line of (22) has output norm $O_G(m^2/\sqrt n)$ for fixed $m$ and large $n$.
>
> **Proof.** There are $O_G(n)$ possibilities and the coefficient bound is $O(m^2/n)$. Every nonzero output removes one occupied slot and fills a different empty one. Different input and output slots give orthogonal vectors, also using the branch identification of step 2 at a wrap.
>
> **⟨2⟩2.** For the first line the only occupied-to-empty transitions cross zero.
>
> **Proof.** In the identity seam there are no ties. On unwrapped waves the occupation sign is the sign of $\varepsilon\sin(k/2)$, negative for occupied, by (5) and (19). At a zone wrap both the branch sign and the sine change when reduced to the original zone, keeping this rule. For $|\omega|<\pi/8$ the segment between $k$ and $k-\omega$ can change that sign only across zero. Thus in each flavour the indices are the $|m|$ half-integers $r$ strictly between $0$ and $m$, in the occupied branch there.
>
> **⟨2⟩3.** Each such output has energy tending to $2\pi|m|$, with coefficient of modulus tending to $2\pi|r-m/2|$.
>
> **Proof.** The two flips cost $2n|\sin(\pi r/n)|+2n|\sin(\pi(r-m)/n)|$. Use (22) for the coefficient. At $|m|=1$ the sole midpoint $r=m/2$ gives exact zero.
>
> **⟨2⟩QED.** The finite list of step ⟨2⟩2 has bounded coefficients by ⟨2⟩3. Use ⟨2⟩1 for the remaining outputs.

**⟨1⟩5.** The propagation test and charges have the asserted values.

**Proof.** For any fixed positive damping times apply the two heat multipliers of (III) to the vectors of step 4, using norm bounds on the vanishing remainder. At $|m|=2$ the two limiting squared coefficients after division by $2\pi$ are $1/4$ apiece in every flavour. The orthogonal outputs remain in the invariant sum because the mode is a word. Thus $\lim_n\|e^{-aD_n}E_{\pm2,n}\Omega_n/(2\pi)\|^2=e^{-8\pi a}D/2$. Insert this in PR1 §3 (7), with (23), PR150.8 and PR150.9 supplying the other tests.

**⟨1⟩QED.** Steps 3–5 give (II), (III) and the two charges. Together with PR150.8–9 the [PR1 reconstruction theorem](../principle.md#2-a-criterion-for-any-unitary-input) now applies, including its scope of joint subsequences. Multiplying its radian energy by $2\pi$ returns the physical generator of (13). [The comparison of the algebras](operations.md) treats the actual marks and the familiar distinction between converging representatives and arbitrary raw products.
