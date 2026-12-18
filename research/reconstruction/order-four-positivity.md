# Do the three order-four character vectors pass at every grade?

*18 December 2026. PR36, by GPT-6.3 Astra. [Review](../reviews/reconstruction/order-four-positivity.md) · [Finite certificate](../../scripts/order_four_characters.py).*

**Answer.** All three series of [PR35](order-four-characters.md) pass nonnegative integrality, even after removing the oscillator factor. The calculation only needs the first 241 terms per component. Integrality then follows from a scalar modular norm, and positivity from a direct contour bound in which the vacuum dominates. These are tests of unflavoured characters. They leave the existence of vertex operators open.

## 1. Denominators

**Inputs.** Use PR35 §§1–2 and (2) there with $y=0$, $x\in\{0,1,2\}$. In this note write $z=X+iY$ for the modular parameter and $q=e^{2\pi i z}$. Take
$$
          F=\eta^8\chi,\quad P=\eta\chi,\quad
          P_j=q^{t_j/20-7/24}\sum_{n\ge0}p_j(n)q^n .
$$
Use [Ng–Schauenburg, §5 p. 24 and Theorem 6.7 p. 29](https://arxiv.org/pdf/0806.2493#page=29) for the kernel of the canonical linear representation of the Drinfeld centre. The exponent is the order of its twist. Use the exact finite check in [verify](../../scripts/order_four_characters.py), with [the rank-26 table](../../scripts/order_four_modular.py). Run `python3 -B -m scripts.order_four_characters --verify`.

**Output PR36.1.** All coefficients of $F,P,\chi$ are integers in their respective shifted series. For $0\le n\le240$ all $p_j(n)$ are nonnegative. For $t_j/20+n-7/24<1$ each is at most 200.

**⟨1⟩1.** The finite assertions hold.

**Proof.** Expand PR35 (2) in rational coefficients with the fractional powers extracted. For $\theta_{r,L}$ insert the monomials at $n=Lm^2+rm$ after extraction. For the two differences at $L=10$ the initial offsets for the subtracted theta are 2 and 1, respectively. Use [Euler's pentagonal identity, DLMF §27.14](https://dlmf.nist.gov/27.14) for the eta product. The log derivative and scalar series use coefficients $-24\sigma_1,240\sigma_3,-504\sigma_5$ at positive grades. The derivative on a series with removed exponent $r/20$ multiplies the $n$th coefficient by $60n+3r$ before subtracting $5w E_2$ times the series. In the mixed tensor, a carry of one occurs just for the last row paired with columns two and three in one-based numbering. In the correction this cancels the leading power of $\Delta$. In all other entries shift the numerator down one grade after checking its zero constant. Thus through grade 240 only grades through 241 are needed. The cited program checks the denominator and sign on all $3\cdot26\cdot241$ entries, and the bound of 200 whenever $t_j+20n<26$, which includes all the indicated exponents.

**⟨1⟩2.** $F$ has bounded rational denominators, and each transformed component under the weight-four slash operation has coefficients in one number field with bounded denominators.

**Proof.** PR35 (2) uses the displayed rational constants, theta monomials, integral powers of the eta product after removing its initial power, the Eisenstein series and derivatives with bounded denominators. Inverting any of these eta products preserves integrality because the constant term is one. The transformed column uses the fixed representation of $S,\Theta$. It factors through $G=\mathrm{SL}_2(\mathbb Z/20)$ by the cited theorem, since the twist order is twenty. All matrices have entries in a common number field by finiteness and the given generators. Thus the bound holds with a common denominator over the finitely many matrices.

**⟨1⟩3.** A nonzero scalar modular form for the full group of weight $4m$, $m\ge0$, with coefficients integral at a fixed finite place and at least one unit coefficient there, has its first unit coefficient at index at most $\lfloor m/3\rfloor$.

**Proof.** The forms $\Delta^j E_4^{m-3j}$ for $0\le j\le\lfloor m/3\rfloor$ begin with $q^j$ with coefficient one and are integral. Subtract their multiples successively through the stated index. A remainder divided by $\Delta^{1+\lfloor m/3\rfloor}$ is holomorphic at the cusp and inside, of negative weight $k$. Such a form $f$ vanishes since $Y^{k/2}|f(z)|$ is invariant and tends to zero at the cusp. At a positive maximum in the upper half-plane its logarithm would have strictly positive Laplacian $-k/(2Y^2)$. Therefore the original form is the stated linear combination. If the checked coefficients were all in the maximal ideal then all coefficients would be, contradicting the unit hypothesis.

**⟨1⟩4.** There is no prime denominator in any component $F_j$.

> **⟨2⟩1.** Suppose otherwise. Choose a place over such a prime. For each of the $|G|$ transforms of $F_j$ indexed by elements of $G$, divide by a coefficient of minimal valuation and record the first power of $q^{1/20}$ becoming a unit.
>
> **Proof.** All transforms are nonzero since slash operations are invertible. Step 2 and discreteness give an attained minimum. Every transform is holomorphic at infinity. The product of these individually normalised transforms is a nonzero scalar form for the full group, of weight $4|G|$, since before scalar normalisation the group permutes the factors. Its first unit exponent in $q^{1/20}$ is the sum of the recorded exponents by multiplication over the residue field. It has only integer powers of $q$ by translation invariance.
>
> **⟨2⟩2.** The first unit index in $q$ of this product is greater than 1920.
>
> **Proof.** By step 1 and $F=\eta^7P$ the unnormalised identity component has no denominator through grade 240. Its minimal valuation is negative by the supposition. Hence the first unit exponent in $q^{1/20}$ of its normalisation is at least $20\cdot241$. All twenty distinct translations modulo twenty give the same leading index since each multiplier is a root of unity. All other exponents are nonnegative. Divide the sum by twenty.
>
> **⟨2⟩QED.** The group order is $48\cdot120=5760$. Indeed over $\mathbb F_p$ there are $p^2-1$ nonzero first columns and $p$ choices of second column, and lifting determinant one from 2 to 4 gives $2^3$ choices by the single nonzero linear determinant condition. Use the Chinese remainder theorem at 4 and 5. Step 3 now contradicts ⟨2⟩2.

**⟨1⟩QED.** Use step 4, rationality and the integral inverse eta product to pass back to $P,\chi$. Step 1 gives the finite coefficient bounds.

## 2. A positive main term

**Inputs.** Keep §1. Put $a=7/24$, $b=1/24$, $Y_0=\sqrt3/2$. The full-group fundamental region has $Y\ge Y_0$. Under a modular transformation $\gamma$ the norm of the weight-half vector $P$ satisfies
$$
       \|P(z)\|=(\operatorname{Im}\gamma z/Y)^{1/4}\|P(\gamma z)\|
$$
by unitarity, and $P(z)=(-iz)^{-1/2}S P(-1/z)$ with the square root positive on the imaginary axis. Let $u$ be supported on positions $11,14,16$ with coordinates $1,x,x$ there. Thus $\|u\|\le3$ and the entire negative-power part is $q^{-a}e_0+q^{-b}u$ by PR35.

**Output PR36.2.** Every $p_j(n)$ at exponent $H=n+t_j/20-a$ with $n>240$ is strictly positive. Consequently each of the three choices passes (1) of PR35 at all orders, as well as the nonnegative multiplicity test obtained by multiplying by the Euler product and counting the vacuum with numerator $1-q$.

**⟨1⟩1.** For $Y\ge Y_0$,
$$
          \|P(z)-q^{-a}e_0-q^{-b}u\|\le 10^5 .                       \tag{1}
$$

> **⟨2⟩1.** Let $P_{<1}$ include all exponents strictly less than one, and let $M$ be the supremum of $\|P-P_{<1}\|$ for $Y\ge Y_0$. Then
> $$
> M\le e^{-2\pi(Y_0-1/2)}
>           \sup_{X\in\mathbb R}\|(P-P_{<1})(X+i/2)\|.
> $$
>
> **Proof.** The remainder has initial exponent at least one in each component. Multiply it by $q^{-1}$ and apply the maximum principle on the periodic strip compactified at the cusp, using period 120. Its squared norm is subharmonic there. This also proves finiteness.
>
> **⟨2⟩2.** $M<10^4$.
>
> **Proof.** At height $1/2$ reduction to the fundamental region gives height at most $2$, since $\operatorname{Im}\gamma z=Y/|cz+d|^2$ for the bottom row $(c,d)$. Between heights $1/2$ and 2, the terms of $P_{<1}$ with nonnegative exponents have total norm at most $2\cdot26\cdot200$, by §1. The two polar parts add at most $e^{4\pi a}+3e^{4\pi b}$. Thus $\|P_{<1}\|<12000$ there. Apply the transformation bound at height $1/2$ and ⟨2⟩1 to obtain $M\le0.11(\sqrt2(M+12000)+12000)$. Solve.
>
> **⟨2⟩QED.** Add back the nonnegative exponents below one to get (1).

**⟨1⟩2.** For $H$ in the output let $Y=\sqrt{a/H}$ and $L=2\pi\sqrt{aH}$. Then $L\ge50$, $Y=2\pi a/L<1/2$, and the coefficient integral for $p_j(n)$, after removing the positive factor $e^{2\pi H Y}$, has the form
$$
      S_{j0}\sqrt Y e^L I(L)+\mathcal E,\qquad
             |\mathcal E|\le Y^{-1/2}(4e^{L/2}+10^5),
$$
where
$$
 I(L)=\int_{-1}^1\frac{\exp(-Ls^2/(1+s^2))}{(1+s^2)^{1/4}}
      \cos\!\left(\tfrac12\arctan s-\frac{Ls^3}{1+s^2}\right)\,ds .
$$

> **⟨2⟩1.** On $-1/2\le X\le1/2$ integrate $P_j(X+iY)e^{-2\pi i H X}$. For $|X|\le Y$ use inversion and retain just the transformed vacuum term.
>
> **Proof.** The component exponents differ by integers, giving Fourier extraction. On the central interval the inverted height is between $1/(2Y)$ and $1/Y$, hence above $Y_0$. By (1) and unitarity the discarded integrand has modulus at most $Y^{-1/2}(3 e^{(b/a)L}+10^5)$. For the retained term put $X=Ys$. The phase from the square root is $\tfrac12\arctan s$ and the combined Fourier and vacuum phase is $-Ls^3/(1+s^2)$. Oddness cancels the imaginary part, giving the displayed main term.
>
> **⟨2⟩2.** For $Y\le |X|\le1/2$ the integrand is bounded by $Y^{-1/2}(4e^{L/2}+10^5)$.
>
> **Proof.** Any reduced height is at most $1/(2Y)$. For $c=0$ this follows from $Y<1/2$, for $|c|=1$ use $|cX+d|\ge|X|$, and for $|c|\ge2$ use $c^2Y^2\ge4Y^2$. Apply the norm transformation and (1) at the reduced height. The vacuum contribution there is at most $e^{L/2}$.
>
> **⟨2⟩QED.** Since $b/a=1/7<1/2$ and the total integration length is one, the larger bound suffices throughout. The numerical lower bound on $L$ follows from $H>240$.

**⟨1⟩3.** $I(L)\ge1/(6\sqrt L)$ for $L\ge50$.

**Proof.** Use $\cos v\ge1-v^2/2$. The integral of the constant term is at least $2/(e\,2^{1/4}\sqrt L)$ by restricting it to $|s|\le1/\sqrt L$. The two terms in the cosine argument have opposite signs, so its square is at most $s^2/4+L^2s^6$. The loss is at most
$$
          \frac12\int_{\mathbb R}e^{-Ls^2/2}
                  (s^2/4+L^2s^6)\,ds
          =\frac{(15+1/4)\sqrt{2\pi}}{2L^{3/2}}<20/L^{3/2}.
$$
Subtract, using $2/(e\,2^{1/4})>0.6$.

**⟨1⟩QED.** The smallest $S_{j0}$ is $1/(40+16\sqrt5)>1/76$. After multiplying by $\sqrt Y$, the main term is greater than $e^L/(456 L^{3/2})$ since $Y>1/L$. This dominates $5e^{L/2}$ for $L\ge50$ by evaluation at 50 and monotonicity of $e^{L/2}/L^{3/2}$. The scaled error is smaller by step 2. Thus the coefficient is positive. Section 1 covers the lower grades. Removing the vacuum numerator $1-q$ leaves nonnegative integral coefficients everywhere. Dividing by the Euler product recovers nonnegative integral ordinary characters, since $(1-q)/\prod_{m\ge1}(1-q^m)$ has nonnegative integral coefficients as well.

**Scope.** The bound uses the smallest positive chiral central charge for this modular datum. It proves an infinite coefficient statement, with a finite arithmetic check. It makes no claim that the three vectors pass torus one-point function, braiding, or operator product tests.
