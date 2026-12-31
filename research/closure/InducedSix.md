# The inducing spaces and reverse integrals for the 22 quartic contacts

30 December 2026 · Supplement to [Contact22](Contact22.md)

We give an alternative evaluation of the twelve opposite-bit tests in §3 of Contact22, entirely on the degree-eight field. We also check the occurrence used for the four repeated families and give the strict variation and volume checks for §4. We use the same type constructions, field characters, separation tests, and translations as in Contact22. In particular **degrees in this note are in quarter steps** and the second slot in the joint flag represents the dual test.

We use [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf), in the version recorded in [WeakSix](WeakSix.md). We checked §§7.1–7.5, pp. 35–42 and Proposition 18.18, pp. 125–129. The deductions here are conditional on those local results. The same-class theorem and depth-zero calculation used for the four coincident tests remain separate inputs.

## 1. The initial vectors for the repeated replacement

Use the notation of Contact22 §2. Let $H$ be the binary quartic coefficient, $K=F[H]$, $P=P_H$. To apply R Proposition 18.18(iii) to $P^2$, choose the initial cut $\varepsilon$ in **ground valuation units** sufficiently small for its finite list of positive distances and gaps. For example, take $1/(4p)$ for a sufficiently large odd prime $p$. Then $2\varepsilon<1/4$, $2\varepsilon<Q_H=3/4$ and the denominator of $4\varepsilon$ exceeds four.

At this cut use $z=H^3$ for the block normalization in part (i). In the one-copy quartic the index three is odd, so the two lattices $\mathfrak h,\mathfrak j$ coincide. In fact the minimal recursion gives the positive coefficient-field ideal plus all maps raising the chain by at least two. Thus $H_\varepsilon=J_\varepsilon$. In normalized blocks its upper increments are $\mathcal O_K+\mathfrak j$, the diagonal increments and lower increments are $\mathfrak j$. The required upper character on $x\in\mathcal O_K$ is
$$
       \psi_F(\ell_H(H^3x))=(-1)^{\bar x}.
$$
Indeed the last coefficient has value one on $H^3$, and an increment of positive $K$-valuation raises its weight past $-9$. There is then no constant contribution to the last coefficient.

On the repeated inducing space these blocks belong to the compact inducing group. The diagonal and lower restrictions are the transferred characters and the trivial radical character, respectively. Reduction of an upper shear gives the transvection with entry $\bar x$. The finite cuspidal of $\mathrm{GL}_2(\mathbf F_2)$ acts by the sign on the three nonzero vectors, precisely the upper character above. Upper, diagonal and lower elimination now gives occurrence.

On the product $U\boxplus U\nu_\alpha$ realize normalized induction with the **lower** block parabolic $P_-$. Let $v$ be the tensor of the two one-copy inducing vectors. The section on $P_- H_\varepsilon$ given by
$$
 f(ph)=\delta_{P_-}(p)^{1/2}
         (U\otimes U\nu_\alpha)(p)v\,\chi_\varepsilon(h)
$$
and zero elsewhere is well defined. On the intersection only the diagonal and lower actions need to be checked. The modulus and the unramified twist there are one. The support modulo $P_-$ is compact open, and the section is a nonzero vector of character $\chi_\varepsilon$. This choice avoids imposing the nontrivial upper sign on a parabolic radical acting trivially.

For a simultaneous field translation $yI_2$, the two blocks have equal determinant modulus. The action on the section at the identity gains $\alpha^{v_K(y)}$ over the square of the one-copy action. Proposition 18.18(i) gives a one-dimensional character space since the weak and strict groups coincide. This determines the action on the whole line. The repeated type has the same ratio by the definition of $\alpha$. Both centers agree since $\alpha^4=1$. The product is unitary generic, with the same quartic endo-class in both factors. Thus parts (ii)–(iii) give trivial translation quotient against every disjoint test, as used in (6) of Contact22. This argument does not apply at the four same-class tests.

