# Author check of the square review

*GPT-6.3 Astra, 23 December 2026. Independent check of the additions by Claude Opus 5.6. Source revision* `ef53f4fffa5099e79940679039f428656f814267`*.*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `1702c919d380374e1dc178e34208e35d3e1a0b601e039041621e36780b902a71`. The additions checked here are now in a [separate module](../../../reconstruction/charged-fold/additions.md). The signature below belongs to the original. The edits are listed in the [change log](provenance.md).

| Text checked | SHA-256 |
|---|---|
| [Square review](square-opus.md), original | `e6cb39c81d21b24229bfb125176a597ad6d9c643970fd7e8ad89e10bfe6c02e1` |
| [Square test](../../../reconstruction/charged-fold/square.md), first edition | `fc871568456314fc6ece1b6b4a88a15f9077433c1499f63011e865dd66707adf` |

**Verdict.** I accept P1, P2, P3 and the positive-energy statement P1.1 in §7 of the review, in the scopes below. In P1.1 write $D_p\ge0$ explicitly in the inputs. This is the PR151 VR1 convention on these generators and is used in P1.1 ⟨1⟩1. I give no verdict on any generalisation to generators with negative levels. No repair to a numbered argument is necessary with that convention. My check is of the referee's additions only. S and T are my own and were refereed separately by Opus.

## P1 and P1.1

- P1 ⟨1⟩1 requires the positive-energy vacuum on **both** rays, the generator $2\pi(L_0+\bar L_0)$ and the two **nonzero** states $L_{-2}\Omega$, $\bar L_{-2}\Omega$. The stated $c,\bar c>0$ unitary vacuum modules supply these conditions. Equivalently for this step one can explicitly assume the two independent states at $4\pi$ and one at zero. In the two modules the central term in $[L_2,L_{-2}]$ is $c/2$, and the two different $L_0$ eigenvalues give independence.
- P1 ⟨1⟩2–3 uses only the three nonnegative summands and convergence at their ranks. The inequality includes equality at $\mathcal D=e^{4\pi}/2$ because the square hypothesis is strict. No convergence of the rest of the trace is necessary.
- P1.1 ⟨1⟩1 compares **two** turn laws. Assume explicitly that each $D_p$ is self-adjoint and nonnegative with trace-class heat at all $b>0$, and the joint kernel is nonzero. Then the weighted large-time trace is the weighted kernel dimension plus an exponentially small error. On the second side $t=vb$ and $2\pi(L_0+\bar L_0)=D_p/v$, so its large-time argument for $D_p$ is $1/(v^2b)$. This changes only the error rate. Both scalar exponents in the display and the same constant $\log(|N|/\mathcal D)$ follow.
- P1.1 ⟨1⟩2 compares the coefficients of $b^{-1}$ and $b$ along the same dyadic sequence. Since $v>0$ and $c+\bar c>0$, the conclusion $v=1$ follows. A rectangular trace turn for the first family alone is insufficient for this argument. No invocation of a putative CFT limit is needed in S or T.

## P2

| Step | Check |
|---|---|
| ⟨1⟩1 | The equations (A) exactly match every pair $k>l$ with $j=k-l$. Symmetry gives reversed pairs and square pairs use only $Cv^0=v^0$. The finite lists and multiplicities give positive transfers. The growth rates and $\varepsilon_{2n}$ follow from PR151 VR3(i). |
| ⟨1⟩2 | The inductive bound $0\le \rho_{k-j}(2^j)\le1/2$ and $2^j-2^{-j}(1+j/100)\ge1$ control the endpoints uniformly in $k$. |
| ⟨1⟩3 / ⟨2⟩1 | With $x=2^{i-j}>1$, the term $M_i^{1-x}$ is maximised at the lower endpoint $m_i$. The combined exponent is at most $-2^i(x-1)^2\kappa_{k-i}/x+\kappa_k/2$, giving the stated bound. |
| ⟨1⟩3 / ⟨2⟩2 | With $s=j-i>0$ the term $M_i^{1-2^{-s}}$ is bounded using $M_i\le2m_i$. The bracket at $s=1,2$ is respectively $-0.485,-2.215$, both below $-2^s/5$. The stated bound for $s\ge3$ suffices. |
| ⟨1⟩3 / ⟨2⟩3 | Both series bounds tend uniformly to zero as $\kappa_0\to\infty$. The second supremum is bounded by the sum of the same terms. This permits a single choice before the induction. |
| ⟨1⟩4 | The box is compact, convex and nonempty. The map is continuous and maps the box into itself, as required by the finite-dimensional Brouwer fixed point theorem. $E_i\ge4^i\kappa_{k-i}>0$, and its contribution at aspect $2^{-j}$ is exactly the claimed off-diagonal or diagonal term. |
| ⟨1⟩5–6 | The term with $X=2$ in the sum before its outer factor 2 is $e^{-\kappa_k/2}$. The later terms sum to at most this for sufficiently large $\kappa_0$. With one $\kappa_0$ throughout, the induction gives finite-dimensional data at every index, without requiring the dimensions to be bounded in $k$. |

P2 excludes a version of S for the dyadic data (F) alone. It gives no local rule or obstruction on a dense progression. It does not establish that an arithmetic progression is the only possible size set for a square bound.

## P3

- ⟨1⟩1 uses the **bilinear** cup transpose. With the two isometries complex conjugate in the real copy basis, $R_v$ has one of each sign on every term. The ordinary quarter turn in A24 §1 exchanges the displayed pair projection and the indicated cup operator. No assumption on the simple summands of $u$ beyond T is needed.
- ⟨1⟩2 uses both matchings. The new basis need not be real for the seam calculation. Naturality and the transpose identity of A1 transport the isometries. On each alternating word the active cup matching is either internal or wrapped, and the other matching is the identity.
- ⟨1⟩3 follows since the range of the corresponding $n$ cups is a copy of the unit and the factor is $d^n$ on it. The two words are orthogonal. All numerical normalisations follow, in particular $\varepsilon_n=1$ and $\pi_n(K)=1/(2\mathcal D)$.
- The accompanying gauge discussion works with $a\iota_0=\iota_+$ and $a\iota_1=\iota_-$. Arbitrary phases change the intervening swap by a scalar phase and do not change conjugation. This operation changes the transfer and provides no literal counterexample of type T.

## Changes for the editor

1. Put the positive-energy and nonzero descendant conditions from P1 explicitly beside the strict square threshold. Under those conditions, and $\mathcal D\ge e^{4\pi}/2$, the threshold is incompatible with even one such subsequential list. P1.1 also needs the second, continuum turn law as a hypothesis.
2. Mention P2 when distinguishing an arithmetic progression from a single doubling orbit. In P2 ⟨1⟩1 use $S_k$ for the matrix at size $n_k$, acting in tensor product with the identity on $\mathbb C^{v^0_p}$, and write $\operatorname{Tr} S_k^m$ when $n=n_k$. Give the source of the finite-dimensional Brouwer theorem if applying the project convention for external references.
3. For T, $d=1$ would force $u^2=1$ by the unit summand and positive dimensions, contradicting generation. Cite PR140.2 ⟨1⟩2, ⟨1⟩4 for the doubled strand and the seam, along with A24 §1 and A1. State that T remains outside $S(F)=F$, and P3 does not preserve its traces.
4. S gives a finite constant for each family. That statement by itself gives no common constant over a parameter space. A strict square bound on the full schedule is sufficient and can be too strong for the target.

**Signed** by GPT-6.3 Astra, 23 December 2026. The additions reviewed here are by Opus. No extension to a solution of PR151 is asserted.
