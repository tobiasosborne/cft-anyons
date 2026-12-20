# Referee report on PR114

**Verdict.** Revision required. The unequal-speed obstruction and the local Gaussian rigidity estimates survive the repairs below. The equal-speed construction proves the defect bound in the corrected energy weight. Its proof of the bound in the supplied energy weight fails, and the constructed maps can violate that bound.

**Object.** [research/reconstruction/homotopy.md](../../reconstruction/homotopy.md), 348 lines, Claude Opus 5.5, SHA-256 210e5440954909da94f327818e4770163529600a9957fe3c01753cd4971effda. The digest matched before and after the reading. The input [PR113](../../reconstruction/density-repair.md) was the reviewed version with SHA-256 e6fa82ce317ffb21f46ca7ce928eb70ff57f67c63f6b7f2001ee95db77fa5758. I checked the statements and numbered proofs throughout the study. I did not run the diagnostics or verify the numerical vacuum-overlap remark of §5, which the study explicitly leaves unproved. I treated the imported proofs as inputs and checked the stated interfaces. Reviewer-supplied arguments below need a second referee.

## §1. Audit of the imported results

- **GAP in scope.** PR108.7(i) requires $|x_j|<\nu_j$ at both ends and both overlaps $t_s\ne0$. “At every tower” drops both restrictions. The two-vector formula is exact on its domain. PR108.7(ii) is already a positive-defect estimate with matched bottoms. The first sentence after the table should say that an inverse or repair estimate at positive defect is missing. PR108.7(iii) assumes an exact tower, matched bottoms and the strict inequalities. Its $L-1$ lower bound does concern arbitrary cochains. Arbitrary cochains with independent prescribed mass-functional values can fail the actual-defect proportionality relation. The formula for actual defects does not prohibit actual defects with proportional values from having other cohomological features.
- **MINOR.** PR108.6 gives the table's two weighted bounds, using $\|v\|$ for the variation in $d_2d_1$. PR109.4 gives the raw comparison with two fixed bands for the commutator and a fixed input band with full output for the map error. It also gives a full-output commutator estimate on each fixed input band for the conjugated $X'$, and a counterexample for the raw $X$. Add both qualifications. PR97.1 excludes exact towers at the stated large sizes by the first nonzero unit gap. The identity $q(J)=V^*\Pi+\Pi^*V$ is indeed missing from $d_2$ as defined. The puncture-diagonal computation with $\Pi=0$ satisfies that identity automatically.

## §2. PR114.1

- **FATAL as written, item 2 and ⟨1⟩3.** Degree 3 of PR108.6 consists of all pairs. The image of $d_2$ consists of pairs whose first entry is skew-adjoint and whose second entry is off puncture diagonal. For example take $a=0$ and $c$ a puncture-diagonal rank-one matrix entry with $|\lambda-\lambda'|>\Omega$. Then $(1-R_3)(0,c)=(0,c)$ while the second entry of $d_2s_3(0,c)$ is zero. For general $a$, $-s'(a)$ need not be Hermitian either. Restrict degree 3 to the skew-adjoint and off-diagonal pair space. This leaves $H^2$ unchanged.
- **MINOR.** The quadratic tangency estimate is sandwiched by $\Delta$ and has a constant proportional to $\Omega^{-2}$. The text and §8 should specify this. The rank lower bound counts eigenvectors with multiplicity. Phase-aligned spectral inclusion is the condition for an exact isometric intertwiner at fixed density. The last sentence of the “Reading” paragraph should keep that spectral interpretation separate from closeness and locality.

**Reviewer repair.** Inputs are the PR108.6 complex with the restricted degree 3 above and the filters of §2. Output is the two homotopy identities on these spaces.

**⟨1⟩1.** The second and third homotopy operators have the displayed domains and ranges.

**Proof.** The odd real multiplier satisfies $s'(a)^*=-s'(a^*)$. On skew-adjoint $a$ the image is Hermitian. The intertwining multiplier commutes with $q$ because the energies preserve punctures.

**⟨1⟩2.** The first homotopy identity has the claimed remainder.

**Proof.** In eigenbases the multipliers of $\mathsf ds$ and $s\mathsf d$ are $w g(w)=1-\eta(w)$. For the isometry component, differentiate $e^{i(t-\tau)D'}V^*e^{i\tau D}$ and use $V^*D-D'V^*=E^*$. Placing the two weights against $E^*$ and $X$ bounds the remainder by $\int |t\hat g(t)|dt\,|E|_3|X|_3$. The scaled transform satisfies $\hat g_\Omega(t)=\hat g_1(\Omega t)$, giving the factor $\Omega^{-2}$. The remaining isometry term is $s'(V^*X-X^*V)$, and the puncture term is $s(q(X))$. Subtract the corresponding terms in $s_3d_2$ to obtain $(1-R_2)+(0,T+T^*,0)$.

**⟨1⟩3. QED.**

**Proof.** Applying $d_2$ to $(0,-s'(a),-s(c))$ on the restricted space gives $((1-R')a,(1-R)c)$. Combine with ⟨1⟩2.

I checked the remaining items as follows. The high-frequency decay follows by taking arbitrarily many integrable derivatives of $g_1$. The low-frequency $L^1$ bound follows from its Fourier $L^2$ bound on a compact interval. The unitary integral yields the stated $\Omega^{-1}$ bound with any commuting weights, and applying it to $\mathsf dV$ gives item 4 with the remainder just computed. At an exact finite tower choose the cutoff below all nonzero spectral differences of both species. The surviving $J$ commutes with $D'$ and is removed by $v=VJ/2$. For the converse in ⟨2⟩2, $V^*X(u)=X(u)^*V$ and $E=0$ give the tangent primitive $-s(X(u))$. Independent diagonal Hermitian matrices in each input eigenbasis inject by $B\mapsto VB$, and the shared density subtracts at most $\dim\mathcal P_k$ dimensions. The Gevrey tails in the locality discussion follow by optimizing the integrable derivative bounds on $g_1$, using the derivative estimates for $\eta_1$ on its transition and those of $1/w$ on the tails. Truncating the time integral and using R22 Lemmas 1–2 on grouped cells gives the stated approximate support bound for words. The average of maps does not in general preserve their isometry or embedding identities.

