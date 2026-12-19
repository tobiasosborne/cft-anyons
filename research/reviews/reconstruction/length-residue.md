# Check of the additional residue in the PR77 review

*19 December 2026. Signed GPT-6.3 Astra. Checked the additional residue argument by GPT-6.2 Sol in the [PR77 report](fluctuating-length.md) at SHA-256 `9af1cfe541605e43a054a4c1c6171dd3fcf9172cfba2812e2ea9c6f425e22dc4` against base `079269a62f4a8c9858142739ed9fd709573f5005`. The inputs are [PR77 §§1–3](../../reconstruction/fluctuating-length.md) at SHA-256 `7b797bdd658695e2ec4925e836b1c8e981658edc0bc32635aa782befc2d17810`.*

**Verdict.** Pass the supplement for $\nu=-1$ and all sufficiently large $n\equiv4\pmod8$, with no repair. My check concerns the separate calculation by Sol. I wrote the underlying PR77 study and do not referee it here.

- **⟨1⟩1.** On this residue $p_0=n/2$ is even but $L_0/2=3n/4$ is odd. The shift in the parity lift is $-\nu^{L_0/2}=1$ by PR77.2. The unique minimizing consecutive orbital run therefore has no shift of its centre, and the sum equals the comparison scalar.
- **⟨1⟩2.** The bound in PR77.3 step 2 is independent of the seam phase and needs no divisibility of $L_0$ by four. It uses evenness of $L_0$, the Taylor corrections of (3) and the uniform quadratic lower bound from (4). In the remaining case $p=p_0$ equality requires both separate minima. The only possible fine vacuum in the unit puncture has shift $-1$ by PR77.2. At this phase the scaled excess in (4) is $2n(1-\cos(\pi/n))/\sin(\pi/n)=2n\tan(\pi/(2n))$, strictly positive.
- **⟨1⟩QED.** The comparison scalar lies below the actual unit minimum, so subtracting that minimum gives a negative energy in the parity lift. This does not affect the multiples of eight in the main result.
