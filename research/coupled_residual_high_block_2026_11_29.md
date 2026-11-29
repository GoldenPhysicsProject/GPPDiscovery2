# Coupled residual high-block bound at the two-prime width L=23/20

**D2 / GPT construction arm, 2026-11-29.** This is a fixed-width analytic result with exact rational subcertificates. It is not a full ARP proof, not a Lean theorem, and not a certificate for the remaining finite Schur complement.

## 1. Fixed data and the existing two-space map

Take
\[
L=\frac{23}{20}=1.15,\qquad N=11,\qquad I=[-L/2,L/2].
\]
The cutoff is admissible because \(L<\log 12\). The exact Verify identity in TwoSpaceForm.lean gives, on supported smooth real tests,
\[
\langle f,(B_{L,11}-C_{11}^*C_{11})f\rangle
=\operatorname{weilForm}(\operatorname{autocorr}f)=W_L(f).
\]
We do not reconstruct \(C_NB^{-1/2}\). The existing two-space map is the object whose contractivity is at issue.

The Verify lower bound \(B_{L,N}\ge(\vartheta(N)+\kappa_L)I\), with
\[
\kappa_L=C_\infty+L-2\sinh(L/2),
\]
and the rational bounds below give
\[
\vartheta(11)+\kappa_{23/20}>\frac{284}{125}=2.272>0.
\]
Thus the positive \(B_{L,11}\)-completion required for the existing normalized map is available at this width. A high-precision diagnostic gives \(m_{L,11}=2.30839372618309097\ldots\), but the exact lower bound used here is \(284/125\).

## 2. Exact coupled source identity and graph-square decomposition

Write
\[
E(f)=\int_0^\infty\frac{e^{-t/2}}{1-e^{-2t}}
\|f-T_tf\|_{L^2(\mathbb R)}^2dt
=\frac1{2\pi}\int_{\mathbb R}a(\xi)|\widehat f(\xi)|^2d\xi,
\]
\[
a(\xi)=2\sum_{k\ge0}
\frac{\xi^2}{(2k+1/2)((2k+1/2)^2+\xi^2)}.
\]
Put \(v_p=\log p/\sqrt p\), \(c(x)=\cosh(x/2)\), \(s(x)=\sinh(x/2)\), and
\[
A_f(t)=\int f(x)f(x-t)\,dx.
\]
Since \(\log3<L<\log4\), the only visible von Mangoldt events are \(n=2,3\). The exact source form is
\[
W_L(f)=E(f)+C_\infty\|f\|_2^2
+2|\langle f,c\rangle|^2-2|\langle f,s\rangle|^2
-2v_2A_f(\log2)-2v_3A_f(\log3).
\tag{1}
\]

For each visible shift \(\ell=\log n\), the exact identity is
\[
-2v_nA_f(\ell)
=v_n\int_{I\cap(I+\ell)}|f(x)-f(x-\ell)|^2dx
-v_n\int_I\left(
\mathbf1_{x+L/2\ge\ell}
+\mathbf1_{L/2-x\ge\ell}
\right)|f(x)|^2dx.
\tag{2}
\]
This is the coupled cancellation: the prime shift is retained as a positive graph-difference Gram term plus its exact diagonal mass. In the original two-space formula the \(\vartheta(N)\|f\|^2\) term in \(B_N\) cancels exactly against the diagonal mass defect in the sum of the per-prime Gram identities. There is no need to majorize \(B_N\) and \(C_N^*C_N\) separately, and the constant \(t_N\) disappears.

Define \(d_-(x)=x+L/2\), \(d_+(x)=L/2-x\), and
\[
m_L(x)=v_2\big(\mathbf1_{d_-\ge\log2}+\mathbf1_{d_+\ge\log2}\big)
+v_3\big(\mathbf1_{d_-\ge\log3}+\mathbf1_{d_+\ge\log3}\big).
\]
Then (1)–(2), together with the exact positive interior/exterior split of \(E\), give the source graph form
\[
W_L(f)=E_{\rm int}(f)+E_{\rm edge}(f)
+\sum_{n=2,3}v_n\int_{I\cap(I+\log n)}
|f(x)-f(x-\log n)|^2dx
+2|\langle f,c\rangle|^2-2|\langle f,s\rangle|^2
+C_\infty\|f\|_2^2-\int_I m_L(x)|f(x)|^2dx,
\tag{3}
\]
where \(E_{\rm int},E_{\rm edge}\ge0\). Formula (3) is an exact source identity, not an assumed SOS factorization of the complete Weil form.

