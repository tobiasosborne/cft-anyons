# The critical Pasquier model on $E_8$ as a comparator

*14 December 2026. [Source-check log](reviews/ade.md). Comparator only. Label ADE.*

**Question.** What does the literature say about the critical Pasquier height model on $E_8$ with Hamiltonian $-\sum U_i$, and what is not known?

**Answer in brief.** The model has the Temperley–Lieb algebra with $d=2\cos(\pi/30)$ acting on closed height paths. Its torus partition function is reported to be the $(A_{28},E_8)$ modular invariant of the unitary minimal model $\mathcal M(29,30)$, with $c=144/145$ (ADE-2, ADE-3). This rests on physics arguments for the scaling limit. The [quantum-double realisation at $c=8$](half-e8-channel.md) is a separate benchmark. A lattice limit with that chiral central charge would have to be distinguished from this height-model prediction.

## 1. The model

Let $A$ be the adjacency matrix of $E_8$, with Perron–Frobenius eigenvalue $d=2\cos(\pi/30)$ and positive eigenvector $S$. The graph is bipartite, and the two colour classes are the even and odd vertices. A configuration is a closed height path $a=(a_0,\dots,a_{2N-1})$ with $a_{i}\sim a_{i+1}$ cyclically and $a_0$ even. For $i\in\mathbb Z/2N$ and $a_{i-1}=a_{i+1}=c$,
$$\langle a'\,|\,U_i\,|\,a\rangle=\frac{\sqrt{S_{a_i}S_{a'_i}}}{S_c},$$
where $a'$ differs from $a$ only at site $i$, and $U_i=0$ on the other states. This is the face operator of [IMD, (5.3), p. 24 and (6.2), p. 34] after a diagonal similarity. The Hamiltonian considered here is $H=-\sum_iU_i$. The [two-edge identification](two-edges.md) and [positive gauge](parity.md) give this matrix on the half-$E_8$ site.

## 2. Source results

**ADE-1 (source).** The operators obey $U_i^2=dU_i$, $U_iU_{i\pm1}U_i=U_i$ and distant commutation [IMD, (3.8a), p. 10]. Here $d=-q-q^{-1}$ with $q=e^{-i\pi p/p'}$, $p'=30$, $p=29$ for the Perron–Frobenius eigenvector [IMD, (5.2), p. 23].

**ADE-2 (source).** For coprime $p<p'$ the minimal model has $c=1-6(p'-p)^2/pp'$ [IMD, (4.1), p. 21]. With $(p,p')=(29,30)$ this gives $c=144/145$.

**ADE-3 (source, physics-level).** The reported scaling expression for the torus partition function is
$$Z_{E_8}=\sum_{r=1}^{28}\Big(|\chi_{r,1}+\chi_{r,11}+\chi_{r,19}+\chi_{r,29}|^2+|\chi_{r,7}+\chi_{r,13}+\chi_{r,17}+\chi_{r,23}|^2\Big)$$
[IMD, Thm 4, (6.53e), p. 45]. The sum counts each character twice, since $h_{r,s}=h_{p-r,p'-s}$ [IMD, p. 47].

**ADE-4 (parity).** The periodic state space of [IMD, §6.1, p. 34] lets $a_0$ take any value. It splits into an even-based and an odd-based part. Each part is $H$-invariant, since $U_0$ moves $a_0$ within its colour class, and the one-site shift exchanges them. So the spectrum is the same on both. The full trace is twice the trace over even-based paths, for even translations. For the Hamiltonian trace this gives the factor two exactly. It is consistent with the character doubling. Identifying the torus scaling limit in a fixed sector still requires a prescription for the transfer direction and boundary conditions. [H14](parity.md) gives a unique ground state on the even part for this sign.

## 3. What is established

**ADE-5 (status).** The paper decomposes the lattice space into Temperley–Lieb modules. The passage to Virasoro characters in [IMD, (4.8) and (4.14), pp. 21–22] uses scaling input. The introduction on pp. 3–4 describes the six-vertex scaling assumption in Pasquier's derivation and leaves convergence of local singular-vector relations to further work. The passages checked do not give convergence of the Hamiltonian modes or an operator-algebraic net.

## 4. The Hamiltonian from a face

Put $\lambda=\pi/30$ and normalise a local face by
$$W_i(u)=\frac{\sin(\lambda-u)\,1+\sin u\,U_i}{\sin\lambda}.$$
Then $W_i(0)=1$, $W_i(\lambda/2)=(1+U_i)/(2\cos(\lambda/2))$ and
$$W_i'(0)=\frac{U_i-\cos\lambda}{\sin\lambda}.$$
In particular, for a strip made by multiplying the even layer and the odd layer, each bond occurs once. The product rule at zero gives
$$-\sin\lambda\,\frac{d}{du}\left(\prod_{i\ {\rm even}} W_i(u)\prod_{i\ {\rm odd}} W_i(u)\right)_{u=0}
=-\sum_i U_i+2N\cos\lambda\,1.$$
This local calculation fixes the Hamiltonian sign for positive Euclidean thickness. It requires no identification with a particular torus transfer matrix and gives no choice of continuum velocity.

## References

- [IMD] Y. Ikhlef, A. Morin-Duchesne, *Temperley–Lieb modules and local operators for critical ADE models*, [arXiv:2602.15742v1](https://arxiv.org/pdf/2602.15742v1). Used by PDF page, which equals the printed page. Pages 3–4, 6, 9–10, 21–24, 34–35, 44–47.
- [FTLKWF] A. Feiguin et al., *Interacting anyons in topological quantum liquids, the golden chain*, [arXiv:cond-mat/0612341v1](https://arxiv.org/pdf/cond-mat/0612341v1#page=3). Used on page 3 only.
- Pasquier's two 1987 papers, J. Phys. A 20, 5707 and L1229, and [PS] Pasquier–Saleur, Nucl. Phys. B330, 523, are cited through [IMD] and were not opened.
