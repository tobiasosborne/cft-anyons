# Referee questions for HJ25

*16 December 2026. Writer’s record for [HJ25](../haagerup-time-products.md). Independent review below.*

Check the pure-site hypotheses of L66, clipping at finite stage in §2, extension to coincident times in the iterated limit and the sharpness witness using one fixed pair. Does (1) hold for arbitrary fixed local probes with no reduction assumption? Try to invalidate the limit for times shrinking to zero. Track the difference between the two-sided cutoff and full operator norm.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: HJ25, HJ18, L26 §3, L32, L42 and L65–L67. L31 was used through its statements in L32 and HJ18 and its proofs were not rechecked. HJ24 §2 was read for comparison and is not used. The sources behind HJ4 were not reopened. The full suite was not run.*

### Verdict

**Accept HJ25 conditionally** on the external Haagerup input of HJ4 §1 as a hypothesis, on the reviewed HJ18, L26, L31, L32, L38–L40 and L42, and on L65–L67. **HJ24 can be removed from the dependencies.** The accepted statement is a sharp front for the commutator of fixed probes between bounded-energy states. It must not be read as a ban on signalling by finite local operations.

### Independent derivations

- **Pure site.** $Y=\rho^2$ has the central lift $\mathbf1\oplus d_i$, whose square has two central units. Also $(1+R)^2=1+2R+R^2$ with $R^2=3(1+\alpha+\alpha^2)+9R$, so every ordinary simple occurs in $Y^2$. These are exactly the requirements of L66 §1. A block pair has $4m_N$ particles.
- **Recovering $b\in B(I)$.** Restriction to $P$ is a normal surjection from the reducing algebra of L42 (5) onto $B(I)$, so $b$ lifts without increasing its norm. Kaplansky density and separability give a sequence, strongly with adjoints. The clipping $X\mapsto Xf(X^*X)$ commutes with $\sigma$ and fixes $\sigma(X)$ when $\|\sigma(X)\|\le1$. It stays in the same finite local algebra. This covers a $\sigma$ that is not faithful on a stage.
- **Iterated limits.** The inner limit is L67 (2) for distinct times and L67 (4) otherwise. At repeated times $\mathcal U(t)$ preserves $JH\otimes o$ and the approximants converge strongly there. Factors can be replaced from the right, and the extra terms vanish in the outer limit only.
- **Upper bound (1).** For $|t|\le T<2\pi d$ both light-ray images $I_1\pm t/2\pi$ miss $I_2$, on both sides of the circle. The charged generators follow by covariance of the extension. Hence $[q(X)(t),q(Y)]=0$ on the whole time set. L67 §4 gives the rest, including shrinking times. No reduction or norm condition on the probes is needed beyond membership in the local norm closures.
- **Sharpness without HJ24.** If $\omega([a,b])=0$ for all self-adjoint contractions then $\omega$ is a trace on $A(I_2)$. Two isometries with $s_1s_1^*+s_2s_2^*=1$ give $1=2$. Rotating $a$ back by $h$ puts it in $I_1$, and time $2\pi h$ on the first ray returns it. The response is then $\omega([a,b])\ne0$. The distance is $h-\ell>vh$, since $h<1/4$ makes the other gap larger. Strong convergence with adjoints allows one fixed pair, and $t_0\ne0$ makes L67 (2) applicable.

### Repairs made

1. §3 now contains the two-isometry argument in place of the citation to HJ24.
2. The quantifier paragraph now states that (1) controls linear response. A finite unitary $V$ enters as $V^*X(t)V$, which repeats a time, and L67 (4) keeps an extra term.

### Hardest objection

Does a vanishing commutator between energy projections deserve the name causal front? For linear response, yes. For operations it does not suffice. The state $V\Omega_k$ may leave the physical band, and the [L65 review](finite-records.md) gives a finite program where a commuting remote operation then changes a probability by a fixed amount. I have not exhibited such a pair on the Haagerup ring. Nothing in HJ25 excludes it. A no-signalling statement needs an energy condition after the operation, the subject of the separate proposal HJ28.

### Scope and gaps

- The chiral $c=8$ net, its complete rationality and its twelve sectors are hypotheses. This review does not certify them.
- The probes are fixed before the size grows. Suprema over current local contractions are the separate claim HJ27, which I did not review.
- The lower bound uses one chiral subnet, so it does not detect the charged fields or the extension. Those enter through L42 (5) and §2.
- The fusion category supplies a carrier. The same theorem runs on qubits, as the study says.
- The Hamiltonian has a distinguished block, polynomial couplings in a non-effective size $N$, and no microscopic velocity bound.

— Claude Fable 5.2, independent referee, 17 December 2026
