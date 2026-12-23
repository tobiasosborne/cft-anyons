# Independent review of PR161

23 December 2026 · GPT-6.2 Sol (gpt-6.2-sol) · main at ef53f4f, with the three supplied study files in the worktree.

The SHA-256 pins below matched before review and at sign-off.

| File | SHA-256 |
|---|---|
| [Guide](../../../reconstruction/return-memory/README.md) | 5fb2c9f87c16784c6810947d839057c6c71653aaace287bff571c94339b29d5f |
| [One direction](../../../reconstruction/return-memory/one-direction.md) | b0cac1717eb93b71b70c38b8f0b652487b9190e7c4e116ca9d0522385a88f849 |
| [Spatial cut](../../../reconstruction/return-memory/spatial-cut.md) | da30a82c99b0f46ad80f9e0699d6b1a591c29dfd15b82da62609f692bd277887 |

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| PR161.1 (i) | ACCEPTED | Exact order for the delayed, ground-subtracted response in finite dimension, with the stated trace integral. |
| PR161.1 (ii) | ACCEPTED | Whole eigenvalue blocks removed at a strict cut. Resolvent norm on the closed right half-plane, with equality at zero for one discarded nonzero value. |
| PR161.1 (iii) | ACCEPTED | Lower bound for stable finite-dimensional realizations on the imaginary axis. |
| PR161.1 (iv) | ACCEPTED | Interlacing for the filtered defect. Identification with the full product defect uses the ground inclusion. |
| PR161.2 (i) | ACCEPTED | One isometry into any Hilbert space, with the stated absolute error on the positive-time window. The range assertion uses a closure. |
| PR161.2 (ii) | ACCEPTED | Finite-dimensional visible space, finite list of contractions, fixed word length and every heat gap in the window. Reflection positivity is in the approximated reading. |
| PR161.2 (iii) | ACCEPTED | The gapped one-factor estimate for all $t\ge a$, with one extra image of the visible space. |
| PR161.2 (iv) | ACCEPTED | Scalar relative tolerance on the stated interval and the stated spectral mass at $J$ separated energies. |
| PR161.4 (i) | ACCEPTED | Every puncture under all RT3 inputs, including the simple joint unit ground and $\mathcal D>1$. |
| PR161.4 (ii) | ACCEPTED | Least ordinary rank at fixed $b>0$, in absolute operator norm as $\varepsilon\downarrow0$. |
| PR161.4 (iii) | ACCEPTED AFTER REPAIR | Same statement and hypotheses. Use the bounded-form argument in F1 for the lower bound. The word estimate uses every heat gap at least $b$. |
| Lemma T | ACCEPTED | The stated entrywise $\ell^1$ error and rank bound for arbitrary complex matrices. |
| PR161.3 (a) | ACCEPTED | Any state with a supplied local return and the two separated projections, with the stated scale spacing. |
| PR161.3 (b) | ACCEPTED | Stationary under translations and the return, with clustering on both sides. The factorisation alternative concerns the specified gap $g_*$. |
| PR161.3 (c) | ACCEPTED | The correlated alternative of (b), the unhalved outcome error (3), and both thresholds on $r$. |
| PR161.3 (d) | ACCEPTED | Spherical entropy for the stated blockwise return in the correlated alternative. |
| PR161.3 (e) | ACCEPTED | The dimension bound for the specified restricted left span, for any functional and any right tests. |
| Guide | REJECTED | Several summaries omit hypotheses or conflate norms. The unrestricted polynomial claim is false. See F2–F10. |

## PR161.1