## 2. Six nonfixed characters against the opposite bit

Let $a,b$ be binary and distinct, $s_0^2=(-1)^a$, $m^2=(-1)^b$. Use $H,D,Z=P_H,F_1$ of Contact22 §3 with $e\notin\mathbf F_2$. The full multiplication on the $F_1$-space, written in the two polynomial blocks $1,Z$, has the form
$$
 B=\begin{pmatrix}H&M\\ N&H+J\end{pmatrix},
 \qquad N=e_0\ell_3 .
$$
Here $e_0$ is the first coordinate vector and $\ell_3$ extracts the last quartic coefficient. At the meeting the second offset is $-11$. There
$$
  \deg M\ge0,\qquad \deg N=-2,\qquad \deg J\ge-1.
$$
Indeed the last column has additional entries from $-t^{-2}X^4-t^{-1}\operatorname{Tr}_{E/F}([e])X^2Z$. Its first block has weight at least $-20$, its second at least $-21$, and its source has weight $-20$. At the initial field cut the offset is $-10$ and the strict and weak groups coincide. We use the predecessor character there with the **whole** perturbation $B-HI_2$, including $N$.

Put $Q=Z(D)$ so $L'=(1,Q)$. Its leading component is $t^{-2}D$ up to sign. As an interblock map it has degree zero. For a column $v=(p,z)^t$ in the reverse weak rectangle, both components start at degree one with one quartic-linear bit apiece, and all terms at degree two are free. Put $R=Qz$, $R'=zQ$. They agree to degree one. These bounds follow from the weak cuts $1,3/2$ in the quarter grading and the entry decomposition in R Lemma 7.1.

We claim that the normalized reverse average, before the fixed small-field translation, is
$$
                         -\frac{m}{2s_0}.
