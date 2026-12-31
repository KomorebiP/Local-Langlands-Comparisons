# Quartic pairs and repeated wild constituents at two

Research argument for review · 30 December 2026

I work in residue characteristic two, in either field characteristic. I use the versions of Fukuhiro Ueda's [prime-power reduction R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf) and [quartic construction Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf) identified in [Through-seven §1](Through-seven.md). In particular I use their local calculations in addition to their stated correspondence theorems. The range extension here is a proposed deduction. It needs review of the dependencies in Part 6 of R. I give a separate short argument in §1 that does not depend on my use of Part 6.

For an irreducible Weil representation $V$, let $d(V)$ be the dimension of a constituent on wild inertia, $D/F$ its tame stabilizer field, $r(V)=d(V)[D:F]$ and $h(V)=\dim V/r(V)$. Thus $r$ is the rank with each distinct constituent counted once, and $h$ is its multiplicity. I call $V$ full if $h=1$. The formula for the number of unramified self-twists is $h f(D/F)$ by R, Proposition 2.3. In ranks a power of two $D/F$ is unramified, so the number is precisely $\dim V/d$. Duality preserves $r,d,h$.

**Proposed comparisons.** Let $C$ be the local quartic map of Q in the Weil-to-supercuspidal direction. Both $L$- and $\varepsilon$-factors agree, for all $s$ and all nontrivial additive characters, for a pair $S,T$ in rank four in any of the following cases.

1. At least one of $r(S),r(T)$ is at most two.
2. Both $d(S),d(T)$ are at most two, equivalently both entries have a nontrivial unramified self-twist.

There is no Swan bound. The second assertion includes two disjoint full lines with neither multiplicity available for reduction. Among all quartic pairs the only possible omissions are **two full lines with at least one totally wild**. Throughout I compare the ordered pair with the second entry dualized. To get the ordinary pair take $T^\vee$ in place of $T$ since Q respects duality.

## 1. A direct argument for repeated lines

Use R, Theorem A with $k=1$. The rank-two pair input is [Q, Theorem 25.2.21](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1415). Write $C$ also for the maps through degree three. For each orbit with $r\le2$ take the one-copy match of R. Given the presentation
$$
U=\operatorname{Ind}_{D/F}\eta,\qquad
V=\operatorname{Ind}_{D/F}(\eta\otimes\tau),\qquad
\dim \tau=h
$$
where $\tau$ is tame irreducible and $\eta$ extends the chosen constituent, use [R, (21.1)–(21.2), pp. 153–154](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=153) to define $B(V)$ for **any** $h$. In these formulas the quadratic residue factor is trivial. The label is the norm lift of the one-copy label times the $d$-th power of the regular residue character defining $\tau$. The simultaneous scalar on a parameter field $K$ is the $h$-th power of the one-copy scalar times $(\det\tau)\circ N_{K/D}$. A change of extension of the constituent cancels in both prescriptions by Corollary 18.16. Lemma 21.1 gives a bijection onto each assigned endo-class with the right center in all these multiplicities.

Two such entries on the same orbit have the required pair factors. Indeed the proof of R, Theorem 21.2 works here with no bound on $h$. Theorem 16.2 on the split side uses arbitrary multiplicities. In Proposition 21.8 both the adjoint comparison and the distinct interior comparisons involve two copies of degree $d\le2$ over tame fields. Proposition 21.9 and the finite calculation in §21.7 impose no upper rank. This also works for any one-copy normalization on the same class with the right center and the internal tame twisting rule, since its common scalar and residue label cancel in §21.7.

On disjoint orbits the arithmetic replacement for $V$ is
$$
 V^\circ=(h-1)U\oplus U',\qquad
 U'=\operatorname{Ind}_{D/F}(\eta\,\det\tau).
