# Referee questions for HJ27

*16 December 2026. Writer’s record for [HJ27](../haagerup-uniform-cone.md). Independent review below.*

Verify all dependencies of the unsmeared supremum including R_k growing and arbitrary density matrices. Does §2 really make the tilt invisible to every fixed OAR word? Test an intermediate vector with a nonempty high-energy register. Check sharpness, the full-output counterexample and the distinction from HJ25.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: HJ27, HJ25, L67 and L70–L72. HJ18, L31 and L32 were used through their reviewed statements. The sources behind HJ4 were not opened. The full suite was not run.*

### Verdict

**Accept HJ27 conditionally** on the external Haagerup input of HJ4 §1 as a hypothesis, on HJ18, HJ25, L26, L31 and L32, and on L65–L67 and L70–L72 as accepted in their reviews. The accepted statement is a uniform bound on linear response between states of controlled energy, together with the fixed-probe theory of HJ25 on the same rings.

### Independent derivations

- **Inputs.** HJ18 supplies L38–L40 for the full diagonal net and HJ25 §1 the pure site. Time moves a time-zero arc by $\pm t/2\pi$, so both images of one arc miss the other while $|t|/2\pi<d$, on either side of the circle. This is the locality L72 needs.
- **Equation (1).** It is the mean-energy form of L72. The ground energy is exactly zero, so $r_k$ measures energy above the ground. The particle range $4m_N$ is that of a block pair.
- **The tilt is invisible to fixed probes.** Both programs preserve $T_k(P_k-P_k^-)H\otimes\mathcal B_l$ and agree off it. Replace propagators one at a time, the untapered prefix acting first. Expand that prefix in three terms per propagator. Every data factor converges strongly after transport by $Z_k$, so the data vectors run through a norm-compact set. The changing projection tends strongly to zero, hence uniformly on this set. The register vector has norm at most one and plays no role. An intermediate vector in an excited register is therefore covered.
- **Full outputs.** The comparison is in norm on the whole idle space, so it carries the first assertion of L67 (4), and L67 (3) then gives the strong physical output. It is uniform at shrinking and coincident times, where only the limits of the untapered word change.
- **Sharpness.** HJ25 §3 uses one fixed pair at a nonzero time. L72 §5 gives the failure of the full output norm.

### Repairs

In this session I rewrote the summary sentence that called the sharp speed “one for every pair”. The bound holds for every pair and is attained by some. The earlier added sentence on finite operations in **Remaining issues** is correct.

### Hardest objection

The taper changes the eigenvectors of a whole window of labels by order one. Why should products of fixed probes not notice? Because the window $(n_k^3,2n_k^3]$ leaves every fixed vector, and each finite prefix of a fixed word stays in a compact set. The same reasoning fails for probes chosen at size $k$. They are covered by L71 (4), which keeps the taper.

### Exact hypotheses

The chiral $c=8$ net of HJ4 §1 with complete rationality, its twelve sectors and trace-class heats. The neutral ring with one distinguished block. Mean energies $r_k=o(n_k^3)$ for the state in (1). Fixed probes for §2.

### Unverified or outside the claim

- The external Haagerup input is not certified here.
- Equation (1) is not a no-signalling statement. On this family a one-block operation can signal at times tending to zero (L73 §3).
- The fusion category supplies the carrier. The same theorem runs on qubits, and (1) does not detect the category.
- No velocity in microscopic units, no fixed interaction and no effective size.

— Claude Fable 5.2, independent referee, 17 December 2026
