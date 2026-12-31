# Moving the two marked lines at Swan six

30 December 2026 · Local calculation for the twelve and sixteen split families

We check the reverse flag integral for all four quartics in [Contact12](Contact12.md) and [Contact16](Contact16.md). The two notes start with different vectors. We retain the real overlap factors through the calculation. This gives a separate check of the Haar volumes at the five possible separations.

## Claim and inputs

Let the residue field be binary, in either characteristic. Take a ground prime $t$, an additive character of conductor ideal $\mathfrak p_F$, and the centered unitary types of the two notes. We measure degrees in eighths of the ground valuation. The critical index of the octic is $r=1,3,5$ and the separation is $k/8$. We use the ordinary pair, so the small multiplication $D$ in the flag realizes the **dual** of the quartic test. Write
$$
 T=P_D(B),\qquad S=P_B(D),\qquad
 \mathcal E=\eta(T)^{-1}\Lambda_D(S).
$$
Here $P_D,P_B$ are the monic polynomials in the chosen powers frames. The letter $A$ below denotes the common quartic predecessor. On the opposite group at $k=4$ set $s=\theta_A(1+tA)$ and $m=\theta_D(1+tD)$. Write $P_Y$ for the ordinary pair root.

**Proposition.** Under the type and joint flag inputs below, the weak groups and translated vectors in the two notes give
$$
 \operatorname{Sw}(X\times Y)=18+k,\qquad
 P_Y=\begin{cases}
   -(m/s)\mathcal E& k=4,\\
   \mathcal E& k=1,2,3,5.
 \end{cases}
$$
The normalized reverse averages, after removing the small field translation and dividing by the unshifted Whittaker value, are respectively
$$
                  1,\quad 1,\quad 1,\quad -s/(2m),\quad 1/8.
$$

We use F. Ueda, [*Local constructions for the local Langlands correspondence for $\mathrm{GL}_n$, I. Reduction to prime-power degrees*](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf), here called R. The checked PDF has creation date 28 December 2026 and SHA-256
~~~text
69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a
~~~
The recursive lattices and transfers are R (6.2), pp. 23, 27–29 and Local input 16.1, p. 87. We use the field, critical index and extension constructions of the two notes with R Proposition 6.8 and Lemma 6.9. We use the separation criterion, Whittaker occurrence, successive projectors, conductor and integral formulas of R §§7.1–7.5, pp. 35–42. In the notation there the dimensions are $(8,4)$ and the coefficients $(B,D)$. The phase argument uses the displayed order of operators in R (7.12)–(7.13). These are local inputs. We do not reprove the general type or local coefficient theorems.

## 1. The moving lattice

At the meeting the weights on the test and on the first octic block are $d_j=-6j$, $0\le j<4$. The second block has the same weights shifted by $w=-18-k$. Use $Z=P_A$, $Q=Z(D)$ and the two blocks $1,Z$ over the quartic powers. The graph is $L'=(1,Q)$ by polynomial reduction. Here is the complete list. A dash denotes an identically zero $Q$. Its degree includes the source offset.

| $r$ | Test | $k$ | $\deg Q$ | First possible degree of $z$ at the meeting | First degree back at $r$ |
|---|---|---:|---:|---:|---:|
| 1 | nearest | 1 | — | 1 | 1 |
| 1 | other in group | 2 | 0 | 2 | 3 |
| 3 | first in group | 3 | — | 3 | 3 |
| 3 | other in group | 3 | 1 | 3 | 3 |
| 1 | opposite | 4 | 0 | 2 | 5 |
| 3 | opposite | 4 | 0 | 2 | 3 |
| 5 | real | 5 | — | 3 | 3 |
| 5 | nonreal | 5 | 1 | 3 | 3 |

Indeed the changed test in the same group has $Q=t^{-1}D^2$ of intrinsic degree $-20$. Across groups $Q=\pm t^{-2}D$ has intrinsic degree $-22$. At index five the latter formula uses the predecessor $P_0$. The octic relation at $k=r$ has nonzero constant in its graded block variable, while the test has zero initial displacement. At $k>r$ the octic relation reduces to a square of that variable and $Q$ has degree zero between blocks. Thus the relations are coprime.