$$
The matrix replacement is the normalized product of $h-1$ copies of $C(U)$ and one $C(U')$. [R, Lemma 18.17 and Proposition 18.19, pp. 125–130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) give equality of factors before and after replacement on each side, provided the other entry has disjoint wild orbit and different endo-class respectively. Only the one-copy comparison is needed for the altered factor. The determinant of the virtual tame difference is trivial. On the matrix side the two simultaneous actions agree, including on a prime of $K$, by (21.2). The lattice and marked-vector proof in Proposition 18.18 uses an arbitrarily small cut and imposes no bound on $h$ or the rank of the disjoint test. Equivalently see the direct formulation in the proof of R, Lemma 25.2. The unitary argument extends by unramified translation in the variable, since the formula for the simultaneous scalar commutes with that translation.

First test a repeated quartic against ranks one and two. Equality of orbit and equality of class coincide here by R, Theorem 13.1. The common-orbit proof or the replacement reduces everything to known identities. The center and these tests force $B(V)=C(V)$ in rank four by local converse as in Q, §26.1.3. This identifies **all** repeated quartics, including all images on the corresponding classes by Lemma 21.1. In particular, if an arbitrary quartic $T$ is disjoint from such an orbit, $C(T)$ cannot belong to the assigned class by injectivity of Q. No class description of a totally wild quartic is needed.

Now test an arbitrary multiplicity on $r\le2$ against any quartic. In the disjoint case the replacements use only the rank-one and rank-two tests of Q. In the common case the quartic itself is already the repeated construction just identified. This proves assertion 1 and, in particular, gives **all tests through rank four on rank-eight entries with $r\le2$**. Rank-three tests use R, Theorem A directly after the same replacement. The construction gives a bijection onto the union of the assigned endo-classes in rank eight. Its output there is unique from the center and these comparisons.

## 2. Full quartics with $d\le2$

It remains to handle two full lines of rank four with $d\le2$. For each line $X=\operatorname{Ind}_{D/F}\eta$ let $l=[D:F]=4/d\in\{2,4\}$. The parameter is in the $l$-self-twist stratum. [Q, (1.1.3), Proposition 1.1.19 and §26.1.3](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=36) identify $C(X)$ with algebraic induction of the interior match of $\nu_l^{-1}\eta$, where $\nu_2=1$ and $\nu_4$ is unramified quadratic. Here are the consequences needed in place of the unrestricted assumptions of Part 6 of R.

* **Classes and conductors.** The assigned class is $\Theta_F[X]$ of R, Theorem 13.1 for $k=1$. In fact the unramified correction leaves the simple character unchanged, and the interior correspondence has degree $d\le2$. This argument applies over every field used here. [R, Corollary 13.2](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=76) gives the actual class lifts indexed by the wild constituents and equality of the normalized Swan conductors even for a pair of these full quartics. The Euler factors match by unramified twists, duality and injectivity. This supplies the needed conductor and lift conclusions of Propositions 25.1 and Theorem 26.5. In particular all aligned restrictions in §28 below use the actual interior classes. The restrictions over the unramified fields of degree two or four are full constituents of degrees at most two, since the initial orbit has even length.
* **Tame variation and common orbits.** Multiplying $\eta$ by a tame character of $D$ changes the simultaneous scalar by the pullback under $N_{K/D}$, by (13.3) and (17.7) of R, with $K$ the parameter field. The fixed correction $\nu_l$ cancels. Thus the common-orbit computation in §1 applies, now with $r=4$ and $d\le2$. In particular on the diagonal the central constant is $(\det X)(-1)^3$ by R, Lemma 21.6.
* **Complementary phase.** On a full line the residue label is the residue restriction of $\det\eta$ by [R, Proposition 17.1, (17.9)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=100), since $\nu_l$ is unramified. The center is prescribed by Q. These give (17.12). Any two types satisfying it differ only in the scalar on a parameter-field uniformizer by a $d$-th root, since $D/F$ is unramified. One of these types satisfies (18.3) by the centered-type lemma on p. 106, so all do in the indicated quotient. For two disjoint lines of finite image define
$$
 E_F(S,T)=
 \frac{\varepsilon_F(1/2,C(S)\times C(T)^\vee,\psi_F)}
      {\varepsilon_F(1/2,S\otimes T^\vee,\psi_F)}.
$$
Use the additive character of R with conductor ideal $\mathfrak p_F$. [R, Proposition 18.4](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=108) gives $E_F(S,T)\in\mu_{2^\infty}$, since the pairs on each Mackey field have degrees $d(S),d(T)\le2$. The full quartic comparison is absent from that proof.

The last statement is weaker than $E_F\in\mu_2$ from R, Proposition 25.8. The distinction matters because that proposition uses a degree-eight comparison. I use only that raising a root of two-power order to **any odd power** is injective and that such a root which is also of odd order is one.

## 3. The restricted descent argument

I verify the hypotheses inside the proof of [R, Proposition 26.6, p. 190](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=190) for **odd unramified** $B/F$ only, with degree $v$. Both orbits remain transitive since their lengths are powers of two, so their restrictions remain irreducible and full. Section 2 identifies their classes with the single lifted classes and gives the shifted conductor $A=\operatorname{Sw}(S\otimes T^\vee)$ on both levels. This supplies occurrence in Lemma 18.5 and the norm comparison in Lemma 18.7 without assuming equality of the two upper constants. Centers on ground scalars are the $v$-th powers by the determinant. The two comparisons of Propositions 18.12 and 18.13 give, modulo roots of odd order,
$$
 E_B(S|_{W_B},T|_{W_B})/E_F(S,T)^v
 \equiv\delta_1(t_1)^{-1}\delta_2(t_2).
$$
Here the $\delta_i$ are the single-line field characters of (18.18), unramified of order dividing $d_i$, and $t_i$ are the two polynomial translations of Lemma 18.6.

For $d_i=1$ this character is trivial. For $d_i=2$ hold its presentation fixed as first entry and apply the same comparison to the detector from [R, Lemma 18.14](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=123). It loses the only factor of two in ramification, hence has ramification index one, full degree at most two and trivial field character. Its unramified restriction to $B$ stays full and irreducible. Both comparisons with this detector are supplied by Q, and the first translation has odd valuation. Consequently $\delta_i=1$. The use of a fixed presentation is legitimate by Proposition 18.9 and the argument on p. 190, taking one sufficiently small cut for the pair and both detectors. Since both defects have two-power order the resulting equality is exact,
$$
 E_B(S|_{W_B},T|_{W_B})=E_F(S,T)^v.
$$
This allows arbitrarily large residue fields of odd relative degree in the following step.

## 4. The two-primary calculation for disjoint full quartics

I use the split calculations of [R, §28, pp. 193–209](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=193). Here I give the dependency check for this smaller range. In §28 phase congruences retain the two-primary part. Each time a congruence on defects leaves a power $E_F(S,T)^j$ trivial modulo roots of odd order with $j$ odd, §2 gives $E_F(S,T)=1$. I do not invoke Theorem B or its Proposition 25.8.

Write $z$ for the distance of the classes and $Q_S,Q_T$ for the two critical depths. The dichotomy with a strict alternative in Lemma 28.1 is a statement about the two field lines. All proper predecessor fields have degree one or two by graded divisibility. We can choose the full parameter $Z$ realizing such a predecessor by Theorems 13.1 and 2.2, and match the embeddings of its residue field by Corollary 13.2. In the notation of (28.1), the predecessor has ramification and residue degrees $e,f$, the last increase has respective ratios $a,b$, and
$$
 efab=4,\qquad ea\le2,\qquad fb\ge2.
$$
These follow from §2 for the full line being varied. Over the unramified field $D$ of degree $fb$ the component $U$ has degree $ea$. The repeated approximation $N$ downstairs has constituents of rank $ef\le2$. Above, $M$ has constituents of rank $e$. These assertions include the unramified twists in (28.1). In particular every constituent comparison in the rectangles other than the original pair is available from Q and the lower pair theorem, with the diagonal of §2 available as well.

**Strict case.** Suppose $z>Q_S=y$ after exchanging the entries if needed. Use the $fb>1$ branch of Proposition 28.4 only. Take $A=\operatorname{Sw}(Z\otimes T^\vee)/f$ and choose $W$ with $B=\operatorname{Sw}(Z\otimes W^\vee)/f$ odd. For $e>1$ the detector of Lemma 18.14 on the predecessor has this property, with contact strictly greater than $y$ since it drops ramification at an earlier approximation. For $e=1$ use the deep odd-break character of p. 197. The full test has rank at most two. For $L=T,W$ use the ratios $R_L=G_F(S,L)/G_F(N,L)$ and $r_L=G_D(U,L|_{W_D})/G_D(M,L|_{W_D})$ with $G$ either central factor. Dimension-zero induction gives $R_L=r_L$ arithmetically. Proposition 28.3 applied as on p. 197 gives $R_T^B R_W^{-A}\equiv r_T^B r_W^{-A}$ on the matrix side. The restrictions of $T$ to $D$ have degree at most two by §2. The class alignments, conductor shifts and principal readings in this application use the actual lifted simple characters from §2. Thus only $E_F(S,T)^B$ remains, which suffices.

**Common full truncation.** Suppose $z<\min(Q_S,Q_T)$ with the common truncation of degree four. Write $4=df'$ for the common ramification and residue degrees. For $d=2$ take the full detector at the last loss of ramification as in Lemma 18.14. It has rank at most two, and after extension to the unramified field of degree $f'$ its components have rank one. Its exponent $j=\operatorname{Sw}(S\otimes Z^\vee)/f'$ is odd. For $d=1$ use the ground scalar variant of Lemma 28.5, with $j=1$. The product calculation in the proof of Proposition 28.6 gives
$$
 E_F(S,T)^j\equiv
 \left(\prod_{\sigma\in\operatorname{Gal}(D/F)}
 E_D(U,V^\sigma)/E_D(V,V^\sigma)\right)^j,
$$
where $U,V$ are aligned inducing components and $D/F$ now has degree $f'$. In this calculation the self factor of $T$ is known by §2, the weak average on the aligned component is unchanged by the actual interior lift, and all the detector comparisons are in the supplied range. Every pair over $D$ on the right has both ranks at most two.

**Simultaneous change.** Suppose $z=Q_S=Q_T$ with a common proper predecessor. Enlarge the residue field by an odd unramified degree as needed for Lemmas 28.7 and 28.11, using §3. Such extension preserves the coprime graded relations of power-of-two residue degrees. In Proposition 28.12 there are just three possibilities for the calculation.

| Ratios | Comparison in R, pp. 208–209 | Largest interior rank |
|---|---|---|
| $a>1$ | $a=2,e=1,fb=2$. Use rectangle (28.7). The doubled ramification makes $eay$ odd. | $ea=2$ |
| $a=1,\ f>1$ | $b=f=2,e=1$. Use the rectangle over the predecessor's unramified field, with the unchanged finite average of Lemma 28.8. | $eb=2$ |
| $a=f=1$ | $eb=4,b>1$. Use the three-term ratio against $Z^{\oplus b}$ and its $b$ conjugate interior ratios. Use Lemma 28.11 for $ey$ even. | $e\le2$ |

In each line $G_F(S,T)$ occurs once. The remaining ground factors are against smaller constituents or among those constituents. The signs and principal-unit products are exactly the ones in the proof of Proposition 28.12, which uses only the split identities of Lemmas 28.7, 28.8 and 28.11, the off-component calculation of Proposition 28.3 and the above class and factor data. In particular the independent Proposition 28.10 is not an input. This gives trivial defect modulo odd roots over the enlarged field, and hence trivial defect downstairs.

The three cases prove assertion 2. Unramified twists reduce to finite image, and equality of conductors and centers extends the comparison to every spectral parameter and additive character.

## 5. Higher ranks covered and the next omitted pairs

Here is a consequence using also the argument of [Through-seven §§2–4](Through-seven.md). Use all full ranks $r\le7$ with $d\le2$ and all pairs between them. The only exclusion within the ranks through seven is $d=4$ in degree four. For the full rank-four lines just included, §2 gives exactly the one-copy normalization of that argument. Indeed they satisfy (18.3), and their detector comparisons hold by Q, so uniqueness of the remaining scalar identifies the choices.

For any pair in this enlarged set the two upper lists in R, §18.2 have full ranks in $\{1,2,4\}$. Each constituent still has wild degree at most two because the common extension is tame. The new crossings of rank four against four are thus covered by assertion 2. Every detector used to remove a scalar has degree at most three. This verifies the two changes needed in the disjoint full proof in Through-seven. The common-orbit proof of §1 applies since $d\le2$. Arbitrary multiplicities can now be added by §1 on disjoint and common orbits alike. Thus the proposed local bijection on
$$
 d(V)\le2,\qquad r(V)\le7
$$
has all mutual ordered pair comparisons without a rank or Swan bound on the multiplicities. The corresponding matrix locus has wild degree at most two and endo-class degree at most seven. At rank four it agrees with Q by §1 and the full construction of §2. Through rank seven it agrees with the previous maps by the half-rank comparisons. The dualized formulation gives ordinary pairs on this larger locus as well. For duality use the type construction. Choose the simple character for $V^\vee$ to be the inverse and the Heisenberg operators dual to those for $V$ as in R, §16. Its full input is $U^\vee$ because the full map commutes with duality in the range through seven. Its tame parameter is $\tau^\vee$. The residue label and the simultaneous scalar in (21.1)–(21.2) both invert, so the extended type is precisely the dual type. This proves $B(V^\vee)=B(V)^\vee$.

For rank eight the result covers all tests of rank at most four on $r\le2$, and all such tests except the totally wild quartics on $r=4,\ d\le2$. The case $r=4,\ d=4$ and all full rank-eight lines require further work. In particular this argument has no use of a quartic class lift for $d=4$, for which the inputs of §2 no longer apply.

**Lead for a full rank-eight line, unproved.** Take $D/F$ unramified of degree four, $\chi$ quadratic of conductor two over $D$ with a degree-four residue label and $W$ a self-dual rank-two Swan-one entry over $D$. Try $S=\operatorname{Ind}_{D/F}(\chi W)$ with predecessor $Z=\operatorname{Ind}_{D/F}\chi$. The conjectural test at the final change $y=1/2$ is $Z$. If a centered self-dual type for $S$ is available, duality and equal centers force the discrepancy at $Z$ to square to one, allowing an orientation by a sign when the detector exponent is odd. For full tests of smaller two-power rank with $d\le2$ and $z>y$, try the strict comparison of §4 using a deep odd-break character with known standard stability. This needs an independent check of the type, its self-duality, the detector exponent, the boundary tests at $z=y$ and every ground and interior comparison in the unequal-rank calculation. Totally wild quartic tests would still require a separate argument.
