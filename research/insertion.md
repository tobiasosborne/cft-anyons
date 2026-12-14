# A six-edge path with a uniform lower bound

*14 December 2026. [Independent review](reviews/insertion.md). Proof by GPT-6.3 Astra, refereed and written up by Sonnet 5.5.*

**Question.** On the even half-$E_8$ chain of length $2N$, does the ground state keep weight bounded away from zero on the event that six consecutive edges run along the path $0,1,\dots,6$, as $N$ grows?

**Answer in brief.** Yes (H20), for $2N\ge20$. Drop the two endpoint flips in the positive exponential to obtain a lower bound that separates the eighteen interior edges. Inside that block the flips connect all walks with fixed endpoints, so the block propagator has a positive floor that does not see $N$. Positivity of the ground state and one Jensen step finish the bound.

## 1. Setting

Take the notation of [H16](disk.md) §1 with $G=E_8$ and the even sector. A state is a closed walk $(a_j)_{j\in\mathbb Z/2N}$ with $a_0$ even, and $U_i$ moves $a_i$ when $a_{i-1}=a_{i+1}=a$, with entry $\sqrt{d_bd_{b'}}/d_a>0$ to every new label $b'\sim a$. Since $\sum_{b\sim a}d_b=\delta d_a$ the operator satisfies $U_i^2=\delta U_i$ with $\delta=2\cos(\pi/30)$, so $0\le U_i\le\delta$. Put $L=\sum_iU_i$ with top eigenvalue $\rho$. By [H14](parity.md) Step 2 the unit eigenvector $\Omega$ is unique with all coordinates positive.

Label the longest path of $E_8$ by $0,\dots,6$ from the unit. Both ends are even and $E_8$ has diameter $6$. For even $t$ let $\Pi$ be the diagonal projector onto the walks with $a_{t+k}=k$ for $k=0,\dots,6$. At such walks $a_{i-1}\ne a_{i+1}$ for $i=t+1,\dots,t+5$, so $\operatorname{ran}\Pi$ lies in the common kernel of those five $U_i$. That kernel is the range of the six-strand projector $f_6$ of [H18](probe.md).

## 2. Result

**H20.** There is $c_0>0$ depending only on $E_8$ such that $\|\Pi\Omega\|\ge c_0$ for every even $t$ and every $2N\ge20$. One may take $c_0=\epsilon_1e^{-19\delta}$, with $\epsilon_1$ defined in Step 3. Hence $\langle\Omega,f_6\Omega\rangle\ge c_0^2$.

## 3. Proof

**Step 1 (splitting).** Let the block be $a_{t-6},\dots,a_{t+12}$, which consists of $19$ distinct positions because $2N\ge20$. Both ends are even. Write $L=L_{\rm in}+L_{\rm out}+E$, where $L_{\rm in}$ sums $U_i$ for $i=t-5,\dots,t+11$ (seventeen terms), $E=U_{t-6}+U_{t+12}$, and $L_{\rm out}$ holds the other $2N-19$ terms. Indices in $L_{\rm in}$ and $L_{\rm out}$ differ by at least two cyclically, so the two sums commute. Every entry of $E$ is nonnegative, hence $L^n\ge(L_{\rm in}+L_{\rm out})^n$ entrywise and
$$e^{sL}\ \ge\ e^{sL_{\rm in}}e^{sL_{\rm out}}\qquad(s>0).$$
Since $\Omega>0$ and $e^{sL}\Omega=e^{s\rho}\Omega$, applying $\Pi\ge0$ gives $e^{s\rho}\Pi\Omega\ge\Pi e^{sL_{\rm in}}v$ with $v=e^{sL_{\rm out}}\Omega\ge0$.

**Step 2 (connectivity).** The operator $L_{\rm in}$ keeps everything outside the interior fixed, so it is block diagonal over exterior configurations. Its block depends only on the even endpoint pair $(b,c)$, acting on the $18$-step walks from $b$ to $c$, and there are finitely many pairs. Write $W(b,c)$ for the set of walks and $M_{b,c}$ for the corresponding matrix. It is nonempty because $d(b,c)\le6$ is even. Suppose a walk has a backtrack, $a_{i-1}=a_{i+1}=y$ with $a_i=z$ and $i\ge2$. If $x=a_{i-2}$, the flip $z\mapsto x$ turns $x,y,z,y$ into $x,y,x,y$ and moves the backtrack one place towards the start. At $i=1$ the flip can send $a_1$ to a fixed neighbour $n_b$ of $b$. So the walk reaches one beginning $b,n_b,b$. Repeat on the remaining walk of length $16$, and so on. What is left has no backtrack, so on a tree it is the unique geodesic. Thus every walk in $W(b,c)$ reaches the same canonical walk, and the block is irreducible.

**Step 3 (floor).** For irreducible nonnegative $M$ and $s>0$, $e^{sM}_{xy}\ge s^k(M^k)_{xy}/k!>0$ with $k$ the flip distance. Let $\epsilon_s$ be the least entry of $e^{sM_{b,c}}$ over the finitely many pairs. It is positive and independent of $N$. Each $W(b,c)$ contains a walk $\gamma\in\operatorname{ran}\Pi$, namely $b\to0$ in six steps, then $0,\dots,6$, then $6\to c$ in six steps, padding with backtracks. Both outer legs have even length at most $6$. On a fibre with nonnegative $v_X$,
$$(\Pi e^{sM}v_X)_\gamma\ \ge\ \epsilon_s\sum_{\gamma'}v_{X,\gamma'}\ \ge\ \epsilon_s\|v_X\|.$$
Summing squares over fibres gives $\|\Pi e^{sL_{\rm in}}v\|\ge\epsilon_s\|v\|$.

**Step 4 (energy).** Cauchy–Schwarz and Jensen for the spectral measure of $L_{\rm out}$ in $\Omega$ give
$$\|v\|\ \ge\ \langle\Omega,e^{sL_{\rm out}}\Omega\rangle\ \ge\ e^{s\langle\Omega,L_{\rm out}\Omega\rangle}\ \ge\ e^{s(\rho-19\delta)},$$
because $\langle\Omega,(L_{\rm in}+E)\Omega\rangle\le19\delta$. With Step 1, $\|\Pi\Omega\|\ge e^{-s\rho}\epsilon_s e^{s(\rho-19\delta)}=\epsilon_se^{-19s\delta}$. Take $s=1$. Finally $\Pi\le f_6$, so $\langle\Omega,f_6\Omega\rangle\ge\|\Pi\Omega\|^2$. $\square$

## Consequence for the three-cell probe

In the notation of [H19](field.md), for $N\ge10$ this gives
$$\|Z_q\Omega\|^2=\lambda(1-\lambda)\langle\Omega,(f_6)_q\Omega\rangle
\ge \lambda(1-\lambda)c_0^2>0.$$
The constant is very small and no optimality is intended. This is a lower bound on the full vector. The part in any fixed window of rescaled energy could still tend to zero.

## References

- [H16](disk.md) §1 and [H14](parity.md) Steps 1 and 2, for the matrix entries and positivity of $\Omega$.
- Perron–Frobenius and Jensen's inequality are standard. No source was consulted.