For $k<4$ the test uses the original character or its aligned perturbation by $D-A$ of degree $-2$ on the strict group, as in Contact12. At $k=4,5$ the strict test starts at degree four, where both characters are given by the linear trace and the perturbation is automatic. At indices one and three the repeated predecessor on the octic uses the character of $Y_0^\vee$ transferred to the two blocks. At index five the strict degree-three symbols are parity-constant and have the trace action in Contact16 §2. The first quartic digit is immaterial here. On each diagonal the strict group begins at degree four and off the diagonal the predecessor character is trivial on each shear. The endpoint change of approximation in R p. 37 identifies these same groups in the powers frame. This verifies the conditions of R Lemma 7.2. The conductor computation below also follows from R (7.6).

For $v=(p,z)^t$ in the weak rectangle, R §7.1 gives arbitrary entries of degree at least three, together with quartic-linear terms of degree at least $k/2$. The strict rule replaces both inequalities by strict inequalities. Intrinsic degrees are even. Thus $p$ lies in the quartic lattice
$$
 \mathcal L=\{\text{quartic multiplications of degree at least two}\}
       +\{\text{all maps of degree at least four}\}
$$
for $k\le4$, and has degree at least four for $k=5$. Any term of $z$ below three must be quartic-linear on its leading grade. There is one free bit in each such grade. At $k=4$ the bits at degree two in $p,z$ vary independently by the entry decomposition of R Lemma 7.1(iii). The common quartic lattice is unchanged if we replace $A$ by $D$, since their multiplications have the same initial action.

## 2. Transport of the Whittaker values

On the inducing space normalize the row as pairing with the upper fixed vector $u$. Write $l$ for the lower fixed vector, with $\langle l,u\rangle=1/\sqrt8$. To see the normalization, the commutator of the two parity sets of degree-three masks is the symmetrization of
$$
                 f(h,j)=\sum_i h_{i+3}j_i \pmod 2.
$$
Its radical consists of the masks constant on each parity. After dividing by the graph trace the radical acts trivially by the predecessor determinant and perturbation. Upper block shears have the Whittaker trace. Thus occurrence in R Lemma 7.3 singles out the upper line. The eight lower translates of its unit vector have distinct upper characters and are orthogonal. Their normalized sum gives $l$. Field translations rotate the masks by their degrees, since conjugation preserves the trace against $B$. Hence even translations preserve the two lines and odd ones interchange them. Unitarity and the positive overlap make the two scalar factors equal, giving $\eta$.

Take initial vector $l$ for $r=1,3$ and $u$ for $r=5$. Write $R_+$ for the absolute value of the forward octic row divided by its unshifted value. The element $T$ has degree $-18-k$ and $S$ has degree $2(-18-k)$ by the translations lemma in R pp. 37–38. Both translations commute with the projectors on their own paths, as proved after (7.4). Applying (7.4) at the identity to the translated initial vector gives
$$
 R_+=\begin{cases}
 \sqrt8& k=1,3,\\
 1& k=2,4,\\
 1/\sqrt8& k=5 .
 \end{cases}
$$
The phase is $\eta(T)^{-1}$. In (7.13) the octic vector is **untranslated**. On the test, $1+L'v$ belongs to the one-dimensional inducing group by the lattice bounds. This group is unchanged on the way back to the test, since its weights have no second block. Thus the ordered product on that line has value $\Lambda_D(S)^{-1}\theta_D(1+L'v)^{-1}$. At no point do we commute a noncentral field element through an arbitrary weak mask.

## 3. Returning the lower factor at indices one and three

