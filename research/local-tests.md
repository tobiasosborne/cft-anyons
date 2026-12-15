# Local tests on a translation-invariant Temperley–Lieb vacuum

*14 December 2026. Argument by GPT-6.3 Astra, rederived and typeset by Sonnet 5.5. [Review and scope](reviews/local-tests.md).*

**Question.** For a fixed filter on a periodic Temperley–Lieb ring, which local vacuum numbers are equivalent to the spectral targets of [R18](moments.md), and which local number does a bounded second commutator impose with no spectral target assumed?

## 1. Setting

Let $N\ge6$, $d>0$ and $r\in\mathbb Z/2N$. The operators $U_r=U_r^*$ obey $U_r^2=dU_r$ and $U_rU_{r\pm1}U_r=U_r$, and commute at distance at least $2$. Fix real $a\ne0$. Put $S=a\sum_rU_r$, $\lambda=\min\operatorname{spec}S$, $G=S-\lambda$, $\kappa=\tfrac N{2\pi}$, $H=\kappa G$. Take $W$, $E_k$, $D(q)$ and $F_k$ as in [R17](filter.md), with $W(1)=2$, $W(-1)=0$ and zero of order $m$ at $-1$. Put $\tau_j=[U_{j+2},[U_j,U_{j+1}]]$, $B_j=2U_j+\tau_{j-1}$ and $B(q)=\sum_re^{iqr}B_r$.

- **(G)** $\Omega$ is a unit vector with $G\Omega=0$, and $\omega=\langle\Omega,\cdot\,\Omega\rangle$.
- **(T)** $\omega$ is invariant under $U_r\mapsto U_{r+1}$ on words of length at most $7$.

By (T) the numbers $u=\omega(U_0)$, $b=\omega(\{U_0,U_1\})$ and $\tau=\omega(\tau_0)$ do not depend on position. Let $M_1(p)=\omega([D(-p),[S,D(p)]])/2N$ as in R18, and $v=\sin^2\frac p2$.

## 2. Results

**R20 [reviewed].** Assume (G) and (T).

1. For every $p\in\frac\pi N\mathbb Z$, $M_1(p)=v(A+Bv)$ with $A=4a(2u+3\tau-db)$ and $B=-16a\tau$.
2. Let $m\ge3$. Then $F_1\to0$ and $F_2\to2c$ hold if and only if $\tau\to-\frac{2c}{3\pi a^3}$ and $N^2(2u+3\tau-db)\to-\frac{2\pi c}{3a^3}$. Then $F_k\to\frac c6k^2(k^2-1)$ for every fixed $k$.
3. Suppose $\|\operatorname{ad}_H^2(E_{\pm1})\Omega\|=O(1)$. Then $\|B(\pm\frac\pi N)\Omega\|=O(N^{-1})$. So for every fixed local word $Z$, $\omega([\sum_jB_j,Z])=O(N^{-1})$, and the same holds for $\sum_j\tau_j$.
4. Under the hypothesis of 3, $\omega([\sum_jB_j,[S,B_0]])=O(N^{-2})$.

## 3. Proof

**Item 1.** In the sum over three bond indices, translate the middle one to zero by (T) and let the innermost one be $s=\pm1$. Jacobi with $[U_{i+1},U_{i-1}]=0$ gives $[U_{i-1},[U_i,U_{i+1}]]=-\tau_{i-1}$. Also $[U_i,[U_i,U_{i+1}]]=d\{U_i,U_{i+1}\}-2U_i$ and $[U_{i+1},[U_i,U_{i+1}]]=2U_{i+1}-d\{U_i,U_{i+1}\}$. For $s=1$ the values $\omega([U_r,[U_0,U_1]])$ at $r=-1,0,1,2$ are $-\tau,\ db-2u,\ 2u-db,\ \tau$, with phases $e^{ip(s-r)}=e^{2ip},e^{ip},1,e^{-ip}$. For $s=-1$ use $[U_0,U_{-1}]=-[U_{-1},U_0]$. The values at $r=-2,\dots,1$ are $\tau,\ 2u-db,\ db-2u,\ -\tau$, with phases $e^{ip},1,e^{-ip},e^{-2ip}$. Summing,
$$M_1=a\big[-2\tau\cos2p+2(db-2u+\tau)\cos p+2(2u-db)\big].$$
The $e^{2ip}$ coefficient is $-a\tau$ and the $e^{ip}$ coefficient is $a(db-2u+\tau)$. Put $\cos p=1-2v$ and $\cos2p=1-8v+8v^2$. The constant term cancels, the $v$ coefficient is $4a(2u+3\tau-db)$ and the $v^2$ coefficient is $-16a\tau$.