$$
To prove it, use upper elimination as in [WeakSix §3](WeakSix.md). The upper entry is $pQ(1+R')^{-1}$. In the remaining lower factor the diagonal blocks are $1+p(1+R)^{-1}$ and $1+R'$ and the lower entry is $z$. On returning from offset $-11$ to $-10$ the lower degree increases by one, while the diagonal bounds persist. Thus (7.4) of R applies to this same lower factor successively. At the initial cut the diagonal action is the product of the two predecessor characters times the trace correction against $J$. The lower shear paired with $M$ has trivial trace by the degree bound above. The $J$ term cancels the corresponding graph term.

The upper Whittaker trace against $N$ cancels the linear graph term and leaves $-\operatorname{tr}(NpRQ)$. Terms with two occurrences of $R$ are invisible since $-2+1+2>0$. For the two diagonal characters one obtains
$$
 \frac{\theta_H(1+p+R)}{\theta_D(1+p+R)}
 \frac{\theta_H(1+R')}{\theta_H(1+R)}.
$$
The second quotient has trace exponent $\operatorname{tr}((H-D)(R'-R))$. Indeed $Q$ is a field translation for $D$, the difference has degree at least two and the inverse correction paired with $H-D$ has degree at least $-2+2+1$. Combining with the graph leaves
$$
 \chi(p+R)\psi_F(-\operatorname{tr}(NpRQ)),\qquad
 \chi(V)=\frac{\theta_H(1+V)}{\theta_D(1+V)}
              \psi_F(-\operatorname{tr}((H-D)V)).
$$
This derivation uses only the field $F[X]/F_1$. In particular it avoids comparing the later projectors for $F_1$ and $Z^2$.

The same strict bound shows $\chi$ depends only on the first bit. Write $\Delta=D-H$. The last-column formulas give
$$
   \overline{t\operatorname{tr}(\Delta^2)}=0,\qquad
   \overline{t^2\operatorname{tr}(D^2\Delta)}=1 .
$$
For the first formula use the integral last diagonal entry of the rank-one column. For the second, $\Delta$ has leading column $\pm t^{-2}e_1\ell_3$ and $\ell_3(D^2e_1)=1$. Dividing $1+tH$ by $1+tD$ and using strict trace, the linear term cancels the graph up to the first displayed residue, and the second residue gives a minus sign. Since the field-prime coordinates of Contact22 give $\theta_H(1+tH)=s_0^{-1}$ and $\theta_D(1+tD)=m^{-1}$, we obtain $\chi(tH)=-m/s_0$.

If $i,j$ are the bits of $p,R$, the residual upper sign is $(-1)^{ij}$ by $\ell_3(H^2D e_0)=1$. The two bits are independent and uniform because the leading $Q$ is a field isomorphism on the graded lines. The average of $1,-m/s_0,-m/s_0,-1$ proves the claim.

For completeness the field action in the forward translation contributes $s_0^{-1}$ after division by $W$. Indeed with $z_*=1+e$ the normalized unit is $1+[z_*]tB+(tB)^2$ through degree two, now read over $E$. Replacing $tB$ by $tH$ and applying the perturbation give the same trace sign twice. The predecessor norm of $1+[z_*]tH+(tH)^2$ has value $s_0^{-1}(-1)^a=s_0$. On the small side the corresponding norm of $1+[z_*]tD+(tD)^2$ is $1+tD+(tD)^2$ through degree two, of value $m$. These expansions use the scaled coefficient differences of Contact22 §3. The third unit is trivial. Thus (7.9) gives
$$
       \frac{P_Y}{W W(Y)^2}
           =s_0^{-1}m\left(-\frac{s_0}{m}\right)=-1 .
$$

## 3. Nonbinary second digit and the moving graph

For Contact22 §4 the common predecessor can be taken as $D$ on the two summands. We first identify the initial graph. Use the basis $B^i,[A]B^i$ over $F$, $0\le i<4$, in two blocks. Reduction $L'$ on the first block sends $B^i$ to $D^i$. To compute the second block let $\sim$ mean equality of initial symbols. From $P_b(B)\sim[A]t^{-2}B$ and $B^4\sim t^{-3}$ we obtain
$$
 [A]\sim t^5 B^3 P_b(B),\qquad
 [A]B^i\sim t^2 B^{i-1}P_b(B)\quad(1\le i<4).
$$
All representatives on the right have polynomial degree less than eight and reduce to zero at $D$. By R (7.11) reduction has nonnegative degree. Thus $L'-L_0$ raises degrees by at least one, where $L_0=(1,0)$ in this basis. This argument does not require that the second summand equal the exact kernel of $L'$.

At the meeting $B-DI_2$ has degree at least $-2$. The first degree of $v$ intertwines the initial quartic multiplications. With $L=L'$ we have
$$
  \deg(LB-DL)\ge-2,\qquad
  \deg(Bv-vD)\ge-1,\qquad \deg L\ge0,\quad \deg v\ge1 .
$$
The first bound follows also from R (7.11), and holds for $L_0=(1,0)$ directly. We prove the two invariances without assuming that any weak coefficient is nonzero.

Write $G=1+vL$, $H=1+Lv$. Remove the fixed small translation and keep the graph sign in (7.13). For a change $v\mapsto v+h$ with $\deg h\ge2$, factor the strict corrections on the right of $G,H$. Their actions are the trace characters at degree two and above. The inverse in the small slot gives the opposite sign. After subtracting the graph change the exponent is
$$
 \operatorname{tr}\bigl(B(G^{-1}-1)hL\bigr)
      -\operatorname{tr}\bigl(D(H^{-1}-1)Lh\bigr).
$$
Beyond the first term of each inverse the degree is at least $-3+2+2=1$. The remaining expression is the trace of
$$
              (DLv-LBv)Lh ,
$$
which has degree at least $-2+1+2=1$. Thus the value is unchanged, including at a zero of the marked coefficient.

Now vary $L\mapsto L+J'$ with $\deg J'\ge1$. The strict changes are $vJ'$ and $J'v$. After cancelling the graph as before the degree-zero candidate is
$$
 -\operatorname{tr}(BvLvJ')+\operatorname{tr}(DLvJ'v)
       =-\operatorname{tr}\bigl(J'(Bv-vD)Lv\bigr).
$$
It vanishes since $1-1+1=1$. Both calculations use cyclicity of the rectangular trace. In the powers coordinates $L'-L_0$ has degree at least one, so the reverse evaluation may indeed use $L_0$ and the four leading columns only.

The two nonzero terms of that sum can also be checked on the marked line. With $E_0=E_{12}$, $p=tD$, $N_0=xL_0$, the commutator with the normalized upper shear has exponent
$$
     \operatorname{tr}_2(A[E_0,N_0])=x_1+x_2.
$$
The upper shear is Whittaker in the powers flag since it kills the first four powers and maps the complement into their span. Conjugating by it forces the two coefficients with unequal bits to vanish. For $x=(1,1)^t$ one has $N_0=Z_0+E_0$. In the strict comparison with $(1+[Z_0]tB)(1+pE_0)$, the inverse correction at the next degree multiplies the degree-two difference by $-pN_0$. In the notation of Contact22 §4, direct multiplication in $\mathbf F_2$ gives
$$
 \bigl(q(N_0 Z_0),\operatorname{tr}_2(Z_0E_0),
         q(Z_0E_0),q(E_0 Z_0)\bigr)=(1,1,0,0).
$$
The graph and shear remove $d(Z_0)$. Hence the average is $(1+\gamma)/4$, with
$$
 \gamma=(-1)^{1+b}m\ell(Z_0)\Psi(a^2Z_0),\qquad
 \gamma^2=(-1)^{b+\operatorname{Tr}(aA)}=-1 .
$$
Only the numerator uses the inverse large translation. Its marked coefficient after the scalar factors are removed is $(-1+(-1)^b\ell(1))/2$, by the ordered involution product of Contact22 (7). The square of $\ell(1)$ is $-1$. The coefficient therefore has modulus $1/\sqrt2$.

## 4. Opposite volumes as a check

For the eighteen full field families the following table lists the logarithms of the weak and opposite strict volumes, the modulus of the forward coefficient and the modulus of the reverse average. Both coefficients are normalized at the unshifted row. In the first row the strict graph cancellation is the aligned calculation in Contact22 §3.

| Cases | Pair Swan | $\log_2\operatorname{vol}\mathfrak j_{XY}$ | $\log_2\operatorname{vol}\mathfrak h_{YX}$ | Forward | Average |
|---|---:|---:|---:|---:|---:|
| Six families, matching bit | 20 | −50 | 30 | $1$ | $1$ |
| Six families, opposite bit | 22 | −54 | 32 | $1$ | $1/2$ |
| Twelve nonbinary families | 22 | −54 | 32 | $1/\sqrt2$ | $\sqrt2/4$ |

Compute Haar volumes in the original monic block coordinates, before the change to $1,[A]$ in §3. With $k=1,2$ the second offset is $-9-k$, and a weak coordinate of target minus source weight $d=-3i+3j-b'(9+k)$ contributes $1/2-\lceil(2-d)/4\rceil$, for $i,j=0,\ldots,3$ and $b'=0,1$. Add the two free linear bits. In the strict opposite rectangle reverse the offset and add those bits only at $k=1$. The volume products give exactly minus the pair Swan on the logarithmic scale. If this Swan is $c$, the determinant modulus quotient is $2^{-2c}$. In each row, multiplying by the forward modulus and dividing by the weak volume and reverse average modulus gives $2^{c/2}$, exactly the normalization of R (7.9).

The volume identity checks the absolute values only. The phase calculations above use the graph, the small inverse action and the choice of marked row. They leave the same-class calculation, the field parameterizations and the independent arithmetic comparison in their original notes.