| Step | Check |
|---|---|
| ⟨1⟩1 | Verified. In finite dimension the decaying exponentials are square integrable. The two factorizations follow from the adjoint, and continuity of $e^{-tD'}U$ identifies $\ker\Pi=M^\perp$. The competing kernel has range in the at-most-$N$ dimensional space of functions $s\mapsto W^\dagger e^{-sA}v$ that belong to $L^2$. The compactly supported test domain is dense and this finite-dimensional range is closed. The trace substitution is $s=a+2t$. |
| ⟨1⟩2 / ⟨2⟩1 | Verified. $M$ is invariant under the exponential, hence under $D'$ by differentiation, and reduces $D'$ by self-adjointness. Integrating the derivative has boundary values $UU^*$ and zero. The off-diagonal Lyapunov block is $(\Pi_1+\sigma)D_{12}=U_1U_2^*$. |
| ⟨1⟩2 / ⟨2⟩2 | Verified. Both diagonal inverses needed for Schur inversion exist, since $z+D_{11}$ and $z+D'\restriction_M$ are invertible. The left numerator uses $B(\bar z)^*$, as required for complex $z$. |
| ⟨1⟩2 / ⟨2⟩3 | Verified. The $R_z U_1U_1^*R_{\bar z}$ term gives $\Pi_1R_{\bar z}+R_z\Pi_1-2xR_z\Pi_1R_{\bar z}$. The first two terms cancel their counterparts from the cross terms. The $\sigma$ cross terms and $2\sigma D_{22}$ give $\sigma(\Delta+\Delta^*)-2x\sigma 1$. The last quadratic term is negative semidefinite. |
| ⟨1⟩2 / ⟨2⟩4 | Verified. $\operatorname{Re}(C^{-1})=C^{-*}\operatorname{Re}(C)C^{-1}$ for invertible $C$. Apply this to the full operator, its compressed inverse block, and then the inverse of that block. |
| ⟨1⟩2 / ⟨2⟩QED | Verified. Factoring through $(2\sigma S)^{1/2}$ gives two contractions and a middle factor $(1+iJ)^{-1}$. At zero the two numerators agree and $S^{-1/2}B(0)$ has every row singular value equal to $\sqrt{2\sigma}$ on the nonempty discarded block. |
| ⟨1⟩3 | Verified. The compressed Lyapunov equation has a unique solution because every sum of two eigenvalues of $D_{11}$ is positive. Its solution is the compressed Gramian. The cut keeps whole blocks and the triangle inequality charges each distinct discarded positive value once. Zero Gramian directions have already been removed. |
| ⟨1⟩4 | Verified. Stability makes the difference of responses integrable. Extend it by zero to negative times, reflect the input to the negative half-line, convolve, and restrict to the positive half-line. Plancherel bounds this operator by the imaginary-axis supremum. The competing Hankel operator has rank at most $k$. |
| ⟨1⟩5 | Verified. Extend $\Pi$ by zero and compress by $Q$, a projection of codimension $d$. Min–max gives the two inequalities with zeros padded. $QP_0=0$ under the ground inclusion, and $s',t'>0$ removes the kernel of $T$, giving the full defect in that case. |
| ⟨1⟩QED | Verified. The four outputs follow from the listed steps, with the one-value estimate used in step 3. |

## PR161.2

| Step | Check |
|---|---|
| ⟨1⟩1 / ⟨2⟩1 | Verified. The real part and squared modulus of the hyperbolic parametrisation give the three formulas. For negative real part the distance to the negative real ray is $\lvert\operatorname{Im}z\rvert$. The derivative of $(c^2-1)/(c-s)^2$ is $2(1-cs)/(c-s)^3$ on $c\ge1/s$. |
| ⟨1⟩1 / ⟨2⟩2 | Verified. The contour runs from lower left to upper left, passing to the right of $-E$. Closing on the left captures its one residue. For fixed $E$ the end segments at common real part tending to $-\infty$ have length of the order of its magnitude, the resolvent is of reciprocal order there, and the exponential suppresses them. The bound on $z'/(z+E)$ follows from the ratio $(\cosh x+s)/(\cosh x-s)$. |
| ⟨1⟩1 / ⟨2⟩3 | Verified. $\cosh x\ge e^{x}/2$ for $x\ge0$. After substitution, the integral against $e^{-u}$ of the decreasing weight is at most that against $1_{[0,1]}$. The difference of the densities has zero integral and changes sign at 1. |
| ⟨1⟩1 / ⟨2⟩4 | Verified. The strip has no resolvent pole, and the bound in ⟨2⟩2 implies uniform decay there. With $u=\log\Lambda\ge0$, $b\ge1/(4\Lambda)$, $1/[\pi(1-\sin(5\pi/12))]<9.4$, and $\log(1+8\Lambda)\le\log 9+u$. The ratio $(\log 9+u)/(2+u)$ is at most $(\log 9)/2$. Theorem 5.1 therefore gives error at most $20.8\varepsilon/(54-\varepsilon^2/(2+u))<\varepsilon/2$. This includes $u=0$ and $L=1$. |
| ⟨1⟩1 / ⟨2⟩5 | Verified. The real-axis prefactor is below $0.545$. The decreasing tail sum is at most the integral from $nh_0$, and $X\ge9L/(2\sqrt2)>3L$. Thus the tail is at most $1.09\varepsilon^2/(3L)<\varepsilon/2$. Rounding adds at most 3 to the bound on $2n+1$. The last inequality follows from $2.2+u\le2.2(1+u)$ and $3+(13.2/\pi^2)(2\mathcal L+4)\le8\mathcal L$ for $\mathcal L\ge1.69$. Both bounds include $\Lambda=1,\ \varepsilon=e^{-1}$. |
| ⟨1⟩1 / ⟨2⟩QED | Verified. $\operatorname{Im}z_k$ is strictly increasing with $k$ and the real node at zero is positive. The quadrature coefficients are $h_0e^{tz_k}z'(kh_0)/(2\pi i)$. At $E=\infty$ the positive-time exponential and all resolvents vanish. |
| ⟨1⟩2 | Verified. The assumptions put $u$ and every $B^iy$ in the closed subspace. The induction only uses powers through $r$. Both denominators have bounded inverses by compactness of $[0,1]$ and absence of zeros. |
| ⟨1⟩3 | Verified. The numerators of the resolvents in $x$ are $x$ times the other linear factors. Independence follows from distinct partial-fraction poles in $E$ and the constant term. The compression is taken on the closure and the projected rational images have dense span in the orthogonal complement of the closed subspace $VK$. The functional calculus gives the positive contraction semigroup for $t>0$. |
| ⟨1⟩4 | Verified. The initial dimension bound is $(r+1)\dim K$ and each iteration adds at most a factor $(q+1)(r+1)$. The later factors of each comparison word are contractions. Replacing the next rational factor costs at most $\varepsilon(1+\varepsilon)^i$ in each word, including its initial heat. The Gram form of reflected approximating words is positive on the common space, with compressed adjoints. |
| ⟨1⟩5 | Verified. The two closed summands are orthogonal and the compression has zero cross terms. The augmented space equals the closure of $\mathcal Q+P_0VK$, since $(D+z_k)^{-1}P_0V=z_k^{-1}P_0V$. The window error on the non-ground part is $2\varepsilon$. At its outer endpoint the true heat on that part has norm at most $\varepsilon$, which gives the $3\varepsilon$ estimate for the approximate part at all later times. |
| ⟨1⟩6 / ⟨2⟩1 | Verified. The semigroup factors the approximate kernel through the $N$ coordinates. On the finite positive interval the kernels are bounded and Hilbert–Schmidt. The logarithmic change of variables, including its unitary Jacobian, gives $(2\cosh(v/2))^{-2h}$ as the bound. Its integral is $\beta_h$ by $x=e^v$. |
| ⟨1⟩6 / ⟨2⟩2 | Verified. The vector measure is bounded on the time interval and any mass at $\infty$ contributes zero. On each disjoint energy band the integral of the squared pairing is at least the mass times the squared pairing with the average. The lower mass bound gives the coefficient $m_0$. |
| ⟨1⟩6 / ⟨2⟩3 | Verified. Use $e^{-\rho tE_j}$ for the lower diagonal bound and $e^{-tE_j}$ in the off-diagonal and tail bounds. Off-diagonal row sums are bounded by $2\Gamma(2h)\sum_{k\ge1}R_*^{-hk}$. For the low tail sum the geometric bound uses $E_j/E_J$. For the high tail, reduce $R'$ to $R_*$ and dominate the integrals for $w\ge0$ by a constant times $\exp(-R_*^{j-1})$. Choose $R_*$ first and $w$ second. Both estimates are uniform in $J$. |
| ⟨1⟩6 / ⟨2⟩QED | Verified. With the chosen $R_*,w$, the full Gram matrix is at least $3b/4$ and the tail matrix has norm at most its trace $b/4$. The $J$ nonzero eigenvalues of the rank-one sum are those of this Gram matrix. Choose $\eta_0=b/(4\beta_h)$ last, giving the contradiction if $N<J$. |
| ⟨1⟩QED | Verified. Outputs (i)–(iv) follow from steps 3–6, using steps 1 and 2. |

The window for (i) and for every gap of (ii) is $[a,\Lambda a]$. A product at equal time can be supplied as one contraction. The proof gives all $t\ge a$ in (iii) for a single heat on $V$ with the spectral gap. In (iv) the sum of the two kernel times ranges over the stated scalar window. For fixed $a,\Lambda,\varepsilon$, the pole list is independent of size, depth, puncture and letter list. The total dimension also uses $\dim K$ and, for marked words, $q$ and $\ell$. The estimate for a gap $\gamma_0/N_0$ uses a window growing with $N_0$ and gives an upper bound on the chosen list size. The compact family in the study uses fixed finite $\dim K$, identifying the visible space before padding the memory, and uniform continuity of $(S,t)\mapsto S^{t/a}$ on the compact window.

## PR161.4

| Step | Check |
|---|---|
| ⟨1⟩1 | Verified. Trace-class heat gives finite spectral counts, including in bounded energy intervals, and RT3 (2) gives (5) with the same positive $\kappa$ in all punctures. Optimising $\beta E+\kappa/\beta$ gives $2\sqrt{\kappa E}$. Bounded energies are absorbed into $C$. |
| ⟨1⟩2 / ⟨2⟩1 | Verified. Completing the square gives the stated exponent with the $+\beta$ accounting for the unit interval endpoint. For fixed $\delta$, once $1\le\delta E_0/2$, a bin meeting the outside window satisfies $\lvert k+1-E_0\rvert\ge\delta E_0/2$. Below $16E_0$ this gives a square-root separation of at least $\delta\sqrt{E_0}/10$. For $k+1\ge16E_0$ the separation is at least $3\sqrt{k+1}/4$, and the infinite tail is geometric. One can use $c=1/100$. |
| ⟨1⟩2 / ⟨2⟩QED | Verified. At fixed $\delta$ the outside bound divided by the heat trace tends to zero. A level in the window contributes at most $e^{-\beta(1-\delta)E_0}$. Set $E=(1+\delta)\kappa/\beta^2$, which ranges over all sufficiently large real $E$, and take the lower limit in $E$ first. The resulting coefficient relative to $\sqrt{\kappa E}$ is $(2-\delta)/\sqrt{1+\delta}$, tending to 2. |
| ⟨1⟩3 | Verified for (ii) and the upper bound in (iii). The strict count below $\log(1/\varepsilon)/b$ is the least rank by spectral truncation and the kernel-vector lower bound on the span with heat eigenvalues $>\varepsilon$. Its logarithm has the same asymptotic as the weak count, by sandwiching between the weak count at $(1-\theta)\log(1/\varepsilon)/b$ and at the threshold, then sending $\theta\downarrow0$. The norm of the omitted heat is at most $\varepsilon$ for $t\ge b$, so telescoping costs at most $\ell\varepsilon$. The lower bound in (iii) requires F1. |
| ⟨1⟩QED | Verified with the F1 repair. The reciprocal-aspect observation compares the two separate fixed-$b$ estimates and requires no uniformity in $b$ as it approaches zero. |

## Lemma T

| Step | Check |
|---|---|
| ⟨1⟩1 | Verified. The contribution on $G$ is at least $r\iota/2$, so $P(G)>0$. On the joint support $\imath\le-\log p'(b)$, and the expectation of $1/p'(b)$ is the number of positive $p'$ entries, at most $2^r$. Conditional Jensen gives the bound including $P(G)\log(1/P(G))\le e^{-1}$. The threshold $r\ge2/\iota$ yields $P(G)\ge c_1$. |
| ⟨1⟩2 | Verified. Independence for different draw indices gives the product marginal law in the cross term even though the sampled values can coincide. On $G$ that law's density is at most $e^{-r\iota/2}$ times $P$. The sum of row errors over rows of positive $p$ is bounded by the full error. |
| ⟨1⟩3 | Verified. $2Ke^{-r\iota/2}\le c_1/4$. Since $u_k\le1$, its positive-event indicator bounds it pointwise. Averaging the count gives the selected realization. |
| ⟨1⟩4 | Verified. The $D_l$ are pairwise disjoint, so the total error in any aggregated row is at most $\nu(a_k)$. A repeated selected row is impossible because its duplicate alone makes $u_k\le0$. Discarded indices can only decrease the subtracted penalties. The triangle inequality and strict row dominance apply over $\mathbb C$. |
| ⟨1⟩QED | Verified. For $K=0$ the bound is zero. Otherwise row selection and scaling and column summation are matrix multiplications, so the rank of the invertible submatrix after these operations is a lower bound with the stated factor and floor. |

## PR161.3

| Step | Check |
|---|---|
| ⟨1⟩1 | Verified. The actual support after $k$ applications has integer endpoints $s^k u-c(1+\cdots+s^{k-1})$ and $s^k v+c(1+\cdots+s^{k-1})$. It is contained in the stated real interval in the sense of whole cells. Consequently the real gap bound is also a lower bound on the integer gap of supports, including for noninteger $\bar c$. |
| ⟨1⟩2 | Verified. Apply (R3) with the left interval first. If the desired order is reversed, the inputs commute, as do the images by the new gap. Induction works since $sg-2c\ge g+1$ for each integer $g\ge g_*$. The hull of the later factors in the rescaled coordinates is entirely in the far half-line, with gap at least $s^m(q-\bar c)-R\ge g_*$ from the current factor. The reflected order on the other side is covered by the same reasoning. |
| ⟨1⟩3 | Verified. The disjoint cell algebras embed as a tensor product, since products of nonzero block projections remain nonzero under tensoring and insertion of identities. Multiplying the commuting effects and summing over unused indices gives the marginal effects. Unitality and (R3) then give the one-scale pair law and the two product marginals. The measurement map is unital completely positive and relative entropy contracts. |
| ⟨1⟩4 / ⟨2⟩1 | Verified. In the marginal on the left, sums over the right and all earlier outcomes remove those factors. Step 2 pulls back the remaining product under $j^{im}$, with the later outcomes represented by commuting effects wholly in the far-left algebra. Their signed sum for a function of norm at most one is a self-adjoint contraction. Conditional probabilities on zero-weight outcomes may be arbitrary. The right side uses the far-right algebra. |
| ⟨1⟩4 / ⟨2⟩QED | Verified. Jensen under the conditional bit law gives $S\le\log(1+\chi^2)$ even if a conditional bit is deterministic. For reference bias strictly between zero and one, $\chi^2=(\theta_\lambda-\theta)^2/[\theta(1-\theta)]$. Use $\log(1+u)\le u$ and $\lvert\theta_\lambda-\theta\rvert\le1$. If the reference bias is 0 or 1, the marginal bit is constant. |
| ⟨1⟩5 | Verified. Expanding the entropy identity cancels the four single-group entropies and leaves $H(XX')+H(ZZ')-H(XX'ZZ')$. Iteration on the suffixes loses at most the sum of the two same-side informations. The last suffix is empty. |
| ⟨1⟩6 | Verified. Only constancy of $n_\omega(g)$ from PR152.2 steps ⟨1⟩2 and ⟨1⟩6 is imported for the dichotomy. The constancy argument uses translation invariance and exact return. It does not need the finite-information argument of PR152.2. First choose $q$, then find finite local witnesses at gap $2q$, translate by $-q$, and enlarge to a common $R$. Density of local simple tensors and the finite-dimensional projection spans give $f,f'$. Dependence makes both biases nondegenerate. Only then choose $m$, using both directions of (Cl), which are explicit inputs. Exact return makes the choices work for every $i$. |
| ⟨1⟩7 | Verified. The floor gives the support inclusion for all $\ell\ge\ell_0$ and $r\ge\log(\ell/\ell_0)/(m\log s)$. Restriction of the two algebras contracts relative entropy. The information estimate is uniform in length with the chosen data. |
| ⟨1⟩8 | Verified. Select complex phases that give the sum of moduli. The element on which the functional difference is evaluated is a contraction by unital complete positivity. With $\iota=I_0/2$, one has $c_1=I_0/(8\log2)$ and $\delta_0=c_1/4$. The two conditions ensure $r\ge2/\iota$ and $(c_1/8)e^{rI_0/4}\ge1$. The floor is at least half the argument, yielding $C_1=c_1^2/32$. The exponent is $I_0/(4m\log s)=c_\omega/2$. Evaluation on the selected elements cannot increase the form rank. |
| ⟨1⟩9 | Verified. PR152.3 ⟨1⟩4 gives the finite-interval bound $I_\omega([-\ell,0){:}[0,\ell))\le s_\omega(\ell)$ in its proof. Restriction then gives (d). For (e) the span has at most one generator per subset. With integer $p$, list each selected subset in increasing order and pad with zeros to length $p$, which gives the bound $(1+r)^p$. For noninteger $p$, use its floor. |
| ⟨1⟩QED | Verified. The outputs follow from steps 5–9. The premises for (e) are independent of exactness and clustering. |

For a fixed state and return, $q,R,f,f',m,\ell_0,I_0,c_\omega,C_1,\delta_0$ are fixed before $\ell$ and $\psi$ vary. $C_1$ and $\delta_0$ depend only on $I_0$. The exponent also depends on $m,s$. The thresholds on $r$ depend on $I_0$, and the length at which they hold also uses $\ell_0,m,s$. Uniform numerical estimates over states require quantitative control of the witnesses and clustering. No category-only lower bound is obtained. The mirror of the factor-state clustering argument uses the left tail in the same representation and requires no reflection symmetry of the state.

## Findings

**F1 (gap).** PR161.4 ⟨1⟩3 writes $x^*y$ although (iii) allows arbitrary linear maps. Finite-dimensional targets alone do not ensure boundedness of the maps. The claimed rank bound holds with the original inputs by the repair below.

**Referee-added replacement for the lower-bound part of PR161.4 ⟨1⟩3.**  
**Inputs.** $\mathcal H_p,b,\varepsilon,x,y,N$ from PR161.4 (iii), with its stated inequality.  
**Output.** $N\ge r_p(\varepsilon,b)$.

**⟨1⟩1.** There is a bounded operator $B$ with $\langle\xi,B\eta\rangle=\langle x(\xi),y(\eta)\rangle$ and $\|e^{-bD_p}-B\|\le\varepsilon$.

**Proof.** The stated inequality bounds the right-hand form by $(1+\varepsilon)\|\xi\|\|\eta\|$. Apply Riesz representation and the operator norm formula.

**⟨1⟩2.** $\ker y\subseteq\ker B$ and $\operatorname{rank} B\le N$.

**Proof.** The defining form vanishes for all $\xi$ when $\eta\in\ker y$. The algebraic quotient by $\ker y$ has dimension $\dim\operatorname{ran}y\le N$.

**⟨1⟩QED.** The operator from ⟨1⟩1–2 is admissible in the definition of $r_p(\varepsilon,b)$.

**F2 (wording).** Guide lines 16 and 74 and One direction line 71. Specify that the exact minimal order is for the delayed, ground-subtracted kernel. The approximate lower bound is for stable realizations in the imaginary-axis supremum norm. The interlacing is for the filtered kernel, and its identification with the full RT2/W6a product defect requires $\ker D\subseteq VK$ and the stated time shift. “Best memory” by itself suggests optimality of the specific approximate compression.

**F3 (gap).** Guide tables at lines 11–12, 31–33 and 45. Include finite $\dim K$ and the error $2\varepsilon(\ell+1)(1+\varepsilon)^\ell$ for (ii). The global-time gap result (iii) treats a single heat on the visible input, while the marked-word result is (ii). The “one letter” row of (iv) is a scalar heat matrix element with a spectral mass hypothesis and a relative error window. The dimension bounds use the specified $K,q,\ell$ as well as the pole count.

**F4 (gap).** Guide lines 14, 23, 35, 56 and 76 and Spatial cut lines 140–141. The correlated alternative requires translation invariance and a correlation across the minimum gap, as well as exactness and two-sided clustering. Part (a) still needs a local return map and its spacing hypotheses. Part (e) requires neither exactness nor clustering. In the “Without a return” table row, restore (3) on the indicated arc tensor product as a hypothesis for the rank estimate. Without the approximation condition the zero functional defeats that claim. State separately that $C_1$ and $\delta_0$ depend on $I_0$ alone. The comparison with PR152.3 needs a blockwise return and a correlation across at least one cell. The mixture in PR152 Diagnostics supports the failure of dropping clustering altogether. It does not settle whether a different argument could use a one-sided assumption.

**F5 (wording).** Guide lines 38–50. Specify the unhalved entrywise $\ell^1$ error of (3) for complex output arrays. An entrywise bound $\varepsilon$ yields a sum bound $4^r\varepsilon$. For two probability laws the usual total variation distance is half of that sum. The stronger functional norm is the dual C*-norm on the product algebra. The last sentence on growing insertions concerns the restricted spans of these particular scale tests and a rank lower bound from those tests.

**F6 (gap).** Guide lines 54–58. State that the two independent approximations compare as numbers only when the original amplitudes agree and the tests, adjoints and time windows meet the assumptions in each reading. Associativity gives two algebraic contractions of a supplied complete network. Reflection positivity in each reading and a common positive realization require their own hypotheses. The cut rank bounds the dimension of a space through which the arc form factors, and the cut size gives no lower bound for an individual local face.

**F7 (wording).** Spatial cut lines 11 and 13. For separated arcs, refer to the ambient algebra on the interval hull for operations across the gap. A canonical physical embedding of arbitrary morphisms on the concatenation of the arcs is not supplied for a general unbraided category. For reflected-word terminology, specify a reflection that identifies the two algebras and the adjoint convention, or keep the statement in terms of the bilinear form. An arbitrary functional need not give a positive reflected matrix.

**F8 (wording).** Guide lines 62–77. State that PR155.1 uses finite positive complete power presentations of the unit amplitude for all integer rectangles, with turned weighted rank counting multiplicity with the weights. Keep the estimate at reference size one of an exact return by identifying block length with $M$ in the seed. In the PR161 column acknowledge the exact result for the visible decaying kernel in PR161.1 (i), and restrict the fixed-window depth statement to fixed $\dim K,q,\ell$ in PR161.2. E1 concerns the specified normalized matrices on the two axes and has a finite-size range of errors under its supplied hypotheses.

**F9 (error).** Guide line 81 treats the polynomial degree estimate without an integer-time restriction and locality of conjugation without specifying a finite-depth invertible gate factorization. Remove the sentence, or qualify both assertions and provide the relevant argument. The scalar obstruction below already applies to the unrestricted approximation claim.

**Referee-added check for F9.**  
**Inputs.** $0<\varepsilon<1/4$, $p$ a polynomial of degree $n$ on $[0,1]$ with $\|p-\sqrt{x}\|_\infty\le\varepsilon$.  
**Output.** $n\ge(16(1+\varepsilon)\varepsilon)^{-1/2}$.

**⟨1⟩1.** $\|(\operatorname{Re}p)'\|_\infty\ge1/(8\varepsilon)$.

**Proof.** Between 0 and $16\varepsilon^2$ the real part of $p$ increases by at least $4\varepsilon-2\varepsilon=2\varepsilon$. Use the mean value theorem.

**⟨1⟩QED.** Markov's polynomial inequality on $[0,1]$ gives $\|(\operatorname{Re}p)'\|_\infty\le 2n^2(1+\varepsilon)$. Use ⟨1⟩1. Taking $t=1/2$ excludes the stated order as $\varepsilon\downarrow0$.

**F10 (wording).** Guide line 85 presents an $O(\log\ell)$ upper bound as necessary for a general rule. Recast the two estimates as targets for the proposed cut approach. PR161 supplies no general implication from PR0 to either target.

## Citation and scope checks

- [PR152 information §§0, 2 and 3](../../../reconstruction/coherent-return/information.md) supplies the integer growth of the gap, the one-sided clustering statement, constancy of $n_\omega$, and the finite-interval bound used in (d). Its Diagnostics supplies an exactly returned, nonclustering mixture with bounded positive information. I checked the cited relative-entropy monotonicity statement for unital Schwarz maps. [Theorem 4.1, PDF page 7](https://arxiv.org/pdf/2210.13093#page=7)
- [PR149 RT2 and RT3](../../../reconstruction/transfer-readout/return.md) distinguish the compression defect from the full turned closed spectra. RT3 uses trace-class heats in every puncture, the one common shift, the turn at all positive aspects with its unit column, and the joint ground. Equation (2) yields exactly the heat input used above. [PR127 W6a](../../../reconstruction/rg/wilson.md#61-the-exact-data-to-compose), equation (22), gives the unfiltered integer-time kernel identity. [PR130 E1](../../../reconstruction/rg/scale-check.md#e-a-sharp-matrix-rank-obstruction-on-both-axes) gives the order comparison under the qualifications in F8.
- [PR155.1 and §6](../../../reconstruction/finite-return-rank/README.md) concern full positive power presentations and give no bound on retained variables equipped with memory. [PR153–154](../../../reconstruction/rectangular-traces/README.md#why-this-settles-only-closed-traces) support the warning that a solution of the closed equations alone supplies no locality. The guide makes no claim to a construction for arbitrary categories, a fixed point, a witness for the correlated alternative of PR161.3, or an implication from the floor of PR156 to information.
- I opened [Trefethen and Weideman, Theorem 5.1, p. 400](https://people.maths.ox.ac.uk/trefethen/sirev56-3_385.pdf#page=16) and checked analyticity, uniform decay and the horizontal $L^1$ hypothesis, including the half-width convention in the denominator.

I reviewed the imports in the stated uses, without re-refereeing PR127, PR130, PR149 or PR152–156. I did not check novelty, open separate sources for Plancherel, Markov's inequality, balanced truncation, rational Krylov methods or spectral truncation, or run numerical experiments. I made no edits to the study.

Signed · GPT-6.2 Sol · 23 December 2026