**Item 2.** Let $t_k=e^{-i\pi k/N}$, $v_k=\sin^2\frac{\pi k}{2N}$ and $\rho_k=\frac14|W(t_k)|^2\to1$. By R17 Steps 1 and 2 and item 1,
$$F_k=\frac{a^2N^4}{4\pi^3}\rho_kv_k(A+Bv_k)+O(N^{4-2m}).$$
The last term vanishes as $m\ge3$, using that $v(A+Bv)$ is bounded on $[0,1]$. Put $x_N=N^2A$. Then $|B|$ is bounded by locality, and $F_1\to0$ makes $x_N$ bounded. Since $N^2v_k\to\frac{\pi^2k^2}4$,
$$F_k=k^2X_N+k^4Y_N+o(1),\qquad X_N=\tfrac{a^2x_N}{16\pi},\quad Y_N=\tfrac{\pi a^2B}{64}.$$
Now $F_1\to0$ and $F_2\to2c$ say $X_N+Y_N\to0$ and $4X_N+16Y_N\to2c$, that is $Y_N\to\frac c6$ and $X_N\to-\frac c6$. This reads $B\to\frac{32c}{3\pi a^2}$ and $x_N\to-\frac{8\pi c}{3a^2}$. Insert $B=-16a\tau$ and $A=4a(\dots)$. Conversely, convergence of $X_N$ and $Y_N$ to $\mp\frac c6$ makes them bounded, so the expansion holds for every fixed $k$ and gives $\frac c6(k^4-k^2)$.

**Item 3.** The identity $[\sum_lU_l,C_s]=i(B_{s+1}-B_s)$ of [R17′](filter.md) with $C_s=i[U_s,U_{s+1}]$, together with $[S,D(q)]=ia(1-e^{iq})\sum_se^{iqs}C_s$, gives
$$\operatorname{ad}_S^2D(q)=4a^2\sin^2\tfrac q2\,B(q).$$
Since $H\Omega=0$, $\operatorname{ad}_H^2(E_k)\Omega=\kappa^2\operatorname{ad}_S^2(E_k)\Omega$. With $E_k=\frac{\kappa a}2(W(t)D(p)+W(-t)D(p+\pi))$,
$$\operatorname{ad}_H^2(E_k)\Omega=2\kappa^3a^3\big(W(t)\,v\,B(p)\Omega+W(-t)(1-v)B(p+\pi)\Omega\big).$$
A shift of both indices multiplies $\langle B(p)\Omega,B(p+\pi)\Omega\rangle$ by $-1$, so by (T) on words of length $6$ it vanishes. The squared norm is therefore the sum of two non-negative terms. For $k=\pm1$ the first has $\kappa^6v^2\sim\frac{N^2}{1024\pi^2}$ and $|W(t)|^2\to4$. Boundedness gives $N^2\|B(\pm\frac\pi N)\Omega\|^2=O(1)$. No target and no order $m$ is used.

