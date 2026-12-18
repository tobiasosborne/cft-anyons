# Can trivalent vertices change the dynamical exponent at an isotropic point?

*18 December 2026. A98, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Which assumptions about a scaling limit, in addition to the local quarter-turn identity, would force a linear time scale? Can one see the failure of these assumptions in finite spectra?

## 1. Turning the heat trace

**Inputs.** Let $\mathcal D>1$ and let $z$ range over finitely many labels of dimensions $d_z\ge1$ including the unit with $d_1=1$. At each integer $n\ge3$ let $T_{z,n}$ be a finite-dimensional positive semidefinite operator, $\lambda_n=\|T_{1,n}\|>0$, $a_n=\log\lambda_n$. Require $a_n\ge-C_0 n$ and the turned unit equation for all integers $n,m\ge3$,
$$
      F_1(m,n)=\mathcal D^{-1}\sum_z d_z F_z(n,m),
      \qquad F_z(n,m)=\operatorname{Tr}T_{z,n}^{m}.                    \tag{1}
$$
This is the unit identity used in [A97 §1](square-detector.md). No identification of eigenvectors on different rings is assumed.

**Output A98.1.** All eigenvalues are at most $\lambda_n$. There is a finite $f=\lim_n a_n/n$, with $w_n=a_n-nf\ge0$. The transfer matrices of A97.2 meet these inputs.

**⟨1⟩1.** $d_z F_z(n,m)\le\mathcal D^2 F_1(n,m)$.

**Proof.** Bound the term by the sum in (1). Use (1) with $m,n$ exchanged and retain the unit term. Take $m$-th roots at each fixed $n$ and send $m$ to infinity for the spectral bound.

**⟨1⟩2.** $a_{p+q}\le a_p+a_q$ for $p,q\ge3$.

**Proof.** On circumference $m$ write the weighted trace at power $p+q$ as a sum over eigenvalues. The product of the weighted traces at $p$ and $q$ dominates this sum termwise on the diagonal since $d_z^2\ge d_z$. Equation (1) gives $F_1(p+q,m)\le\mathcal D F_1(p,m)F_1(q,m)$. Take $m$-th roots and send $m$ to infinity.

**⟨1⟩3.** $f=\inf_{p\ge3}a_p/p$ is finite and equals the limit.

**Proof.** The lower bound is an input. For fixed $p$ divide $n$ into blocks of length $p$ and one remainder between 3 and $p+2$. Apply step 2 and take an upper limit, then the infimum in $p$.

**⟨1⟩QED.** For A97.2 use (1) there through its unit-row argument. The two products of normalised cups have overlap of modulus $d^{1-n}$, since their pairing closes one loop. The sandwich on the first of these vectors has expectation at least $(1+d-\lambda)^{2n}d^{2-2n}$ by keeping the second vector in the other layer. Here $\lambda$ is the face parameter of A97.2. The base $1+d-\lambda$ is strictly positive in that range. This gives the remaining linear lower bound. Steps 1–3 prove the assertions.

## 2. A test of the time scale

**Inputs.** Use §1 with a positive time unit $t_n\to\infty$ in transfer periods. For an eigenvalue $b>0$ define its scaled energy $E=t_n\log(\lambda_n/b)$, and put $E=\infty$ for $b=0$. Let $Z_{z,n}(\beta)$ be the sum of $e^{-\beta E}$ with multiplicity at $\beta>0$. Assume the following for all sufficiently large $n$.

- $\sum_z d_z Z_{z,n}(1)\le C_1$.
- Every energy with $z\ne1$ is at least a common $g>0$.
- For each $k$, the $k$th smallest unit energy stays bounded once $n$ is sufficiently large, with a bound allowed to depend on $k$.

**Output A98.2.** $t_n\ge c n$ for some $c>0$. Along any subsequence with $t_n/n\to\infty$ one must have $t_n w_n\to\infty$. Consequently, if $w_n=O(1/t_n)$ then $t_n$ is bounded above and below by positive multiples of $n$. In particular a power $t_n=n^z$ would have $z=1$.

**⟨1⟩1.** The first two inputs on energies bound $n/t_n$ above.

**Proof.** On a square (1) gives
$$
     \sum_{z\ne1}d_z Z_{z,n}(n/t_n)
              =(\mathcal D-1) Z_{1,n}(n/t_n)\ge\mathcal D-1 .
$$
For $n/t_n\ge1$ the left side is at most $C_1 e^{-g(n/t_n-1)}$. This gives the stated bound.

**⟨1⟩2.** Suppose $t_n/n\to\infty$ on a subsequence and set $m=\lceil t_n\rceil$. Then $Z_{1,m}(n/t_m)\to\infty$.

**Proof.** Step 1 holds at every sufficiently large size, so $n/t_m\le n/(cm)\to0$. For fixed $k$ the first $k$ terms of this trace each tend to one by the last input. Take $k$ arbitrarily large.

**⟨1⟩3.** Along this subsequence $m w_n\to\infty$.

**Proof.** Remove the leading eigenvalues in (1). The terms containing $f$ cancel, giving
$$
 Z_{1,m}(n/t_m)
    =\frac{e^{m w_n-n w_m}}{\mathcal D}
                  \sum_z d_z Z_{z,n}(m/t_n)
    \le \frac{C_1}{\mathcal D}e^{m w_n}.
$$
Use $w_m\ge0$ and $m/t_n\ge1$. Apply step 2.

**⟨1⟩QED.** Since $m/t_n\to1$, step 3 proves the divergence. The extra bound excludes every unbounded subsequence of $t_n/n$ by further selection. Apply step 1.

## 3. A separate correlation test

**Inputs.** Let $G:\mathbb Z^2\to\mathbb C$ be a plane correlation with $G(i,j)=G(j,-i)$. For $\alpha,z>0$ assume
$$
     n^\alpha G(\lfloor nx\rfloor,\lfloor n^z t\rfloor)\to F(x,t)
$$
locally uniformly off the origin, including across both axes. Suppose $F$ is locally bounded there and nonzero at some $(x,t)$ with $xt\ne0$.

**Output A98.3.** $z=1$.

**⟨1⟩1.** If $z>1$, take $m=\lfloor n^z\rfloor$. For $i=\lfloor nx\rfloor,j=\lfloor n^zt\rfloor$ the rescaled points $(j/m,-i/m^z)$ tend to $(t,0)$.

**Proof.** $m\sim n^z$ and $n/m^z\to0$.

**⟨1⟩2.** If $z<1$, take $m=\lceil n^{1/z}\rceil$. The same points tend to $(0,-x)$.

**Proof.** $m^z\sim n$ and $n^z/m\to0$.

**⟨1⟩QED.** In either case $m^\alpha G(j,-i)$ is bounded by the local uniform hypothesis and $m/n\to\infty$. Rotating and multiplying by $(n/m)^\alpha$ would give $F(x,t)=0$ at the chosen point.

**Scope.** The square trace identity by itself permits coexistence of different phases, a vanishing scaled charge gap, or only finitely many states in bounded bands. None of the three spectral assumptions in §2 or the scaling assumption in §3 has been established here for the trivalent model. The two tests have separate inputs.
