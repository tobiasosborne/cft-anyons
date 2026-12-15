# Can both Fermi seas be kept on rings of every integer size?

*15 December 2026. W47. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/every-site-spectrum.md).*

**Question.** The paired ring of [W31](dimer-spectrum.md) uses $4\mid n$ to place the two Fermi points. Can one keep the same reference charges, limiting energies and heat on all sufficiently large integers, using only local terms? What happens to rotations?

**Answer in brief.** Set the one-site energy so that the periodic zeros are exactly at the integers $\pm\lfloor n/4\rfloor$. The cost per occupied site is $O(n^{-1})$ and vanishes on the original sequence. The sea has even size, the complement gap remains uniform before rescaling, and the same two characters survive. Bare rotations have a residue-dependent phase. A current corrects it.

## 1. The chosen rings

Use the trivial puncture, unitary fusion category, simple self-dual $B$ of dimension $d>1$, $Y=1\oplus B$ and $K_{1,n}$ of W31. Take either penalty list $F_n$ of [W37](dimer-character.md), including the single translated three-site projector for $d>\sqrt2$ and four-site projector at $d=\sqrt2$, with fixed positive couplings. Write $\mathcal N$ for the particle count. Set
$$n=4a+s,\quad 0\le s<4,\quad f=\frac{2\pi a}{n}=\frac\pi2-\frac{\pi s}{2n},\qquad \theta=\frac{2\pi}{n},$$
$$H_n^0=H_n^{\rm hop}+2\cos f\,\mathcal N,\qquad
H_n=H_n^0+F_n,\qquad E_n=-2\sin f\,\csc(\pi/n)+4a\cos f,\qquad
K_n=\frac n{4\pi}(H_n-E_n).$$
The field is part of the prescription. Its size per site is bounded by $3\pi/n$. A scalar energy subtraction alone would leave the filling ambiguous. For example, at $n=4a+2$ with no field the antiperiodic sea has two zero modes. Filling neither or both gives even count and the same ground energy in the symmetric band for large $a$. Indeed, these fillings attain the untuned lower bound of [W30](hopping-gap.md) Lemma 1 and both dimer words cost zero.

Use positive-exponent waves $u_v(y)=n^{-1/2}e^{i\theta vy}$. For a W11 seam factor $\gamma$ the index lies in $\mathbb Z+\alpha$ with $e^{2\pi i\alpha}=\gamma^{-1}$. In the two bands take the increasing reference wedges on $-a<v\le a$ with $v\in\mathbb Z+1/2$ for NS and $v\in\mathbb Z$ for R. Write $v=\varepsilon a+j$ for modes at the two edges. The R reference fills the right zero. Take W31 labels $\lambda$, mode order and Hilbert space $\mathcal H$, with $T_n$ as there using these waves and the narrower stable window $|j|<n/8$. Thus $T_n$ is zero on labels outside this window or of count below $p_0$. Use the W31 operators $K$ on labels, with
$$E(\lambda)=\Delta_\sigma+\sum_{\mathrm{flips}}|j|,\qquad
\Delta_+=0,\quad\Delta_-=\tfrac14,\qquad
\mathsf j(\lambda)=\sum_{\mathrm{flips}}\delta j,$$
where $\delta=1$ for addition, $-1$ for deletion. Here $\sigma=+$ denotes NS and $\sigma=-$ denotes R. A fixed label is eventually stable on the full sequence.

## 2. Spectrum and heat

**Theorem W47.** For all sufficiently large $n$, $E_n$ is the ground energy and the neutral ground is unique. The two dimer bands reduce $H_n$ and their orthogonal complement costs at least a constant above $E_n$, independent of $n$. On stable labels,
$$K_nT_ne_\lambda=E_n(\lambda)T_ne_\lambda,\qquad
E_n(\lambda)=1_{\sigma=-}\frac{n\sin f}{2\pi}\tan\frac\pi{2n}
+\frac n{2\pi}\sum_{\mathrm{flips}}|\cos f-\cos(\varepsilon f+\theta j)|.$$
The two lowest periodic states are degenerate with limiting rescaled energy $1/4$. Every state in a fixed bounded spectral window eventually lies in the range of $T_n$. Matching ranks of sharp cutoffs requires the endpoints to avoid the limiting levels. For fixed $t>0$,
$$\|e^{-tK_n}-T_ne^{-tK}T_n^*\|_1=O_t(n^{-2}).$$