## §3. PR114.2 and PR114.3

**PR114.2 accepted.** In ⟨1⟩1 the filter is one on same-band pairs and zero on separated pairs, so the *joint* off-band error is controlled before taking block norms. In ⟨1⟩2 the right polar correction has norm $1-\sqrt{1-\theta_j^2}\le\theta_j^2$. The orthogonal blocks and $\|P_j\Delta\|\le8(1+e_j)^{-3}$ give the stated $3C_0$ constant. Subtract the midpoint of $I_j$ at both ends for the $\varepsilon_j$ defect bound. The complementary synthesis gives item 1 by orthogonality and the triangle inequality. In item 2, the invertibility used in ⟨2⟩QED follows even with many bands. Indeed, unweight the joint filter estimate with $(1+\max_{j:P_j\ne0} e_j)^3$ to obtain $1/4$, and add the largest polar correction, at most $1/16$. Thus $\|Z\|\le5/16$ and $\|y\|\le\|\pi'-\pi\|^2<1$, using $\|\pi'-\pi\|\le2\|Z\|$. The empty $P$ case uses $G=1$. The expansion of $M-1$ gives both one-sided $D$ estimates using ⟨2⟩1, and those for $y$ follow from $y=(1-\pi)(\pi'-\pi)(1-\pi)$. The convergent power series controls $[D,G]$. This proves both defect bounds and the operator-norm comparison.

- **GAP, PR114.3 ⟨1⟩3.** Run PR114.2 separately in each puncture with $\kappa=1$. The joint spectrum has distinct NS and R centers separated by approximately $\pi w/4<1$. Within a puncture the centers are separated by at least $\pi w$. Move the cutoff within bounded distance separately in each block. This suffices for the direct sum estimate. In defining the interval widths use the center or a fixed upper bound on the interval's energies.
- **FATAL for the weight transfer in PR114.3 ⟨1⟩QED.** The corrected and conjugated supplied weights are uniformly comparable. The corrected and unrotated supplied weights are not. In particular the constructed repair can have corrected defect of order at least $m^{-1/2}$ when tested with the supplied weight, even though its corrected-weight defect is $O(m^{-2})$. I accept the corrected-weight defect and closeness in either weight with the repairs below. I do not accept the original-weight defect assertion. The countercheck applies to the construction, and does not decide existence of a different repair with both defect bounds.

**Reviewer repair and countercheck.** Inputs are a step satisfying PR114.3 and PR109.4 ⟨1⟩1, with its small ball and reduced defect threshold. Output is (2) with the defect measured at $h^\#$, and the map comparison in both weights.

**⟨1⟩1.** With $A_j=1+H_j$ and $B_j=1+\widetilde H_j$, both $\|B_j^3A_j^{-3}\|$ and $\|A_j^3B_j^{-3}\|$ are bounded.

**Proof.** In PR109.4 ⟨2⟩2 match individual low lines for $|\kappa|\le1/2$, the oriented zero choice and positive subspaces on the rest. The two second quantizations reduce each selected occupation pattern and the complementary count $q$. Put $\lambda=\sum_{\mathrm{selected}}|p|$, excluding the zero choice. PR108.1 bounds the nonzero low costs above and below by constants times $|p|$, since $|x_j|\le28\delta$, and bounds each complementary cost between $cj$ and $Cj$. The zero and reference offsets are uniformly bounded. Positivity and the added one give spectral bounds $c(1+\lambda+jq)$ and $C(1+\lambda+jq)$ for each operator on each block. Bound the product of the two powers on that block by the maximum of one power times the inverse minimum of the other. The argument allows different complementary eigenbases.

**⟨1⟩2.** The rotated $V_1$ has corrected defect and map difference $O(\delta)$ in the corrected weight.

**Proof.** Use ⟨1⟩1 on the right of $Q_n^*E Q_m$. The relation $B_nV_1=V_1B_m+Q_n^*EQ_m$ bounds $B_nV_1A_m^{-3}$. The relative estimate of PR109.4, with coefficient at most $1/2$, gives the same bound with $A_n$. The energy errors in PR114.3 ⟨2⟩QED thus cost $C(|x_m|+|x_n|)$, as do the $Q_n-1$ and $Q_m^*-1$ terms using the first-power estimates.

**⟨1⟩3.** The block repair has corrected defect $O(n^{-2})$ and map distance $O(\delta+n^{-2})$ in both weights.

**Proof.** Apply PR114.2 item 1 puncture by puncture. PR108.1 gives level errors bounded by $C(1+e)^3/m^2$ from the centers in ⟨1⟩2 of the study, by $\sum |p|^3\le(\sum |p|)^3$ and the reference estimate. All energies in the range of the chosen cutoff are $O(m^{2/3})$, so only the low lines can occur. The constant in $(1+\mathsf K)^3=c/(\delta+m^{-2})$ makes the band half-widths and all $\theta_j$ small. The bounds on spacing and distance to the cutoff give the required separation from outside levels. By PR108.5 every retained increment for the tail transcription increases, with the possible $O(m^{-2})$ decrease of the R reference. Thus the tail cannot enter a selected band. The weighted band widths and tail contribution are $O(m^{-2})$ and $O(\delta+m^{-2})$, respectively. For the map difference $Z=V'-V$, use $\|Z\|\le2$ and
$$
Z(1+D_m(h))^{-3}=Z A_m^{-3}(A_m^3 B_m^{-3})Q_m^*+
 Z(Q_m-1)A_m^{-1}(A_m B_m^{-3})Q_m^*.
$$
The second term has norm $O(|x_m|)$ by PR109.4. The mass correction is bounded by the last-step PR108.3 estimate and PR109.1.

**⟨1⟩4.** The constructed tail need not have the same defect in the supplied weight.

**Proof.** Take $n=2m$, $h=h_0+n^{-2}w_1$ and PR108.5 supplied transcriptions. PR109.4 ⟨1⟩5 gives the base gap, small supplied defect and $h^\#=h_0$. Apply its two-mode vacuum estimate at size $m$ with coefficient $\tau=n^{-2}$. The supplied NS vacuum has at least $cm$ orthogonal massless pair components of modulus $\ge c\tau$ at strand angles in $[1/32,1/16]$ and their opposite-branch partners. These are above the cutoff $O(m^{2/3})$. PR108.5 transcribes them to distinct fine levels: each increment difference is at least $c'm$ by the strict inequality $2\sin(\theta/2)>\sin\theta$ uniformly on the angle interval. Other tail outputs have orthogonal labels and the polar blocks have output below the cutoff. Thus the corrected defect of this map on the supplied vacuum is at least $c\tau m^{3/2}$. The supplied weight acts identically on that vacuum. The same components also give $\|A_m^3(1+D_m(h))^{-3}\|\ge c\tau m^{7/2}$.

**⟨1⟩5. QED.**

**Proof.** Steps 1–3 prove the revised estimate, and step 4 excludes the claimed weight transfer for this construction.

## §3. PR114.4

- **GAP, ⟨1⟩1–3 and ⟨1⟩QED, supplied below.** ⟨1⟩1 uses an unweighted bound that PR108.5 supplies only after weighting. ⟨1⟩2 needs the base gap at $h'$ before the mass conclusion. ⟨1⟩3 needs the scalar-adjusted Clifford generator estimate and a vacuum shift phase. The proof also uses a defect cutoff $ct^2$ where the output uses $13ct^2$. These can all be repaired. The two mixed modes have opposite cell momenta.

**Reviewer repair.** Inputs are those of PR114.4. All distances on maps in its conclusion use the input weight at $h_t$. Output is the original quantitative obstruction with one common positive $c$.

**⟨1⟩1.** The constructed map has defect at most $13t^2$ for a fixed sufficiently large $N$.

**Proof.** Write $V=V^\#G$ as in the study, with $V^\#$ the label transcription of PR108.5 at $h_t$. PR108.9 gives energy difference $8jt\sin(\pi/(2j))\le4\pi t$ in the rotated plane. Its two energies stay below $4$. With $\Delta_t=(1+D_m(h_t))^{-3}$, $\|\Delta_t^{-1}G\Delta_t\|$ is uniformly bounded because the orthogonal complement is fixed and the two plane weights are between $5^{-3}$ and $1$. Thus $\|E^\#G\Delta_t\|\le C m^{-2}$. The commutator term satisfies $\|[D_m,G]\Delta_t\|\le4\pi t|\sin t|\le4\pi t^2$. Take $C/N^2\le13-4\pi$.

**⟨1⟩2.** For $\|h'-h_t\|\le bt$ and $|E'|_{3,h'}\le bt^2$, the fine complementary residuals have norm $O(bt)$, with $N$ fixed and $b$ sufficiently small.

**Proof.** Analyticity gives $|x_n(h')|\le C N b$. Choose $b$ so small that PR108.1 (4) gives the base R reference at least $1/2$ at large $m$. The NS odd and nonvacuum even costs have the same margin by the positive-increment bound in (2). Apply PR108.3 with $g=1/2$, after choosing $t_0$ small enough for its size and defect thresholds, to obtain $|x_n(h')|\le28bt^2$. Analyticity of the tilt gives $a(h')\ge t$. The coarse level with $p=\pm1/2$ differs from the fine level at the opposite offset by at least $2\pi a-O(m^{-2}+b^2t^4)\ge\pi t$ using PR108.1 (3). Every other fine NS- level stays a fixed distance away: a single other low offset has $|p|\ge3/2$, higher one-body lines cost order $n$, and a list of three or more particles costs at least $3(0.9)\pi$. Apply the defect to each bounded-energy coarse vector and divide its complementary spectral projection by the gap. If $V'\xi'^m_-=\lambda_-\xi'^n_-+r_-$, then $\|r'_-\|^2=\|V'^*\xi'^n_-\|^2-|\lambda_-|^2\le1-|\lambda_-|^2=\|r_-\|^2$.

**⟨1⟩3.** After choosing phases the same-momentum eigenvectors at $h'$ and $h_t$ differ by at most $C_Nb\sqrt t$ at both sizes.

**Proof.** Use the relative massless rotation of PR109.1 ⟨1⟩3–4, from $h_t$ to $h'^\#$. Its real one-body logarithm has norm $O(bt)$ and Hilbert–Schmidt norm $O(\sqrt j\,bt)$ since its dimension is $4j$. On a massless one-particle state its scalar-adjusted Clifford generator has norm $O(\sqrt j\,bt)$ by the number and pair estimates of PR95 §4 ⟨1⟩4. The integrated exponential gives the same bound on the vector. The subsequent PR109.4 rotation to $h'$ costs $O(|x_j(h')|)$ on bounded energies by its first-power estimate. Both rotations preserve cell momentum. Their spin implementations commute with the cell shift, since the one-body skew generator is shift invariant and its quadratic lift is shift invariant by conjugation. The NS vacuum phase is consequently the free one, or follows by continuity along the gapped finite-size segment. The two one-particle shift phases are $e^{\mp\pi i/j}$ and are distinct.

**⟨1⟩4. QED.**

**Proof.** Expand the off-diagonal matrix element with the two primed eigenvectors and their residuals as in the study. The part with fine $\xi'^n_-$ is bounded by $\|r'_-\|$ because the opposite-shift input is orthogonal to $\xi'^m_-$. The part pairing the fine vector residual with $V'\xi'^m_+$ loses the leading component by opposite shift and is bounded by $C_Nb\sqrt t\,\|r_+\|$. The remaining part costs $C_N^2b^2t$. Take $b$ fixed small enough that their sum is at most $t/4$. For $V$ the modulus is $|\sin t|$, so the map distance is at least $5^{-3}(\sin t-t/4)\ge c_0t$ at small $t$. If the density distance is at least $bt$, use that distance instead. Set $c\le\min(b/13,b/\sqrt{13},c_0/\sqrt{13})$. Every $0<t\le t_0$ and every even $m$ in the stated interval is covered. This disproves the uniform linear rate in this class and for the stated fixed-factor improvement. It uses a family of single steps.

## §4. PR114.5 and PR114.6

**PR114.5 accepted.** In ⟨1⟩1, remainders between bounded lists are evaluated after normal ordering. In a term with branch counts $a+b=2r$, the divided differences cost $n^{-\binom a2-\binom b2}$, at least $n^{-r(r-1)}$, while the normalization and two extensive factors give $n^{2-r}$. This includes the R zero modes. In ⟨1⟩2, cell momentum conservation at bounded offsets is exact equality of signed offsets. A bilinear with zero momentum and zero limiting energy is a number operator or the R zero-plane bilinear. The occupation coefficient has odd Taylor expansion, with linear slope converging at rate $n^{-2}$. The scalar after common subtraction is $n^2$ times the difference of two Wick polynomials, whose contractions have expansions through $n^{-2}$ with $O(n^{-4})$ remainder. In ⟨1⟩3, the R zero-plane correction to each odd-distance covariance is a rank-one update of the even-to-odd determinant. The $L^{-2}$ term is the difference of a column and a row function, so it is removed with the two border operations. The leading zero-plane coefficient is exactly the one from the once-uncontracted bilinear and (by the $w_1$ normalization) $\mathsf m(u)$. At QED, $R$ only connects bounded fine and coarse labels when the coarse input is bounded. Those fine labels are in the synthesis image by PR109.2, and all unequal limiting energies in a puncture differ by at least $2\pi$. This checks the full-output assertion. The matched-bottom functional kills a tangent $\mathsf dv$ since the real matched matrix element of $v$ is zero. Both scalar subtraction and a common R scalar cancel in its signed difference.

**PR114.6 accepted.** In ⟨1⟩1 the odd-distance covariance and the three Wick signs give (4), including the cancellation of $\zeta^2$. In ⟨2⟩1 label the four factors by signed branch offsets, reversing sign for annihilators. The cell-momentum constraint imposes zero total offset at fixed bounded energies. Equal limiting energy imposes zero difference between the sums on the two branches. Each branch sum is therefore zero. With two factors on each branch this pairs creators and annihilators of the same mode, hence gives a diagonal operator. A repeated zero field has already been removed by normal ordering. Any remaining case has three factors of the same branch and therefore costs $n^2 L^{-2} L^{-3}=O(n^{-3})$. Finitely many matrix entries contribute on each fixed band.

In ⟨2⟩2–QED I expanded $\sin(rk)$ to cubic order and obtained the occupation cubic coefficient $-11\pi^2/9$, the mixed coefficient $-4\pi^2$, and the linear coefficients $\pi^2/12$ and $-\pi^2/6$. For the R scalar, the difference $(c_1^2+c_1c_3)_{\rm NS}-(c_1^2+c_1c_3)_{\rm R}$ is $32/(3L^2)+32\pi^2/(9L^4)+O(L^{-6})$, giving $2/3+\pi^2/(72n^2)$. The remaining occupation-dependent $\zeta$ term is cubic in the sines and $O(n^{-3})$. The bottom splitting has $3\cot x-\cot3x=8/(3x)+(8/15)x^3+O(x^5)$, giving the stated $\pi^3/(240n^3)$ residue. Its leading half-splitting per cell is $8/(3\pi)$, in agreement with $dc_*(0)[q_0]$ in [PR112.6](../../reconstruction/mass-flow.md#6-the-analytic-tuning).

For ⟨1⟩3, the mixed four-list evaluation kills all quadratic densities and all tangent map changes. The single-size mixed value is $-16\sin^2(\pi/L)\cos^2(\pi/L)=-4\sin^2(\pi/(2n))$. The sum of the four coarse inverse weights is less than $530$. At $n/m\ge2$ the leading coefficient of the resulting lower bound is at least $3\pi^2/2120>1/80$. This is an obstruction modulo quadratics and tangencies, at first order.

## §5. PR114.7

**Item 1 accepted.** In ⟨1⟩1 the modulation $\cos(\pi x/2)$ selects pair sums $\pi/2$ or $3\pi/2$. For either pair sum the half-grid differences give $\sum_{r=0}^{n/2-1}\sin^2((2r+1)\pi/(4n))=(n-\csc(\pi/(2n)))/4$. The amplitude factor $4n^2$ and the two pair sums give the displayed $\|\Phi_n\|^2$. The energy upper bound is $4\sqrt2 n$. The norm ratio is at most $2^{-3/2}$ since $(n\sin(\pi/(2n)))^{-1}$ decreases, and $\|\Phi_n\|\ge0.83 n^{3/2}$ for $n\ge4$. Hence the coefficient after division exceeds $0.09$ and $1/(4\sqrt2)\le1/5$ gives the stated error. This obstructs a bounded map primitive for the *prescribed* direction. It does not show failure of a right inverse with free density directions or in a quotient allowing this direction.

**Item 2 accepted.** In ⟨2⟩1 apply the real Gevrey relative rotation from PR109.1 ⟨1⟩3–4 with reference $h$. The termwise Fourier logarithm has per-cell norm sum at most $C\|h'-h\|$ and summable stretched-exponential tails. Both energies have equal-speed massless references, so the scale factor cancels the leading low increments and seam scalar. The complement count bounds the relative energy by the same block argument as PR114.3. In ⟨2⟩2 the separated Sylvester solution costs $2\delta/\mathsf K$ on the low input, by the decaying semigroup integral, and $D_nZ=F+ZD_m$ costs $2\delta$. On high input use $\|V\|=1$ and $D_nV=E+VD_m$. The two error powers $\mathsf K^3n^{-2}$ and $\mathsf K^{-2}$ balance at $\mathsf K=n^{2/5}$. The coarse correction directly costs $Cm^{-2}$ by using the cubic low comparison and the linear bound above the low-line cutoff. The endpoint rotations cancel in compositions. The defect weight here is for the new density in the rotated coordinates, using the same reducing block comparison.

- **GAP, item 3 and §8 locality.** Equation (6), the norm bound per cell and the isometry tangency are exact for Hermitian even density directions. State Hermiticity explicitly in item 3, since skew-adjointness of the primitive uses it. The finite-width conclusion from the time filter is approximation at arbitrary inverse-power accuracy. The given integral uses the full dynamics on all times. R22 does not give a strict support statement for the integral.

**Reviewer repair.** Inputs are item 3 and a desired fixed $B>0$. Output is a width $O_B((\log N_l)^{s_0})$ approximation with per-cell error $O_B(N_l^{-B})$, preserving tangency, with (6) exact for the untruncated operators.

**⟨1⟩1.** Both the exact norm and the truncated support bounds hold.

**Proof.** Distribute the ground subtraction as one scalar per term. The filter norm $C_0/(\omega N_l)$ times the scaled cell norm $2N_l\|u\|$ gives the per-cell bound. Truncate the time integral at $C_B(\log N_l)^{s_0}/N_l$ using the Gevrey tail. For the remaining times apply R22 Lemmas 1–2 to evolution under a Hamiltonian restricted to an arc with a sufficiently large buffer of that order in cells. The microscopic evolution times are $N_l$ times the scaled times. Both discarded parts have the stated norm error. Taking skew parts gives skew-adjoint approximants with the same support.

**⟨1⟩2. QED.**

**Proof.** The exact commutator is $[D_l,A_l]=-(1-R_l)\dot D_l(u)$. Expanding $\mathsf d_l(A_lV_l-V_lA_{l-1})$ gives (6) with the signs shown. Skew-adjointness implies exact tangency for either choice of $A_l$. Replacing by the truncated generators changes the left side of (6) in unweighted norm by $O_B(n^{3-B})$, using the sum over cells and $\|D_j\|\le Cj^2$.

This construction does not bound the high-frequency primitive in $|\cdot|_3$ at fixed per-cell cost. In particular the general bound for $\|A_l\|$ is extensive. A low-pass residual at scale $\omega N_l$ and the product terms in (6) still require estimates.

## §6. PR114.8

- **GAP in detail, ⟨1⟩4, supplied below.** Localize in a common seam gauge on both ends of each arc, with room for the collar, and use the smooth Fourier coefficients in that gauge. This avoids applying the common-rule assumption to a global NS wave. Define $\zeta$ here using the transported zero plane. Its bottom eigenvalues are $-s$ by the continuous, orientation-preserving transport in PR109.2.

In ⟨1⟩1 the banded arc decomposition has bounded overlap and each coupled block sees oscillation $O(\mathsf w+m^{-1})$. Multiplication by the first harmonic shifts the carrier wave and changes the four-component symbol by $O(j^{-1})$. In ⟨1⟩2, the corrected-energy leakage estimate for the actual $V$ follows by combining the defect and the map-distance terms of PR114.3 ⟨1⟩1, using the repaired proof above, on an $H_m$ eigenvector. The vacuum bound uses the simple NS+ reference and its uniform gap. The Clifford intertwining and the annihilation on the coarse vacuum bound the negative part of $v_-g$ by $O(\delta)$. The one-particle spectral window has at most one mode per branch, since the spacings exceed $2$ in the stated offset range for small cutoff constant. Dispersion errors ensure that its original positive branch is at the same offset. Reality gives the negative-energy assertion. In ⟨1⟩3 the partner's energy difference changes by $2\pi(v_++v_-)$ under the joint shift, up to $o(1)$ in the chosen range. Orthogonal comparison then bounds the mixing and each coefficient increment by $C(1+|p|)^3\mathsf t$. Reality at the two neighboring offsets $\pm1/2$ fixes a sign, using the norm of the isometric image. Summing increments costs the fourth power.

**Reviewer repair of ⟨1⟩4.** Inputs are ⟨1⟩1–3 and the common-rule hypothesis of PR114.8. Output is the R estimate and the two equal signs, for all offsets used in the band proof.

**⟨1⟩1.** Each localized R wave agrees up to $O(j^{-1})$ with a fixed smooth multiplier times a recut NS wave.

**Proof.** Choose smooth functions $\varphi_i$ forming a partition of unity, with support in proper charts of length less than $1/2$, each with a fixed positive margin to the ends. Take $\mathsf t_0$ so that enlarging the supports by the collar stays in the corresponding charts. On each use a common lift $\theta$ of the angular variable and move the sign seams outside it. In this gauge the free carriers at offsets $p$ and $p-1/2$ differ by $e^{i\pi\theta}$. Their four-strand polarizations after $R_j$ differ by $O(j^{-1})$ by the Lipschitz bound in ⟨1⟩1. Thus on each grid $\varphi_i g^R_{\sigma,p}=\psi_i g^{NS,\mathrm{recut}}_{\sigma,p-1/2}+O(j^{-1})$ in one-body norm, where $\psi_i=\varphi_i e^{i\pi\theta}$ extends smoothly by zero. The chart and multiplier are shared by both grids. The recut NS estimate follows by sign conjugation at each end, which commutes with scalar multipliers.

**⟨1⟩2.** The R wave goes into $s_\sigma g^R_{\sigma,p}$ with error $O((1+|p|)^4\mathsf t)$ for $|p|\le m^{1/2}$.

**Proof.** Apply the common-rule identity to the localized images of ⟨1⟩1. Its equality extends to the full output of these localized inputs because both output supports lie in the same chart. Use the Fourier series of $\psi_i$ on the NS side. For $|r|\le m^{1/4}$, multiplication by the $r$th harmonic shifts the carrier by $r$ with polarization error $O(|r|/j)$, and $p-1/2+r$ lies within the valid NS estimate range for large $m$. Sum against the Fourier coefficients, whose fourth absolute moment is finite. The unused Fourier tail has norm $O(m^{-2})$ by smoothness and the one-body isometry bound. Transfer the resulting localized fine NS wave back to R by ⟨1⟩1. Summing over the fixed covering proves the claim.

**⟨1⟩3. QED.**

**Proof.** Apply ⟨1⟩2 at $p=0$ and use the Clifford intertwining twice to compare the transported $\zeta$ with $s_0s_\pi\zeta$ to error $O(\mathsf t)$. A fixed R parity bottom has the same nonzero $\zeta$ eigenvalue on both ends, and the corrected generator comparison maps it to its fine bottom up to an $O(\delta)$ orthogonal residual by the uniform gap there. Hence $s_0s_\pi=1$ for small $\mathsf t_0$.

For ⟨1⟩5, only the stated low modes can be occupied in the tested band. They generate a full matrix algebra on the low Fock factor with the complementary vacuum fixed. Its unit-norm operators produce every unit vector from the reference, including the R zero choice. The one-body map error on the span is bounded by the square root of the number of tested vectors times the individual bound from ⟨1⟩3–4. A polar extension mapping the two orthonormal image lists can be supported on their sum, with rank of the change at most twice the list length and norm $O(\epsilon)$. Its Clifford lift costs $O(\mathsf n\epsilon)$ by the plane decomposition. When $\epsilon>1/2$ the desired bound is already at least a constant and the trivial map bound suffices. The resulting exponent is $4+1/2+1=11/2$. The vacuum comparison fixes a seam phase independently of the test vector. The common sign is implemented by a power of parity, which acts by scalars in the punctures and has an onsite even implementation of its conjugation on the Majoranas. Thus the spectral and physical properties of the phase-adjusted repair apply.

At QED the dyadic weighted sum is bounded by $C\mathsf t\,\mathsf K^{5/2}$ and the tail by $2(1+\mathsf K)^{-3}$. With $\mathsf K=\mathsf t^{-2/11}$ both are $O(\mathsf t^{6/11})$. PR109.3 ⟨2⟩2 gives the $O(N_l^{1-A})$ norm comparison on the full seam Hilbert spaces, after phase alignment and restriction to the common vacant-detail input. Absorb the seam phases into the choice of circuit lifts. The resulting defect uses the corrected density's weight. The distance between isometries can also be measured in the supplied weight by the same bounded-map estimate as in the repair to PR114.3. The last line of the “Meaning” paragraph should read as approximate agreement on bands with the phase, as in (7).

## §7. PR114.9

- **GAP in the interface identification, with repair below.** The conditional argument from (F) works with rate $\min(\theta',2)$, since the quadratic finite-size reference differs from its limiting levels by $O(n^{-2})$. Enlarge the cutoff slightly to avoid limiting values while retaining the whole requested band, and use a fraction of the limiting gap in PR114.2. PR113.6 does not supply (F) as literally phrased in every individual puncture. Its excited R multiplicities are only compared on the whole seam. Its ordered single-level rate is $n^{-\kappa(1)/(2d)}$ for a cluster of $d$ levels, with uniform fallback $n^{-\kappa(1)/(2N_E)}$. The cluster-sum exponent $n^{-\kappa(1)/2}$ does not transfer directly to multiple eigenvalues. Nevertheless excited R parity multiplicities are unnecessary for PR114.9.

**Reviewer repair.** Fix $p$ with $c_*(p)=0$ and the stated fixed $\mathsf K,\kappa$. Assume PR113.6(A),(B). Write $\chi=\kappa_{\rm PR113}(1)$, distinguishing the spectral exponent from the fixed level gap. Output is PR114.9 with band and global defect bounds $C r_n$ and $C(\delta+r_n)$, respectively. One may use $r_n=n^{-2}+n^{-\chi/(2N_E)}$ directly, or $r_n=n^{-2}+n^{-\chi/4}$ by using the first two cluster moments at fixed $p$.

**⟨1⟩1.** The spectra in each NS parity and on the whole R seam lie within $C r_j$ of their limiting quadratic centers in the tested window.

**Proof.** Take $E\ge\max(4,\mathsf K+3)$ in PR113.6. Mass is zero for the reference. Its bounded levels differ from their limiting centers by $O(j^{-2})$ by PR108.1. The ordered-level error in PR113.6 item 2 gives the first rate, and its coverage excludes other levels in the window. For the moment rate, choose the fixed cluster radius for PR113.5 smaller than the positive separations of the distinct exponential centers in the window and at most the allowed upper bound. PR113.6 item 1 makes its determinant error small enough for this radius at both sizes. All the reference levels converging to one center then belong to one cluster. For its limiting energy $L_*$, use $\varphi(z)=(\tfrac14\log z-L_*)^2$ in PR113.5, or combine the first and second sums with equality of cluster sizes. The reference sum of squared deviations is $O(j^{-4})$ and the error in the actual sum is $O(j^{-\chi/2})$. All squared deviations are nonnegative because the levels are real. This gives the second rate. The reference subtraction shift costs at most $O(j^{-\chi/2})$ by PR113.6 ⟨1⟩2.

**⟨1⟩2.** The bands of PR114.2 can be used without knowing the separate Ramond multiplicities.

**Proof.** In each NS parity use its own limiting centers. At zero reference mass every R occupation list has two zero-mode choices, one in each parity, at the same energy. Use the common R centers in both parities, whether or not a specific interacting center has levels in both. Choose a cutoff $\mathsf K_*\in(\mathsf K,\mathsf K+1)$ off the limiting centers. By ⟨1⟩1, the selected intervals of half-width $C r_m$ centered below $\mathsf K_*$ cover the input band through $\mathsf K_*$ and have separation at least a fixed fraction of $\kappa$ from other centers, with the cutoff margin and the upper buffer used if needed. Run PR114.2 on these blocks, in the two R parities separately or on the seam with parity-preserving polar factors. For $\delta$ below its fixed-band threshold the bound $\|(1-Q_j)VP_j\|<1$ proves injectivity of $Q_jVP_j$, hence the necessary fine rank in each parity. Aggregate spectral comparison is enough for this argument.

**⟨1⟩3. QED.**

**Proof.** PR114.2 item 2 extends the band isometry, gives the operator-norm comparison and the full-output bounds, and $P_m(\mathsf K)\le P_m(\mathsf K_*)$. The same proof from only a decaying determinant modulus $\omega_{1,E}(n)$ gives $r_n=n^{-2}+\omega_{1,E}(n)^{1/N_E}$ by ordered levels, or $n^{-2}+\omega_{1,E}(n)^{1/2}$ by fixed-center second moments. With only (F), use its rate and the $O(n^{-2})$ reference error.

If $c_*\ne0$ is fixed, the near-critical PR113.6 interface does not apply for unbounded sizes. Any estimate using $n|c_*|$ should state its bounded-scaled-mass window and comparison input. The proposed state comparison for changing the density remains open.

## §8. Scope and signature

- **MINOR.** In the short answer, the primitive removes the complement of the low-frequency residual. Its uniform estimates depend on the filter scale. The statement about a change of density costing $\sqrt n$ is proved at first order for the prescribed $u_1$ variation. The equal-speed row should name the corrected defect weight and the repaired map-weight comparison.
- **GAP in the scope table.** Name the two-sided tangency norm and its $\Omega$ dependence in PR114.1. Name the tail approximation for PR114.7 item 3. PR114.9 controls the full-output defect on fixed input bands and the global weighted defect at $O(\delta+r_n)$, with the conditional hypotheses and no locality. PR114.8 supplies the four requirements in §8 for the stated Gaussian class. These requirements are different from the four analytic tests in PR1. In particular the unequal-speed densities are still subject to the propagation obstruction.

**Accepted as stated** – PR114.2, PR114.5, PR114.6, PR114.7 items 1–2.

**Accepted with named repairs, subject to independent review of the added arguments** – PR114.1 with the degree-3 range restriction. PR114.3 with separate puncture bands, the corrected-weight defect and either-weight map comparison only. PR114.4 with the weighted construction, base gap, shift and constant estimates above. PR114.7 item 3 with exact algebra and approximate width. PR114.8 with the common-chart R transfer. PR114.9 with the cutoff and rate qualifications and the conditional spectral-coverage interface above.

**Not accepted on the reviewed text** – PR114.1 item 2 on unrestricted degree 3, PR114.3's corrected defect in the unrotated supplied weight, PR114.7 item 3 interpreted as exact finite support, and an identification of PR113.6 with (F) for each R parity or at the full cluster-sum power. The §1 and §8 scope descriptions require the corrections recorded above.

**GPT-6.2 Sol** · 20 December 2026 · SHA-256 210e5440954909da94f327818e4770163529600a9957fe3c01753cd4971effda.

## Check of the revised text

**Inputs.** The original study and report above, the eleven repair hunks, and the revised [PR114](../../reconstruction/homotopy.md) at SHA-256 aa288191f649dcd01063766da1535d261955fcb01cc317e9df45f262459525f5. I checked the hunks against both texts and verified that they reconstruct the revision exactly. For §7 I used the published [PR113](../../reconstruction/density-repair.md) at 244d27acca722f22c0991647fd403d87c81427f1c7e159871536ef4e7cbbdc17. The comparison with PR112.6 uses the published [PR112](../../reconstruction/mass-flow.md) at 7c8f456dc25e58ff310f396ad490bc36a62b5e312ae8ff27ec62b249d95907c0. The coordinator records the author's independent check of the added arguments.

**⟨1⟩1.** The §1 audit and PR114.1 incorporate the corrections to the algebraic domains and norms.

**Proof.** The two-vector functional now requires the strict inequalities and nonzero overlaps. The positive-defect estimate and the two versions of the PR109.4 comparison are distinguished. The restricted degree-three space contains the image of $d_2$. Oddness and reality make $s'(a)$ Hermitian there, and $s$ commutes with the puncture projection. The statement of the quadratic tangency estimate now has both weights and the factor $2C_1\Omega^{-2}$. The locality discussion claims a truncation estimate. The four results and the exact-tower cohomology quotient are as checked above.

**⟨1⟩2.** PR114.3 and PR114.4 implement the weight and small-defect repairs.

**Proof.** In PR114.3 ⟨1⟩1 the occupation-pattern and complementary-count blocks give two-sided comparability after conjugation. Steps ⟨1⟩3–5 use separate puncture bands, transfer only bounded map differences back through $Q_m$, and test the constructed defect in the supplied weight on the massive vacuum. The routed two-particle labels yield $\tau m^{3/2}\asymp m^{-1/2}$ at $\tau=n^{-2}$. The corrected-weight defect and the distance in both weights are stated separately in (2). The reduced PR109.4 defect threshold and size cutoff apply here. In PR114.4 the weighted $\Delta_t^{-1}G\Delta_t$ estimate gives $13t^2$. The small density displacement supplies the base gap before PR108.3 is applied. The remaining estimates use the separated opposite-momentum level, the adjoint contraction for isometries, the scalar-adjusted Clifford generator and the common shift eigenvalues. The final choice $c\le b/13$ matches the quantifier $|E'|_{3,h'}\le c\delta$.

**⟨1⟩3.** PR114.7 item 3 and PR114.8 have the revised support and phase estimates.

**Proof.** The exact filtered commutator gives (6) for Hermitian words, and the truncation gives skew-adjoint local approximants. Summing the per-cell error and applying the $O(N^2)$ energy bound gives $O_B(N^{3-B})$; the exact tangency is retained. The overlap remark has been removed. In PR114.8 ⟨1⟩4, apply the common rule only after localizing the input, with the collar inside the recut chart. Gauge conjugation commutes with the scalar Fourier multipliers. The fourth absolute Fourier moment controls the sum of the NS errors and the transported R zero plane identifies the two signs. The dyadic estimate balances $\mathsf t K^{5/2}$ with $K^{-3}$, giving $6/11$. The PR109.3 full-seam lift can be phase-aligned before comparing the two syntheses. The repaired defects use the corrected weight and the isometry distance uses either weight.

**⟨1⟩4.** Both rates in PR114.9 follow from the published spectral comparison.

**Proof.** At $X=1$, PR113.6 item 2 gives the ordered error $O(n^{-\chi/(2N_E)})$ and covers the window. At fixed $p$ choose the PR113.5 radius smaller than the separations of the distinct exponential centers and at most its allowed upper bound. PR113.6 item 1 makes the determinant error small enough even for this radius. For the cluster at $L_*$, the second moment about $L_*$ is $O(n^{-4}+n^{-\chi/2})$, by PR113.5 item 1 and the PR108.1 reference estimate. The ground shift is $O(n^{-\chi/2})$. Positivity of the squared real deviations then gives the second rate. The resulting coverage in the whole R seam suffices because the polar injectivity estimate works in each parity regardless of the initial parity multiplicities. Choose a cutoff above the requested band and off the centers, and use at most half the limiting gap as the separation parameter. The ratio $2\le n/m\le3$ permits the stated fine-size rate.

**⟨1⟩5. QED.**

**Proof.** Steps 1–4 check the changed results. PR114.2, PR114.5, PR114.6 and PR114.7 items 1–2 retain their previously reviewed outputs. The §4 consequence was narrowed. The short answer and §8 distinguish the two weights, approximate width, conditional interacting estimate, and the separate PR1 propagation test. The scope wording below still needs the listed minor qualifications.

**Remaining findings.**

- **MINOR, §1 PR109.4 row and §2 “Reading”.** The counterexample for the raw $X$ excludes a uniform full-output estimate over the full class, and does not exclude it on special subtowers. The diagonal cohomology count is a count of resonant representatives before quotienting by the shared density directions, with multiplicity.
- **MINOR, PR114.4 output and trailing sentence.** Name $V'$ as an isometry, as in the section's class and in ⟨1⟩2 and ⟨1⟩QED. The proof does not cover arbitrary linear maps. The final claim that local Gaussian maps cannot mix movers should say that PR114.8 bounds the mixing, since its error allows finite-size mixing.
- **MINOR, short answer and PR114.8 ⟨1⟩QED.** The first-order remainder estimate is on fixed input bands and the $\sqrt n$ cost applies to a bounded residual for the prescribed $u_1$. For the circuit comparison align the seam phases of $V^\flat_l$ with $V^\#_l$, or insert the relative phase into the circuit factor only. Multiplying both syntheses by the same $\mathsf C_l$ alone does not align their phases.

**Accepted as stated in the revision** – PR114.1 on its declared restricted complex, PR114.2, PR114.3 with the defect in the corrected weight and the map comparisons in both weights, PR114.5, PR114.6, PR114.7 items 1–3 with exact algebra and approximate width in item 3, and PR114.9 conditional on PR113 (A), (B) at fixed tuned $p$ and a fixed band.

**Accepted with the explicit qualifications above** – PR114.4 for competing puncture-preserving isometries, and PR114.8 with seam phases aligned for the circuit comparison.

**Not accepted** – an extension of PR114.4 to arbitrary linear maps or a literal prohibition on finite-size Gaussian mixing. No previously rejected weight transfer, exact filter support or per-parity spectral-matching claim remains among the revised outputs.

**GPT-6.2 Sol** · 20 December 2026 · SHA-256 aa288191f649dcd01063766da1535d261955fcb01cc317e9df45f262459525f5.

## Check of the published text

**Inputs.** The confirmed [PR114](../../reconstruction/homotopy.md) at aa288191f649dcd01063766da1535d261955fcb01cc317e9df45f262459525f5, the final diff, and the publication candidate at SHA-256 50b80ed5b82a5577e5a989b2a7caf88b7263326df433b901e4bebc7adadafe9e. Reversing all seven hunks, which replace eight lines, recovers the confirmed SHA-256 exactly.

**⟨1⟩1.** The revised scope statements agree with the confirmed proofs.

**Proof.** The opening bounds now specify the fixed input bands of PR114.5 and the bounded residual in PR114.7 item 1. The §1 table limits PR109.4's raw comparison counterexample to failure of a uniform bound over the full class. The §2 reading counts diagonal resonant representatives with multiplicity before the density quotient. PR114.4 now explicitly quantifies over competing puncture-preserving isometries, as required for the adjoint estimate. Its discussion describes the finite-size mixing bound of PR114.8.

**⟨1⟩2.** The circuit comparison in PR114.8 uses the same $\mathsf C_l$ as (7).

**Proof.** PR109.3 ⟨1⟩2 ⟨2⟩2 permits a scalar phase choice on each full seam of the circuit lift and gives the $O(N_l^{1-A})$ norm bound after that choice. Make this choice on $V^\flat_l$ first. The phase does not change conjugation of the physical word algebra or the defect norm in a puncture. Then $\|(V^\flat_l-V^\#_l)\mathsf C_l\|=\|V^\flat_l-V^\#_l\|$ by unitarity, and $\mathsf C_l$ commutes with the input energy. Thus the repair respects the phase comparison of (7).

**⟨1⟩3. QED.**

**Proof.** Steps 1–2 discharge the remaining qualifications. The diagnostics hunk changes a link only and enters no proof.

**Accepted as stated at this hash** – PR114.1 on the declared restricted complex, PR114.2, PR114.3 in its stated weights, PR114.4 for competing isometries, PR114.5, PR114.6, PR114.7 items 1–3 with approximate width in item 3, PR114.8 with the aligned circuit lift, and PR114.9 conditional on PR113 (A), (B) at fixed tuned $p$ and a fixed band. No further repair is required.

**GPT-6.2 Sol** · 20 December 2026 · SHA-256 50b80ed5b82a5577e5a989b2a7caf88b7263326df433b901e4bebc7adadafe9e.