Let $Z$ be a word of fixed length supported in $[-L,L]$ and $J=\{j:|j|\le L+2\}$, the only sites with $[B_j,Z]\ne0$. With $p=\frac\pi N$,
$$\|[B(0),Z]-[B(p),Z]\|\le\sum_{J}|e^{ipj}-1|\,\|[B_j,Z]\|=O(N^{-1}),$$
while $|\omega([B(p),Z])|\le\|Z\|(\|B(-p)\Omega\|+\|B(p)\Omega\|)=O(N^{-1})$. So $\omega([B(0),Z])=O(N^{-1})$. Now $B(0)=\frac2aS+\sum_j\tau_j$ and $\omega([S,Z])=0$ since $S\Omega=\lambda\Omega$. This proves item 3.

**Item 4.** Put $m_B(p)=\omega([B(-p),[S,B(p)]])/2N$. As $G\Omega=0$, with $X=B(p)$ it equals $(\langle X^*GX\rangle+\langle XGX^*\rangle)/2N\ge0$, which is real and symmetric in $p$. By (T) on words of length $7$ and locality, $m_B(p)=\sum_{|n|\le4}\beta_ne^{inp}$ with $\beta_n=\omega([B_0,[S,B_n]])$ bounded independently of $N$. Reality and evenness hold at $2N\ge12$ points, above the $8$ zeros of a degree-four trigonometric polynomial. So $m_B(p)=\sum_n\beta_n\cos np$, $m_B'(0)=0$ and $|m_B''|\le K$. Since $\|G\|\le2\|S\|\le4N|a|d$,
$$m_B(\tfrac\pi N)\le\frac{\|G\|}{2N}\big(\|B(\tfrac\pi N)\Omega\|^2+\|B(-\tfrac\pi N)\Omega\|^2\big)=O(N^{-2}).$$
Taylor gives $m_B(0)\le m_B(\frac\pi N)+\frac K2(\frac\pi N)^2$. Finally $m_B(0)=\sum_n\beta_n=\omega([B(0),[S,B_0]])$ by (T). $\square$

## 4. Scope

**The factor of two.** For $m\ge3$ the coefficient of $v^2$ in $M_1$ is $B$. For the symmetric three-tap question, [R16](folding.md) instead combines the two branches into $s(A+2Bs)$, where $s=v(1-v)$. This doubles the quadratic coefficient in the variable $s$ and accounts for $-3\pi a^3$ in [R15](flux.md) versus $-3\pi a^3/2$ here. The three-tap prescription cannot meet the nonzero targets in this ground state.

**Rates.** Item 3 gives $O(N^{-1})$ for a fixed local word $Z$. Averaging the phases at $p$ and $-p$ improves the replacement of the commutator by its zero-frequency value to $O(N^{-2})$, but the norm estimate itself remains $O(N^{-1})$. Item 4 obtains the stronger rate for $Z=[S,B_0]$ using the additional double-commutator argument.

**Link to R18.** With $M_4$ of R18, $M_4(p)=\frac{16a^4v^2}{2N}(\|B(p)\Omega\|^2+\|B(-p)\Omega\|^2)$. So item 3 is the second-order smooth-branch condition $M_4(\pm\frac\pi N)=O(N^{-7})$ that R18 left to locality.

**Diagnostic.** The [exact coefficient test](../tests/test_filter.py) takes $U_i$ to be identity minus the adjacent transposition on a ten-qubit ring, so $d=2$. In a translation-invariant orbit sum it expands all commutators and checks both nonconstant Fourier coefficients directly. This checks signs and factors. The vector need not be a ground vector.

**Later development.** [R21](flux-obstruction.md) rules out the joint limits of item 2 and the stationarity condition of item 3 for the negative half-$E_8$ and Fibonacci chains. The witness contradicts stationarity for a fixed combination of local words. The specific decay rate for the double commutator of item 4 is a separate question. [H14](parity.md) supplies (G) and (T) for half-$E_8$. By [the disk argument](disk.md) every quantity tested here agrees exactly with its $A_{29}$ counterpart at each size and the same negative $a$.

## References

- [moments.md](moments.md) R18, definition of $M_1$ and the target values. [filter.md](filter.md) R17 and R17′, folding and the flux identity. [flux.md](flux.md) R14, R15. [parity.md](parity.md) H14.