*Proof, free lower bound.* [W11](hopping.md) gives dispersion $\varepsilon(\kappa)=2(\cos f-\cos\kappa)$ in each twist block of the count and the bend. For a grid $\theta(\mathbb Z+\alpha)$, $0<\alpha\le1$, the negative levels with an endpoint zero included if needed form the run from $-a+\alpha$ to $a-1+\alpha$. Summing the geometric series gives the minimum over all subsets of the grid,
$$4a\cos f-2\frac{\sin f}{\sin(\pi/n)}\cos\big(\theta(\alpha-1/2)\big)\ge E_n.$$
Equality forces $\alpha=1/2$, and the filling is then unique. For $\alpha=1$ the difference is $2\sin f\tan(\pi/2n)$. The positions of both zeros are exact for this twist.

*Transfer of the word gap.* Use the projections $P$ onto the two long-word dimer lines in each even count and zero otherwise, and $A_1=\bigoplus_{p\ge p_0}1\otimes T_p^{\rm word}$ for the cyclic word cost without coupling constants, zero below $p_0$, as in W37. W37 Lemma 0 is independent of the number of sites. As in W30 item 2 the penalties kill $P$, and $P$ reduces $H_n^0$. The estimates of W30 items 3 and 4 apply with $H_n^0,E_n$ in place of its hopping and minimum. Here are all changes to that argument.

- At $p<p_0$ one has $H_n^0\ge-2p_0$ and $E_n=-2n/\pi+O(1)$.
- At $p\ge p_0$ the packets and the rank projections in Steps 1, 2 and 4 do not depend on the energies or on the parity of $n$. In Step 3 rotate by $u=\lfloor n/2\rfloor$. The two margins of width $D$ go into $[u-D,u+D-1]\subset[D,n-1-D]$ when $n\ge4D+2$. Ranks increase by the number of particles at sites $\ge n-u$, cyclically, just as in W30. The cost and $H_n^0$ are translation invariant.
- In Step 5 the negative-sea bound above holds for every twist, and $|\kappa|<\pi/4$ gives $\varepsilon(\kappa)\le-\sqrt2+2\cos f\le-1$ for large $n$. Thus the total expected number of deep holes is bounded by the excess energy in each twist block. The periodisation identity and the summable tail are unchanged. Step 6 absorbs the same error terms and gives the same positive constants on a sufficiently large tail.

For the specified couplings use $\min(1,\min\mu_k)$ times the unweighted bounds. Averaging the two estimates and the bare bound gives constants $c_1,c_2,c_3>0$ such that
$$K_n\ge n\big(c_1A_1+c_2(1-P)+c_3(H_n^0-E_n)\big). \tag{1}$$
All three terms on the right commute, since the cyclic sum of word projections commutes with the bend. On $P$ the Hamiltonian is exactly $H_n^0$. The bend exchanges the two pairings at every even count $p\ge p_0$, giving the two twists $\mp1$ as in W31. At $p=2a$ only the symmetric line attains $E_n$. This proves uniqueness and the formula for $E_n(\lambda)$. An even filling in the periodic band must occupy precisely one zero to minimise its energy. The two choices give the stated doublet.