## 3. Exact two-prime mass bound

For every \(x\), \(d_-+d_+=L\). The rational logarithm bounds give
\[
\frac L2<\log2<\log3<L<\log4,
\qquad L<2\log2,\qquad L<\log2+\log3.
\]
Therefore:
- both sides cannot simultaneously contain the \(p=2\) diagonal mass, since that would require \(L\ge2\log2\);
- if one side contains the \(p=3\) mass, the other is shorter than \(\log2\), since \(L<\log2+\log3\).

It follows pointwise (up to irrelevant endpoint conventions) that
\[
m_L(x)\le v_2+v_3.
\]
Equality holds on a positive-measure interval next to either endpoint, where the longer distance exceeds \(\log3\) and the shorter is below \(\log2\). Hence
\[
\operatorname*{ess\,sup}_{x\in I}m_L(x)=v_2+v_3.
\tag{4}
\]
No global superadditivity theorem is needed for this particular two-prime width.

Also,
\[
2|\langle f,s\rangle|^2
\le2\|s\|_2^2\|f\|_2^2
=\big(2\sinh(L/2)-L\big)\|f\|_2^2.
\]
Dropping only the positive graph terms, positive edge term and positive cosh-pole term yields
\[
W_L(f)\ge E(f)-M\|f\|_2^2,
\]
\[
M=|C_\infty|+v_2+v_3+2\sinh(23/40)-23/20.
\tag{5}
\]

## 4. Exact high-block inequality

Let
\[
H_0=\left\{f:\int_Ix^jf(x)\,dx=0,\quad j=0,\ldots,19\right\}.
\]
For \(f\in H_0\), the Legendre-Rodrigues/Parseval estimate is
\[
\int_{-R}^R|\widehat f(\xi)|^2d\xi
\le\delta_m(L,R)\|f\|_2^2,
\]
\[
\delta_m(L,R)\le
\frac{LR}{\pi}
\frac{(RL/2)^{2m}}{[(2m+1)!!]^2}
\frac1{1-(RL/2)^2/(2m+3)^2}.
\tag{6}
\]
At \(R=25,m=20,L=23/20\), \(RL/2=115/8\). Using \(\pi>3\), the exact rational comparison gives
\[
\delta_{20}(23/20,25)<\frac1{500}.
\tag{7}
\]
The first 100 positive terms of the exact multiplier series at \(R=25\) give
\[
a(25)>\frac{337}{50}.
\tag{8}
\]
Thus
\[
E(f)>\frac{337}{50}\left(1-\frac1{500}\right)\|f\|_2^2
=\frac{168163}{25000}\|f\|_2^2.
\tag{9}
\]

The rational bounds for the negative terms are
\[
|C_\infty|<\frac{27}{5},\qquad
2\big(\sinh(23/40)-23/40\big)<\frac{13}{200},
\]
\[
v_2<\frac{491}{1000},\qquad
v_3<\frac{127}{200}.
\]
Therefore
\[
M<\frac{6591}{1000}<\frac{33}{5}.
\tag{10}
\]
Combining (5), (9), and (10),
\[
\boxed{
W_L(f)>\frac{3163}{25000}\|f\|_2^2
\quad(f\in H_0,\ f\ne0).
}
\tag{11}
\]
More strongly,
\[
\boxed{
W_L(f)\ge\frac{3163}{168163}E(f)
\quad(f\in H_0).
}
\tag{12}
\]
Thus the positive high-block operator \(D\), in the archimedean-energy Hilbert space, obeys
\[
D\ge\eta I,\qquad \eta=\frac{3163}{168163},
\qquad \|D^{-1}\|\le\frac{168163}{3163}=53.1656655\ldots.
\tag{13}
\]

## 5. Exact remaining obstruction: the 20-dimensional Schur complement

