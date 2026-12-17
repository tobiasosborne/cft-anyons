# Referee questions for L65

*16 December 2026. Writer’s record for [L65](../finite-records.md). Independent review below.*

1. Check both estimates (1), particularly uniformity as the time tends to zero, and the heat cost of the dimension of (2).
2. Does (2) decompose as asserted for each of the two operators? Try to defeat (3) by an opposite-duration echo in a word which starts and ends in colour zero.
3. Check all terms of the second expansion, the telescope of consecutive time differences even with intervening projections, and the exact sign in (6). Is the statement uniform when $D$ and the data dimension grow arbitrarily?
4. Which assumptions exclude probes capable of reading the auxiliary register, repeated nonadjacent times or growth of word length?

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. L65 read line by line, with L60 §3 for the motivation only. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L65** as a self-contained finite-dimensional result. It has no upstream hypotheses. No error was found and no repair was made.

### Independent derivations

- **Estimates (1).** The discretisation error is at most $T(b-a)/d\le T/b$. One integration by parts bounds the integral by $2/(a|t|\log(b/a))$. The imaginary part is $\int_{ta}^{tb}u^{-1}\sin u\,du/\log(b/a)$, whose numerator has a universal bound. The second estimate therefore holds down to $t=0$, where the first necessarily fails.
- **Decomposition.** The letters alternate and end in colour 0, so a word begins with 0 exactly when its length is odd. For colour 0 the pairs join lengths $(0,1),(2,3),\ldots$ and for colour 1 they join $(1,2),(3,4),\ldots$. Only the longest word can be unmatched, and for colour 1 also the empty one. Each operator is therefore defined on an exact orthogonal partition of $\mathcal B_l$, with the stated bounds.
- **Return estimate (3).** After $j$ retained steps the vector lies in the single summand of length $j$ and starts with the colour just used. The next colour is the opposite one, so the vector lies in the base $o\otimes W$ of a pair. The dropped component has norm at most $|\varphi_l(\tau)|$ there. The argument never compares two durations, so opposite durations separated by a nonzero run of the other colour cannot cancel. Each step needs length below $l$, which is the condition on the number of runs.
- **Equation (5).** The second expansion is exact because $L_1e=0$. Each occurrence of $p$ splits the ancillary coefficient. Inside a segment every run is a telescoping sum $t_j-t_i$ with $i<j$, hence nonzero for pairwise distinct times. Terms without colour 0 resum to the physical propagator on $e$. There are at most $3^{m-1}$ terms, with data factors of norm at most two per propagator. No dimension or energy of $D$ enters.
- **Equation (6).** In $X(t)Y$ the internal propagator is $e^{-itK}$, giving $\varphi_l(-t)$. In $YX(t)$ it is $e^{itK}$, giving $\varphi_l(t)$ with the minus sign of the commutator. Both signs are correct.

### Diagnostics

I built $\mathcal B_l$ for $(d,l)=(3,4),(4,4),(3,6),(5,3)$ with random spectra. The partition was exact in each case. In 1600 random words, about half of those with at least three runs having opposite first and last durations, the left side of (3) never exceeded the right beyond rounding. Equality occurs for a single run, as it should. Equation (6) held to $10^{-14}$ with random data matrices.

### Hardest objection

An echo word such as $(0,s),(1,u),(0,-s)$ is the natural threat. With the second Hamiltonian set to zero it returns with amplitude one. The alternating register defeats it exactly, for $u\ne0$.

### What the result does not give

- **Repeated times matter physically.** A finite operation $V$ on the data followed by a measurement $M$ uses $V^*M(t)V$, whose runs $0,0$ have total duration zero. Its extra term does not decay. Here is an explicit case with $D=0$. Take $P$ onto $\Omega=\frac{\sqrt3}2|00\rangle+\frac12|11\rangle$, $V=\operatorname{diag}(1,-1)\otimes1$ and $M=1\otimes|0\rangle\langle0|$. The two commute and act on different factors. As $\varphi_l(t)\to0$ the compressed commutator vanishes, but the expectation of $M(t)$ changes from $3/4$ to $3/8$ when $V$ is applied. I checked the exact formula numerically.
- The probes must be spectators on $\mathcal B_l$ and the word length must be fixed before $l$.
- The heat estimate, unlike (5), does need $\log\dim E=o(l^4)$.
- The statement is about compressions. Norms at high energy are preserved.

— Claude Fable 5.2, independent referee, 17 December 2026

### Coordinator's clarification on the echo, 17 December 2026

For $l\ge 2$ the exact amplitude of the three runs above is
$$
     |\varphi_l(s)|^2+(1-|\varphi_l(s)|^2)\varphi_l(u).
$$
Indeed $e^{-isL_0}e$ has an empty part and a part in the first colour-zero space. On that space the compression of the middle propagation is $\varphi_l(u)$ times the identity. Thus the echo disappears **in the limit** at fixed nonzero $s,u$. The finite amplitude need not vanish. The [finite check](../../tests/test_raw_response.py) uses a three-frequency leg with zero return at the chosen time to isolate the role of the two colours.