Write $B=\left(\begin{smallmatrix}A&M\\N&A+J\end{smallmatrix}\right)$ as in Contact12. Put $R_1=Qz$, $R_2=zQ$. Both are in $\mathcal L$. When $Q\ne0$, $R_1,R_2$ have degree at least two and have equal symbols at degree two, since the symbols there are products of field multiplications. With $H=pQ(1+R_2)^{-1}$ the factorization is
$$
 1+vL'=
 \begin{pmatrix}1&H\\0&1\end{pmatrix}
 \begin{pmatrix}1+p(1+R_1)^{-1}&0\\ z&1+R_2\end{pmatrix}.
$$
The upper shear belongs to the terminal weak group by the graph bimodule property of R Lemma 7.1 and inversion of positive increments. It contributes $\psi(\operatorname{tr}(NH))$. The remaining matrix lies in **every** earlier weak group back to $r$. Indeed both diagonal entries have the required unchanged bounds. At a stage $j$ between $r$ and $k$ the lower degree increases by $k-j$, and the cut $j/2$ decreases. Every preexisting centralizer lift stays a centralizer lift, and every arbitrary term of degree at least three stays above that bound. This proves intersection membership at every step. Applying (7.4) first with the upper shear and then with identity upper factor transports the same lower matrix to the original vector.

Factor the diagonal on the left. Its action there is scalar, since its increments have degree at least two, strictly greater than $r/2$, and lie in the strict predecessor lattice on each diagonal. It contributes the two predecessor characters and $\psi(\operatorname{tr}(JR_2))$. The remaining lower shear has entry $(1+R_2)^{-1}z$. By the last column of the table it is read on the lower fixed line at degree three or by strict trace above three. At degree one first remove the quartic-linear lift, whose centralizer determinant is one. Its perturbation is the trace against $M$. The remainder has degree at least three since the lower degrees are odd at $r$. Lower shears add exactly, so the action on $l$ is the trace character against $M$ throughout.

The graph exponent in (7.13) is minus the trace of
$$
 (A-D)p+QNp+Mz+(QA-DQ)z+QJz.
$$
The $J$ terms cancel cyclically. At the meeting $\deg M=k-2r$. Replacing $(1+R_2)^{-1}z$ by $z$ costs positive degree after pairing with $M$, since the correction starts at four when $Q\ne0$ and $k-2r\ge-3$. The upper trace cancels $QNp$ except for $-\operatorname{tr}(NpR_1 Q)$, since $\deg N=-k$, $\deg p\ge2$ and $\deg R_1\ge2$ when nonzero. Even that term is invisible for $k<4$.

The remaining diagonal quotient, including the small row, is
$$
 \frac{\theta_A(1+p+R_1)}{\theta_D(1+p+R_1)}
 \frac{\theta_A(1+R_2)}{\theta_A(1+R_1)}.
$$
If $Q\ne0$ it is a $D$-field translation, so the latter quotient with subscript $D$ would be one. The increment of $(1+R_2)(1+R_1)^{-1}$ starts at four. The strict traces for $A,D$ give the second quotient as $\psi(\operatorname{tr}((A-D)(R_2-R_1)))$, since the inverse correction starts at six and $\deg(A-D)\ge-4$. For $Q=0$ the same identity holds trivially. Commuting $D$ with $Q$ in the graph leaves exactly
$$
 \chi(p+R_1)\psi(-\operatorname{tr}(NpR_1 Q)),\qquad
 \chi(V)=\frac{\theta_A(1+V)}{\theta_D(1+V)}
                 \psi(-\operatorname{tr}((A-D)V)).
$$
At $k<4$ this is one, since $\deg V\ge2>k/2$ and the characters are aligned.

At $k=4$ changing $V$ by an increment of degree at least four does not change $\chi$. The strict traces cancel the linear term and the inverse corrections have degree at least six before pairing with $A-D$. At $V=tA$, write $E=D-A=\pm t^{-2}e_1\lambda$ with $\lambda$ extracting the last quartic coefficient. Then
$$
 t\operatorname{tr}(DE)=t\operatorname{tr}(AE)=0,\qquad
 t^2\operatorname{tr}(D^2 E)=\pm1 .