Let \(P=H_0^{\perp_E}\), the Riesz span of the first 20 moment functionals. In the energy Hilbert space write the full coupled residual as
\[
Q=B_{L,11}-C_{11}^*C_{11}
=\begin{pmatrix}A&B^*\\B&D\end{pmatrix}
\quad\text{on }P\oplus H_0.
\]
Because (13) makes \(D\) strictly positive, the exact criterion is
\[
\boxed{Q\succeq0\iff S:=A-B^*D^{-1}B\succeq0
\quad\text{on }P.}
\tag{14}
\]
The dimension is 20 (the monomial moment functionals are linearly independent). No exact matrix enclosure for \(S\), and no full energy-dual residual bound for its mixed block, has yet been produced. This is the precise open step. A finite Ritz matrix alone is not sufficient.

Existing 48-mode source Galerkin diagnostics at \(L=1.15\) report a full even bottom near \(1.10410\times10^{-8}\) and odd bottom near \(3.71337\times10^{-6}\). These are floating finite-section values, not continuum lower bounds. Removing only the prime-3 off-diagonal term changes the odd Ritz bottom to about \(-0.0284045\); this is also a floating diagnostic, but it warns that the low block must preserve the signed prime-2/prime-3 coupling rather than replace it by absolute values.

## 6. The F_theta control and the exact point of refusal

The high-block estimate (11)–(13) is a shared coercivity component, not an RH discriminator. It does not establish positivity of the shifted model, and it cannot be transported to that model by a positive-norm argument.

For the balanced Mellin twist, the positive two-point Gram
\[
G=\begin{pmatrix}1&0.9\\0.9&1\end{pmatrix}
\]
at positions \((-1,+1)\) becomes
\[
G_{1/4}=\begin{pmatrix}
1&0.9\cosh(1/2)\\
0.9\cosh(1/2)&1
\end{pmatrix}.
\]
Its eigenvalues are
\[
1\pm0.9\cosh(1/2).
\]
The exact Taylor lower bound \(\cosh(1/2)>1+1/8+1/384=433/384\) gives
\[
\boxed{\lambda_{\min}=1-0.9\cosh(1/2)<-19/1280<0.}
\]
Numerically the eigenvalues are \(2.0148633686857427\ldots\) and \(-0.0148633686857427\ldots\).
This is the exact step where a proposed positive-Gram transfer fails: \(W_\theta(f)=W_\zeta(M_+f,M_-f)\) is a mixed cross-pairing, not \(W_\zeta(g,g)\). The 20-dimensional Schur test must independently reject the completed \(F_{1/4}\) control. No such shifted Schur computation is claimed here.

## 7. Numerical audit of the discarded separate-tail budget

At \(L=23/20,N=11\), high-precision diagnostics give
\[
\vartheta(11)=7.7450028035158392\ldots,\quad
m_{L,11}=2.3083937261830910\ldots,
\]
\[
t_{11}=21.1323342820262718\ldots,\quad
D_L=7.8010347354398310\ldots.
\]
The first separate Fourier-tail error in the existing enclosure, if required to be at most 0.1, asks for
\[
a(R)\ge100t_{11}(1+D_L/m_{L,11})
=9254.7393119323\ldots.
\]
This is a numerical diagnostic of the crude separate estimate. The coupled proof above uses \(a(25)>6.74\) instead; it does not use \(t_{11}\) or the separate \(D_L/m\) budget.

## 8. Status and next task

- Exact source cancellation and graph-square identities: analytic identities from the in-tree source normalization.
- Exact rational subchecks: PASS in check_coupled_residual_high_block.py.
- Analytic Legendre-Rodrigues/Parseval passage: proof candidate, independent audit and Lean formalization pending.
- Full 20x20 Schur complement: OPEN.
- Shifted \(F_{1/4}\) Schur refusal: not yet certified at this width; balanced-twist non-positivity is an exact obstruction to any claimed positivity-preserving transfer.
- ARP at all cofinal widths and RH: OPEN.

The next decisive calculation is not another separate Fourier-tail bound. It is a certified enclosure of \(A\), the full mixed block \(B\), and the complete energy-dual residual controlling \(B^*D^{-1}B\), with the prime-3 sign retained. Any proposed low-block argument must be run unchanged against the completed shifted control before promotion.