*Stable window.* The two windows are disjoint for large $n$. There are at most $n/4+2$ occupied reference modes in them, so even after all possible deletions at least $2a-n/4-2\ge p_0$ particles remain for large $n$. Orthogonality in each band and the two distinct bend eigenvalues give $T_n^*T_n$ equal to the stable-label projection. For $r=|\kappa|\in[0,\pi]$ in principal coordinates let $d_f(\kappa)=|r-f|$. Uniformly for $f$ near $\pi/2$,
$$|\cos f-\cos r|=2\sin((f+r)/2)|\sin((f-r)/2)|\ge c\,d_f(\kappa)$$
with fixed $c>0$. Hence a flip outside the windows costs at least a fixed multiple of $n$ after scaling. This and (1) prove the exhaustion. On stable flips one also has
$$\left|\frac n{2\pi}|\cos f-\cos(\varepsilon f+\theta j)|-|j|\right|
\le \frac{C}{n^2}(|j|+|j|^2+|j|^3).$$
Indeed expand at $f$ and use $1-\sin f=O(n^{-2})$, $|\cos f|=O(n^{-1})$, $1-\cos x\le x^2/2$ and $|\sin x-x|\le |x|^3/6$. The periodic offset differs from $1/4$ by $O(n^{-2})$. The trace-norm error on the stable part is thus bounded by $C_tn^{-2}\sum_\lambda(1+E(\lambda))^3e^{-c'tE(\lambda)}$, finite by the two products over independent flips, even with parity dropped.

*Discarded heat.* On each of the four sides of the two Fermi points the grid distances in increasing order are at least $2\pi i/n$, counted from $i=0$. Consequently the free trace $\mathrm{Tr}\,\exp[-hn(H_n^0-E_n)]$ on the orbital factor of any one count and twist is bounded by $[2\prod_{i\ge1}(1+e^{-c''hi})]^4$ for each $h>0$. This follows by allowing arbitrary flips from the negative-energy sea. On each dimer line unstable words contribute exponentially little to the trace by using half the heat time on their scaled gap and half on this product.

On $1-P$ compare eigenvalues in (1). Split by counts and bend eigenvalues on the right only, apply the orbital bound at $h=tc_3$, then sum the word traces over the bend projections. W37 Lemma B bounds each resulting word trace by
$$d^l(2+d^2)^{n/l}$$
for fixed $l$ sufficiently large and $n$ sufficiently large depending on $l,t$, since $d^l e^{-c_ltc_1n}\le1$ there. For $p<l$ use $d^p$. Choose $l\ge p_0$ so that $\log(2+d^2)/l<c_2t/2$. The factor $(n+1)e^{-c_2tn}$ from (1) and the count sum now leaves an exponentially small bound. This proves the trace estimate. $\square$

## 3. Rotation and current

**Proposition.** Let $U_n$ be the physical right rotation. Define $J_n^{\rm ax}$ by summing the imaginary hopping current divided by $\sin f$, with the convention that on the $(p,\lambda)$ block it is
$$d\Gamma\left(\frac{s_\gamma^*-s_\gamma}{2i\sin f}\right)\otimes1,\qquad \gamma=(-1)^{p-1}\lambda.$$
These are translates of a two-site density by W11. For integers $r_n$ divisible by four and $\phi_n=2\pi r_n/n\to x$, put
$$R_n=e^{-i\phi_n sJ_n^{\rm ax}/4}U_n^{r_n}.$$
Then $\|(R_nT_n-T_ne^{-ix\mathsf j})\xi\|\to0$ for every $\xi\in\mathcal H$. Also for $t>0$ and real $u$,
$$\|e^{-(t-iu)K_n}R_n-T_ne^{-(t-iu)K-ix\mathsf j}T_n^*\|_1\longrightarrow0.$$

*Proof.* Write $A_\lambda=1_{\sigma=-}+\sum_{\mathrm{flips}}\delta\varepsilon$. The NS sea has momentum zero and the R sea momentum $f$, so the bare eigenphase on a fixed label is exactly
$$e^{-i\phi_n\mathsf j(\lambda)}e^{i\phi_n s A_\lambda/4}.$$
Here $4\mid r_n$ removes $e^{-ir_n\pi A_\lambda/2}$. The current has one-particle eigenvalue $\sin\kappa/\sin f$. It sums to zero on the NS reference and one on the R reference, and each fixed flip changes it by $\delta(\varepsilon+O_j(n^{-2}))$ since $\sin(\varepsilon f+x)/\sin f=\varepsilon\cos x+\cot f\sin x$ and $\cot f=O(n^{-1})$. This cancels the extra phase in the limit. The current preserves every dimer line and is diagonal on its orbital words, so $R_n$ reduces the stable range. On that range use the summable majorant from the trace proof and convergence of each eigenphase and energy. Off it the trace norm is bounded by the discarded heat, by unitarity. $\square$

## 4. Scope

- Along $4\mid n$ the onsite energy and the rotational correction vanish. At other residues the onsite term is included even before taking the limit. Bare rotations need not have the same limits on those residues.
- The current gives a comparison of eigenphases. It need not commute with the penalty on general states. No geometric action of its exponential on finite-ring arcs is assumed.
- No wavelet, stress-mode convergence or identification of local algebras at the intervening sizes is used here.

## 5. Diagnostics

The [site-basis checks](../tests/test_every_site_bank.py) compare the two reference energies with the hopping matrices, detect the antiperiodic zero modes without the onsite term at sizes $4a+2$ and check the phase of the corrected rotation on both references and several excited words. These are finite-orbital checks. They do not test the gap or convergence in trace norm.