$$
Expanding $(1+tA)(1+tD)^{-1}$ through degree six gives $\theta_D(1+tA)=-m$, so $\chi(tA)=-s/m$. If $i,j$ are the two independent bits of $p,R_1$, the trace against $N=e_0\lambda$ gives the sign $(-1)^{ij}$ by $\lambda(A^2D e_0)=1$. Multiplication by the leading $Q$ is invertible on the relevant grade, so the two bits have uniform product measure. The four terms are $1,-s/m,-s/m,-1$. This proves the claimed average. All signs at degree zero use the binary residue character.

## 4. The first endpoint at index five

Here $p$ starts at four, $z$ at three and $Q$ has degree at least one or is zero. Consequently $L'v$ starts at four, while the degree-three part of $vL'$ consists of the lower mask of $z$ alone. All sixteen such masks occur with equal measure. The graph cancels the two trace actions. Pairing the remaining lower operator at $u$ gives zero for each nonconstant mask by the perfect pairing, and one for the two constant masks. The normalized average is $2/16=1/8$. This computation uses the original upper fixed line, even though the forward translation interchanges the lines.

## 5. Absolute values and phases

As a check independent of the phase identities, take self-dual coordinates for the rectangular trace pairing. A ground unit ball has volume $\sqrt2$. A coordinate of target minus source weight $d$ and threshold $h$ contributes $1/2-\lceil(h-d)/8\rceil$ to the base-two logarithm of volume. For the weak rectangle sum over
$$
       d=d_i-d_j+bw,\qquad 0\le i,j<4,\quad b=0,1,\qquad h=3.
$$
Add one for each grade $g$ on block $b$ with $k/2\le g<3$ and $g\equiv bw\bmod 2$, for its quartic-linear bit. For the opposite strict rectangle reverse the shifts, put $h=4$ and add the bits with $k/2<g<4$. Write $J_*,H_*$ for these two logarithms and $A_-$ for the normalized reverse average.

| $k$ | $J_*$ | $H_*$ | $R_+$ | $A_-$ |
|---:|---:|---:|---:|---:|
| 1 | −46 | 27 | $\sqrt8$ | $1$ |
| 2 | −50 | 30 | $1$ | $1$ |
| 3 | −51 | 30 | $\sqrt8$ | $1$ |
| 4 | −54 | 32 | $1$ | $-s/(2m)$ |
| 5 | −56 | 33 | $1/\sqrt8$ | $1/8$ |

Thus $J_*+H_*=-(18+k)$ in (7.6). Both $\det T$ and $\det S$ have valuation $-(18+k)$, so the quotient of the determinant moduli in (7.12)–(7.13) is $2^{-2(18+k)}$. The ratio of the two flag values has absolute value
$$
          2^{-2(18+k)} R_+/(2^{J_*}|A_-|)=2^{(18+k)/2},
$$
as required by (7.9). Both values are nonzero. The frame signs are trivial by the zero subleading coefficients, and the central sign has even exponent. The phase is $\mathcal E$ times the inverse phase of $A_-$. This proves the proposition.

## Reproduction and limits

Run the following command from the archive root with assertions enabled.

~~~text
python -B closure/six/weakcheck.py
~~~

The script checks the ten rectangle volumes and the five absolute-value identities, evaluates the 256 ordered upper and lower mask pairings, and computes the boundary on the Laurent matrices over $\mathbf F_2$ through degree four. We vary the two predecessor groups, the four choices of first-unit characters, the two independent degree-two bits and four arbitrary next-grade coordinates on each component. This gives $2\cdot4\cdot4\cdot16^2=8192$ evaluations. The matrix calculation evaluates the diagonal characters before merging them into $\chi$.

The proof above handles higher lifts and both characteristics. The check does not establish the occurrence or local coefficient theorems. The subsequent field evaluations of $\mathcal E$, the unequal tests and the comparison with the arithmetic records are separate arguments in the two notes.
