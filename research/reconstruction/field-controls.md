# Can a sufficiently small fixed field select a single ordinary vacuum?

*19 December 2026. PR46, by GPT-6.3 Astra. Proposed.*

**Answer for the order-four trial.** No. An open neighbourhood of the uniform negative cups fails the [closed purity test](closed-test.md#1-before-assuming-a-gap-on-all-punctures). This includes both signs of the [PR20 field](cut-bonds.md) and both new directions of [PR26](weak-channel.md). At each fixed field in this neighbourhood the number of ordinary states remaining on the scale $1/N$ is 5, 8 or 13. In each case their splittings are smaller than every inverse power. The proof does not choose between these counts. See §5 for the precise tests and limits.

The mechanism applies to a pair of low-energy contributions satisfying [PR45](field-selection.md). For the proof only, add a second interaction to keep their energies together, then remove it in a direction that favours one contribution. Stop transporting the other one as soon as the two are well separated. At the endpoint the original Hamiltonian is unchanged. No interaction in this argument depends on a continuum spectrum.

## 1. A path with ordered slopes

**Inputs.** Use the general hypotheses of [PR45 §§1–2](field-selection.md#1-comparing-the-moments-of-a-local-compression), including the finite condition of §2 on $C,n,w$. The length $N$ counts $B$ pairs $X$ of [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Consider
$$
          L_N(t)=L_N^0+t\sum_{j=1}^N V_j,\qquad
       V\in\operatorname{End}(X),\quad V^*=V=V^\vee,\quad \|V\|\le1.  \tag{1}
$$
Take $t\ge0$, absorbing the sign in $V$. Fix $g>0$ with $N f_0-L_N^0\ge32g$ on $1-P_N$ at all large even sizes. In [PR45.4](field-selection.md#4-local-filters-along-a-path) take $\gamma=g/4$ and one fixed filter as there. Use the same filter throughout, starting the unitary at the identity only once.

**Output PR46.1.** There is an even power-of-two block length $d$ such that for every sufficiently small $t$ one can reach (1) on $N=dl$ by a path of PR45.4 on a parameter interval $[0,S]$ of length $S\le C t$, with one possible corner at $t$. Both the threshold and all bounds are uniform over $V$. Write $L_l[s]$ for the path generator and $A(s)$ for the derivative of its word inside each block. With $a_s,b_s$ as in PR45 (9), put
$$
 \alpha(s)=a_s(A(s)),\qquad \beta(s)=b_s(A(s)).
$$
The slopes agree on the first piece. If there is a second piece we may exchange the two labels $a,b$ and the corresponding columns $n,w$ once so that $\alpha(s)-\beta(s)\ge c>0$ on it. Use one-sided values at the corner. The path has uniformly bounded speed and uses the same cut bond between blocks at every parameter.

**⟨1⟩1.** If the two original functionals agree on the class in PR45.2, take $d=2$ and the straight path.

**Proof.** The derivative inside each block is $V^{(d)}=\sum_{i=1}^d V_i$. Its transpose is itself. PR45.4 gives equality of the two slopes throughout.

**⟨1⟩2.** Otherwise choose the separating word $D$ of PR45.2, set $d$ to its length and arrange $(a_0-b_0)(D)=\delta_*>0$ by sign. There are a common $t_0>0$ and a $C^1$ function $y$ on $[0,t_0]$ with $y(0)=0$ and bounded derivative such that adding
$$
                  s V^{(d)}+ y(s)D
$$
inside each block gives $\alpha=\beta$.

> **⟨2⟩1.** There are finite-size paths on a common time interval with this equality for the two finite rank-one expectations defining $a_s,b_s$ in PR45.4.
>
> **Proof.** On a reference ring of $l$ blocks write $p_{l,s}(B)$ for the difference of those two expectations of $M_{j,l}(B)$ at one fixed $j$. Together with the finite unitary equation of PR45.4 solve
> $$
>        y_l'=-p_{l,s}(V^{(d)})/p_{l,s}(D),\qquad y_l(0)=0 .
> $$
> The right side at the current unitary and coupling uses $F$ of the current heat sum. It does not involve the current derivative. Substitute it in the unitary equation. The finite equations are smooth where the denominator is nonzero, by the filter integrals with all time moments finite. Initially the denominator is at least $3\delta_*/4$ for large $l$ by PR45.2 and step 1 of PR45.4. While it exceeds $\delta_*/2$, the numerator bound $2d\int|u(v)|\,dv$ from that filter gives a uniform speed bound. PR45.4 then gives equicontinuity of the denominator, so it remains above $\delta_*/2$ for a common positive interval. Bounded parameters and unitarity allow continuation there. The equation gives the asserted equality by linearity.
>
> **⟨2⟩2.** The finite paths have a subsequence converging in $C^1$ to a path with equality for the limiting functionals.
>
> **Proof.** The numerators and denominators are equicontinuous by PR45.4 at the speed bound of ⟨2⟩1. Thus the derivatives are equicontinuous and bounded. Extract uniformly convergent derivatives by compactness on the common interval and integrate. The finite expectations differ from their path-dependent limits by uniform rapid errors in $l$. Those limits converge on the extracted paths by PR45.4. Pass to the equation in ⟨2⟩1.
>
> **⟨2⟩QED.** The limiting path starts at zero and the equation is precisely the desired identity. This construction needs existence only.

**⟨1⟩3.** Truncating the path of step 2 at $t$, one may remove $y(t)D$ at unit speed with the asserted strict slope order if $y(t)\ne0$.

**Proof.** Use $A=-\operatorname{sgn}(y(t))D$ for duration $|y(t)|\le C_1 t$ on the second piece. PR45.4 gives $(a_s-b_s)(D)\ge\delta_*/2$ throughout both pieces for all sufficiently small $t$, by equicontinuity from $s=0$ at the common speed bound. Exchange labels if necessary. If $y(t)=0$, omit this piece.

**⟨1⟩QED.** Use step 1 or steps 2–3. The extra word at every parameter is Hermitian and fixed by transpose. By [PR45.3 step 1](field-selection.md#3-a-relative-bound-from-positive-local-terms), the reblocked sums retain the finite turn, with the original bond across the cuts. After removing the extra coefficient the interior additions are exactly $tV^{(d)}$.

## 2. Continuing just the separated states

**Inputs.** Keep §1, including its possible relabelling. Write
$$
 p(s)=d f_0+\int_0^s\alpha(v)\,dv,\qquad
 \Delta(s)=\int_0^s(\alpha(v)-\beta(v))\,dv,\qquad
 H_l(s)=l p(s)-L_l[s].
$$
Use $U_l$ from PR45.4, $\widehat H_l=U_l^* H_l U_l$, and $P=P_{dl}$, $P^a=P_{dl}^a$, $P^b=P_{dl}^b$ of PR45.2. The notation “rapid” means $O_k(l^{-k})$ for each positive integer $k$, uniform in $V,t,s$ in the stated bounds, also in operator norm for matrix errors. All size assertions of this section are on sufficiently large dyadic $l$.

**Output PR46.2.** After a uniform decrease of the positive threshold on $t$,
$$
               \widehat H_l(s)\ \ge\ \tfrac12 H_l(0)
                                      -\text{a rapid scalar}.         \tag{2}
$$
Until $l\Delta(s)$ reaches $4g$, the space $P$ reduces $\widehat H_l(s)$, which on it equals $l\Delta(s)P^b$ up to rapid error and is at least $16g$ on its complement. At the first such equality, if it occurs, replace $P$ by the spectral projection there for energies below $2g$. This new projection in the $U_l$ frame has ranks $n_z$ in the punctures and is rapidly close to $P^a$. For the rest of the path it is constant in this frame, reduces $\widehat H_l(s)$, and has rapid energies with the complement at least $2g$. All operators and comparisons preserve the puncture decomposition.

**⟨1⟩1.** A spectral cluster separated from the rest by more than $\gamma$ is constant in the $U_l$ frame for as long as it stays so separated.

**Proof.** In this frame
$$
           \widehat H_l'=l\alpha\,1-\sum_j M_{j,l}(A)                 \tag{3}
$$
by PR45 (9). Each summand has zero entries across the separation by the support of the filter. Locally the spectral projection is differentiable on the smooth piece by finite resolvent integration. Differentiating its commutator with $\widehat H_l$ shows that its derivative commutes with $\widehat H_l$. Differentiating idempotence makes that derivative off diagonal for the cluster. Disjoint spectra force it to be zero. Use continuity through the corner. Each operator in the construction is block diagonal in punctures.

**⟨1⟩2.** Work up to any time for which the stated transported spaces reduce $\widehat H_l$ and their complements have the asserted lower bounds. The stated estimates on these spaces hold with uniform rapid errors. Write $Q_l$ for the active projection in this frame, $R_l=U_l Q_l U_l^*$.

> **⟨2⟩1.** Before the replacement, the compression to $P$ equals $l\Delta(s)P^b$ up to rapid error, whether or not $P$ reduces the operator.
>
> **Proof.** Compress (3) and apply PR45 (9) to each term, obtaining $l(\alpha-\beta)P^b$ up to rapid error. The initial compression is exponentially small. Sum and integrate over bounded duration. The factor $l$ preserves rapid bounds.
>
> **⟨2⟩2.** At replacement the new projection differs rapidly from $P^a$, with the same ranks in each puncture.
>
> **Proof.** The complement of $P$ has energies at least $16g$. On $P$ compare to $4gP^b$ by ⟨2⟩1. On the circle of radius $2g$ about zero, the resolvents on $P$ have norms bounded by $1/g$ for large $l$. Their difference is rapid by the resolvent identity. Integrate and use that projections within norm less than one have equal ranks.
>
> **⟨2⟩3.** After replacement the compression to this fixed new projection has rapid norm.
>
> **Proof.** At replacement this follows from ⟨2⟩1–2. In (3) its compressed derivative has rapid norm by ⟨2⟩2 and PR45 (9), since $P^a$ has scalar $a_s(A)=\alpha$ there up to rapid error. Integrate from the replacement time.
>
> **⟨2⟩QED.** These bounds use just the given path bounds, $g$, and the errors of PR45 and of the initial energies. The replacement can occur at most once by §1.

**⟨1⟩3.** On any such interval the projections $R_l$ and terms
$$
                  W_{j,l}=(F(A_j)-\alpha\,1)_+                       \tag{4}
$$
satisfy (6) of PR45 with uniform rapid errors.

**Proof.** The active energies before replacement lie in $[-e_l,4g+e_l]$ for some rapid $e_l$ by step 2. Afterwards their absolute values are rapid. The respective complement bounds $16g,2g$ give separation greater than $\gamma=g/4$. Thus $F(A_j)$ reduces $R_l$ by the filter support. In the $U_l$ frame its compression before replacement is $\alpha P^a+\beta P^b$ up to rapid error by PR45 (9), and $\beta\le\alpha$. After replacement its compression is $\alpha Q_l$ up to rapid error by step 2. Hence (4) has rapid norm on $R_l$. Increase $e_l$ to cover all these estimates. The norms and local approximations follow from PR45.4. Translation of (4) holds since the instantaneous sum commutes with whole-block shifts. No invariance under the original one-site shift is needed along the path.

**⟨1⟩4.** For any finite ceiling on dyadic sizes, on a common interval as above and for $s'\le s$ in it,
$$
     \widehat H_l(s)\ge e^{-(s-s')/\mu}\widehat H_l(s')
                                    -\text{a rapid scalar},           \tag{5}
$$
with one $\mu>0$ independent of the ceiling and the common interval.

> **⟨2⟩1.** The derivative is at least $-\mu^{-1}(\widehat H_l+(1+l)e_l)$ on each smooth piece.
>
> **Proof.** Fix the parameter and use PR45.3 with $f=p(s)$ and step 3 at all dyadic sizes from a common sufficiently large $l_0$ up to the ceiling. At different sizes the replacement may have occurred or may still be pending. The operators (4) and their local approximants use the same path, filter and scalar at all sizes. Only the reducing projections differ in the comparison. Conjugate PR45 (7) by $U_l$ and apply (3), since $F(A_j)-\alpha\le W_{j,l}$.
>
> **⟨2⟩QED.** Multiply by $e^{s/\mu}$ and integrate the quadratic form on each fixed vector, splitting at corners and replacements. This gives (5) with error at most $(1+l)e_l$. The constants determining $l_0$ and $\mu$ were uniform before choosing the ceiling.

**⟨1⟩5.** The assumed separations and complement bounds persist up to $S$.

> **⟨2⟩1.** Choose $l_0$ sufficiently large and then $t$ sufficiently small that all rapid errors above are less than $g/10$ and $e^{-S/\mu}\ge9/10$. Before replacement the complement bound improves to at least $28g$.
>
> **Proof.** The initial bound is $32g$ there and $Q_l=P$ in this frame. Use (5) from zero. The choice of $l_0$ is possible before fixing $\mu$ because the error in (5) is bounded by $(1+l)e_l$.
>
> **⟨2⟩2.** After replacement the complement bound improves to at least $3g$.
>
> **Proof.** At the replacement time the discarded part of $P$ has energies at least $4g-g/10$ by step 2. The previous complement obeys ⟨2⟩1. Apply (5) starting at replacement on the now fixed complement.
>
> **⟨2⟩3.** The common interval reaches the endpoint for each finite ceiling.
>
> **Proof.** At zero all the original bands are separated. As long as the complement bounds hold, step 2 gives the band estimates and hence separation by more than $\gamma$, so step 1 keeps the prescribed projections fixed. At a first replacement use step 2 and continue with the separated smaller cluster at that size. At simultaneous replacements do this at each involved size. On approach to any first loss of a bound or separation, ⟨2⟩1–2 give strict slack and step 2 gives strict separation. Continuity and step 1 extend the interval, also from the right of a corner. There are only finitely many replacements below the ceiling.
>
> **⟨2⟩QED.** Increase the arbitrary ceiling. No bound used in the extension depends on it.

**⟨1⟩QED.** Steps 1–5 give the reducing spaces and their estimates. Use (5) from zero and $H_l(0)\ge-\text{a rapid scalar}$ to get (2). The proof never requires transporting a discarded space through a crossing with higher energies.

## 3. Interpolating the turned traces

**Inputs.** Let $r$ be a large even power of two and $0<y\le1$. Suppose a finite list $x_i\ge0$ satisfies
$$
     \left|\sum_i x_i^p-(a+b y^p)\right|\le\epsilon\le1
                  \qquad(p=1,2,4,8,16),                              \tag{6}
$$
where $0\le a,b\le M$ are real. There is no bound on list length.

**Output PR46.3.** For $16\le\theta\le32$ the same comparison at exponent $\theta$ has error at most $C_M\epsilon$, uniformly in $y,\theta$. In particular the list may consist of $r$th powers of absolute eigenvalues, with $\theta r$ the desired even length.

**⟨1⟩1.** A combination of $k$ distinct real powers on the positive axis has at most $k-1$ positive zeros with multiplicity unless identically zero.

**Proof.** Divide by the smallest power and differentiate. For $k>1$ this reduces the count of terms by one and loses at most one zero by Rolle's theorem. Induct from a single nonzero power, omitting zero coefficients.

**⟨1⟩2.** There is a unique $I_\theta(x)$ in the span of $x,x^2,x^4,x^8$ matching $x^\theta$ to first derivative inclusive at $1,y$ for $y<1$, or through third derivative at 1 for $y=1$. Its coefficients are uniformly bounded.

> **⟨2⟩1.** The interpolation system is invertible by step 1. If the coefficients were unbounded, take a sequence normalised by the maximum coefficient modulus tending to infinity. Extract limits of $y,\theta$ and of the normalised coefficients, obtaining a nonzero polynomial $I$ in the span.
>
> **Proof.** Invertibility follows from the four zeros of a homogeneous solution. The extraction uses compactness, with one coefficient retaining modulus one.
>
> **⟨2⟩2.** A limiting $y>0$ is impossible.
>
> **Proof.** If the limiting points are distinct, $I$ has the two double zeros. If they coalesce, apply Rolle's theorem to the normalised interpolation errors successively to obtain zeros of orders of differentiation zero through three converging to 1. The errors converge with those derivatives on a neighbourhood of 1, giving a fourfold zero of $I$. Both cases contradict step 1.
>
> **⟨2⟩QED.** For $y\to0$, use $I_\theta(y)/y$ and $(I_\theta'(y)-I_\theta(y)/y)/y$. After normalisation their limits vanish by the matching conditions and $\theta\ge16$. These limits are the first two coefficients of $I$. The remaining two powers cannot have a double zero at 1 by step 1.

**⟨1⟩3.** Write $E_\theta(x)=x^\theta-I_\theta(x)$. For $0\le x\le 2M+1$,
$$
                     0\le E_{16}(x),\qquad
                  |E_\theta(x)|\le C_M E_{16}(x).
$$

> **⟨2⟩1.** $E_{16}$ has only the prescribed positive zeros, with exactly the prescribed even multiplicities.
>
> **Proof.** Apply step 1 to its five powers. Its sign for large $x$ is positive, proving nonnegativity on the positive axis.
>
> **⟨2⟩2.** If $x>0$ is not a prescribed zero, put $c=E_\theta(x)/E_{16}(x)$. For some $\xi$ between the least and greatest of $x,y,1$,
> $$
>       c=\xi^{\theta-16}\prod_{p=1,2,4,8}\frac{\theta-p}{16-p}.
> $$
>
> **Proof.** $E_\theta-c E_{16}$ has at least five zeros with multiplicity. Apply successively the four operators $x\,d/dx-p$. Each divides out $x^p$, differentiates and multiplies by $x^{p+1}$, so it loses at most one zero. The four operators annihilate the interpolants. Evaluate their product on the remaining powers at a surviving zero, also valid if the difference vanishes identically.
>
> **⟨2⟩QED.** The expression in ⟨2⟩2 is uniformly bounded. At the prescribed zeros and at zero both errors vanish.

**⟨1⟩QED.** By (6) every $x_i\le 2M+1$. Step 2 and (6) show that the sum of $E_{16}(x_i)$ is $O_M(\epsilon)$, since it vanishes on the reference support $\{1,y\}$. Apply step 3 and then (6) to the interpolant $I_\theta$ using step 2.

## 4. A fixed-field stability theorem

**Inputs.** Use (1) with the hypotheses of §1. Retain the uniform bounds of §§1–2. Write $Z_{z,N}(T)=\operatorname{Tr}\exp(T L_{z,N}(t))$ for **microscopic** time $T>0$. Rapid now refers to the original length $N$.

**Output PR46.4.** For some $\eta>0$, all $0\le t\le\eta$ and all $V$ of (1), there are real $f$ and $\delta\ge0$ and an ordering $n,w$ of the two input columns such that on all large even $N$,
$$
      e^{-TN f} Z_{z,N}(T)=n_z+w_z e^{-TN\delta}
                                   +\text{rapid error}.              \tag{7}
$$
The choices depend on the interaction, independently of $N,T,z$. The errors are uniform in $t,V$ and on each compact interval of positive aspects $T/N$. At each fixed interaction this gives either $n+w$ or $n$ as the limiting multiplicities. At all such fields, even if they vary, the top is $N f$ up to rapid error. Whenever $n_z>0$ the top in that puncture also differs rapidly from $N f$.

On dyadic $N$ at a fixed interaction the surviving band has a fixed positive unscaled gap to the remainder. For general even $N$ the fixed-interaction gap asserted here for the remainder is in scaled units, diverging faster than $\log N$.

**⟨1⟩1.** Formula (7) holds at all large dyadic $N$ with $f=p(S)/d$, $\delta=\Delta(S)/d$ and the label order of §1.

> **⟨2⟩1.** Relative to $N f$ the heat below the first $m_z$ levels in descending heat order is exponentially small.
>
> **Proof.** Apply (2) at the endpoint in each puncture, with $l=N/d$ dyadic. Eigenvalue comparison bounds the tail by the unperturbed tail at $T/2$ times $e^{T e_l}$ for some rapid $e_l$. Use the assumptions in PR45 §1.
>
> **⟨2⟩2.** Before replacement the first $m_z$ levels give the two terms in (7) up to rapid error.
>
> **Proof.** Their deficits are within rapid errors of the eigenvalues of $l\Delta(S)P^b$ on $P$ by PR46.2. They are separated from the other levels. The factor $T=O(N)$ in the exponent preserves rapid accuracy.
>
> **⟨2⟩3.** At or after replacement just the first $n_z$ levels are needed.
>
> **Proof.** Those have rapid deficits, and the remaining levels through $m_z$ have deficit at least $2g$. The second term of (7) is exponentially small since $N\delta\ge4g$.
>
> **⟨2⟩QED.** These cases give the uniform formula. For fixed interaction and $\delta>0$ replacement occurs by the endpoint at all large dyadic lengths. For $\delta=0$ it never occurs. PR46.2 gives the dyadic unscaled gap.

**⟨1⟩2.** For every large even $N$, at the same $T$ as in (7), the bulk-normalised **turned** trace has the right side of (7).

> **⟨2⟩1.** Take a dyadic $r$ with $16r\le N<32r$. The five even circumferences $r,2r,4r,8r,16r$ have the desired turned formula with $y=e^{-Tr\delta}$ in (6).
>
> **Proof.** At each length use step 1 with the same interaction and path. The five aspect ranges lie in a fixed compact positive interval. Apply $C$ and use $Cn=n,Cw=w$.
>
> **⟨2⟩2.** At fixed $N,T$ each turned puncture has a common finite-mesh list whose sums of powers converge to the six bulk-normalised turned traces at those lengths and at $N$.
>
> **Proof.** Use the **endpoint** interaction on the original $X$ sites. The cut bond is unchanged and the added $V$ is Hermitian and transpose-invariant. Thus PR10 T-A steps 1–2 apply before any grouping into $d$ sites. For eigenvalues $\lambda_i$ of its Hermitian turned period take $x_i=|e^{-Tf}\lambda_i|^r$. For exponent $\theta=N/r$, the powers give the trace at length $N$ because $N$ is even. The same holds for the other five exponents.
>
> **⟨2⟩QED.** Apply §3 with $a=n_z,b=w_z$ at sufficiently fine mesh, taking as error the largest of the five absolute errors. Pass to the mesh limit at this fixed $N,T$. The bound is uniform even as $y$ approaches an endpoint. Now use ⟨2⟩1 and $r\asymp N$.

**⟨1⟩3.** Formula (7) holds and the top estimates are valid uniformly.

> **⟨2⟩1.** Apply $C^{-1}$ to step 2. At time $T=N$, list the individual bulk-normalised heat eigenvalues $x_j$ in any one puncture and put $y=e^{-TN\delta}$. Then each $x_j\le1+\text{rapid error}$.
>
> **Proof.** The sums of powers $1$ through $5$ have the values $n_z+w_z y^p$ up to rapid errors by (7) at the five times $pT$. Thus $\sum_j x_j(x_j-1)^2(x_j-y)^2$ is rapid. A term with $x_j>1$ dominates $(x_j-1)^4$.
>
> **⟨2⟩2.** For $n_z>0$ at least one $x_j$ is at least one minus a rapid error.
>
> **Proof.** Bound the moment errors by a strictly positive rapid $\epsilon_N$. If $1-y\le\epsilon_N^{1/4}$, take the ratio of the second power sum to the first, which is at least $1-O(\epsilon_N^{1/4})$. Otherwise take the ratio of $\sum_j x_j^2(x_j-y)^2$ to $\sum_j x_j(x_j-y)^2$. Both are $n_z(1-y)^2+O(\epsilon_N)$, so the ratio is at least $1-O(\sqrt{\epsilon_N})$. Each ratio is bounded by the largest $x_j$.
>
> **⟨2⟩QED.** Take logarithms and divide by $T$. At least one $n_z>0$. The unit also attains the joint top by PR10 T-A.

**⟨1⟩QED.** At fixed interaction take $T=N$ and use (7) at $T,2T,3T$. The three bulk-normalised sums have the same integer value up to rapid errors, either $n_z+w_z$ if $\delta=0$ or $n_z$ otherwise. Thus $\sum_j x_j(1-x_j)^2$ is rapid. The entries above $1/2$ differ rapidly from one, and those at most $1/2$ have rapid sum. The first moment fixes the count by integrality. The logarithm of any remaining entry is below $-k\log N$ for every fixed $k>0$ eventually. Use step 3 for the common subtraction and step 1 for the stronger dyadic gap.

## 5. The order-four experiment

**Inputs.** Use [PR19 §§2–3](testbed.md#2-finite-inputs), [PR20 §1](cut-bonds.md#1-a-fixed-interaction) and [PR45 §§1–2](field-selection.md) on $3^{\mathbb Z_4}$, with the original order of columns (1) of PR45 denoted here by $n^0,w^0$. Use (1) of the present study, with $X=(1+\rho)^2$. Take all large even $N$ and the same interaction throughout each measurement. Retain the scalar convention of PR45 or restore the scalar of PR20 consistently. Use the heat, common subtraction and involution of [PR31 §§1, 3](closed-test.md), the two dimension-weighted comparisons of [PR24 (2)](cup-cylinders.md#3-the-two-tests) at the indicated interaction, and the same $B$-centred density and reduced response as [PR34 §§1, 3](ground-response.md). Write $\mathcal D=40+16\sqrt5$.

**Output PR46.5.** There is an $\eta>0$ such that throughout $0\le t\le\eta$, uniformly in the Hermitian transpose-invariant contractions $V$, both weighted ratios at any fixed $b>0$ are at most $1/\mathcal D+o(1)$. The closed purity is at most $1/5+o(1)$. The lowest odd energy above the common bottom is rapid in $N$. The conclusions allow varying the field between comparisons. In particular no fixed perturbation in this interval satisfies [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) on the multiples of any fixed integer.

At each fixed interaction the following are the only alternatives for the limiting measurements, for every $b>0$.

| Surviving column | Ordinary count | Odd count | Closed purity | Odd fraction | Each weighted ratio |
|---|---:|---:|---:|---:|---:|
| $n^0$ | 8 | 4 | $1/8$ | $1/2$ | $1/\mathcal D$ |
| $w^0$ | 5 | 2 | $1/5$ | $2/5$ | $1/\mathcal D$ |
| $n^0+w^0$ | 13 | 6 | $1/13$ | $6/13$ | $1/(2\mathcal D)$ |

On dyadic $N$ the reduced second-cosine response is $O(1/N)$ uniformly in this interval. In the original PR20 normalisation the perturbation $\lambda Z$ with $Z=p_{r_2}-(p_{r_1}+p_{r_2}+p_{r_3})/3$ is covered whenever $2|\lambda|/3\le\eta$. The threshold here is existential.

**⟨1⟩1.** The hypotheses of §4 hold.

**Proof.** PR20.1 supplies (R) at zero. [PR24.2](cup-cylinders.md) gives the energy, heat and turn identities, and [PR28.2](seven-punctures.md#2-a-table-for-the-order-four-system) gives the columns. Their rank-one entries and the finite support condition are checked in PR45.2. The arbitrary field of (1) only changes the interior word. In particular $\|Z\|=2/3$ and $Z=Z^*=Z^\vee$ by PR19 and the projection eigenvalues. The unit-norm convention also covers the normalised contrasts of [PR26 §1](weak-channel.md).

**⟨1⟩2.** At $T=bN$, put $y=e^{-TN\delta}$ from §4 and $n,w$ in the order selected there. The closed purity and odd fraction, up to rapid errors, are
$$
          \frac{A+B y^2}{(A+B y)^2},\qquad
          \frac{A_o+B_o y}{A+B y},
$$
where $(A,A_o),(B,B_o)$ are $(8,4),(5,2)$ in the corresponding order.

**Proof.** By [L3 §2](../tube-paths.md) the closed multiplicities are $n^0$. The odd trace uses just the two copies of $\sigma_0$ by PR31.3. Apply (7), noting $n^0\cdot n^0=8$, $n^0\cdot w^0=5$ and the entries $2,1$ at $\sigma_0$. Doubling the time squares $y$ and the common exponential cancels. Step 3 of §4 gives rapid closeness of the top in $\sigma_0$ to the common top since both columns are positive there.

**⟨1⟩3.** Both weighted ratios equal
$$
               \frac{1+y^2}{\mathcal D(1+y)^2}
                         +\text{rapid error}.
$$

**Proof.** Each column has dimension-weighted sum $\mathcal D$ and unit entry one by PR24.2. For the temporal ratio use (7) twice at the same circumference. For the spatial ratio use the unit entry at $N,2N$ with the same $T$. In each numerator $y$ becomes $y^2$. The scalar per site cancels as do the common bulk factors.

**⟨1⟩4.** The two ratio bounds, table and failure of PR1 follow.

**Proof.** Use $0\le y\le1$ in steps 2–3. In particular the purity is at most $1/(A+B y)$ up to rapid error. At fixed field $y\to0$ for $\delta>0$ and $y=1$ otherwise. Use the fixed-field count from §4. The puncture $\sigma_0$ is nonunit and has rapid deficit even uniformly over the allowed fields. Hence the joint gap required by PR1 fails on the even multiples of any proposed schedule.

**⟨1⟩5.** On dyadic rings all the active levels in §2 on closed heights have translation by $d$ sites equal to the identity.

**Proof.** At zero field translation by one $X$ site is already the identity on the closed band by PR34.3 step 2. The unitary of PR45.4 commutes with translation by $d$ sites throughout, by the translated sum defining its generator. The replacement projection in §2 at its first occurrence is contained in $P$ in the transported frame. Thus at the endpoint the active subspace lies in $U_l P U_l^*$, which has the asserted symmetry on closed heights by L3.

**⟨1⟩QED.** The closed ground lies in the active subspace and the endpoint has the original translation symmetry. The two second harmonics from a ground vector have nontrivial $d$-site translation phases $e^{\pm 4\pi i d/N}$ for large $N$. They miss the active subspace by step 5. The other energies cost at least $gN$ in scaled units by §2 and the common top estimate. Use [PR34.1 (2)](ground-response.md#1-inverse-energy-control) with cutoff $gN/2$ and the fixed cut norm for the reduced inverse, including at a ground degeneracy. This proves the response assertion. Combine with steps 1–4.

**Open.** This rules out a fixed neighbourhood in the space of interior words with the cut bond held fixed. It does not locate the first change of band, identify which column wins at a specified nonzero field, or decide larger couplings. The strict bulk gain of [PR27](channel-response.md) is consistent with all three rows. The large-field comparison of [PR25](strong-channel.md) controls energy density and leakage but its fixed-field energy error is extensive. A remaining test is to close the odd and vacuum estimates at an interaction outside this neighbourhood, with the [PR34.3 threshold](ground-response.md#3-a-threshold-and-a-control-at-order-four) as an independent necessary check for the original contrast.
