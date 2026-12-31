# Reconstruction by finite comparisons

Research note · 30 December 2026 · proof for review

## 1. What I claim

Fix a nonarchimedean local field $K$, with residue characteristic $p$ and residue size $q$. Use smooth complex representations, geometric reciprocity, normalized induction and the standard Rankin–Selberg normalization with the Tate convention in rank one. Write $G_n(K)$ for irreducible Weil classes and $A_n(K)$ for irreducible supercuspidal classes of $\mathrm{GL}_n(K)$. These symbols denote *sets of classes*. A multiplicative character twists a matrix representation through the determinant.

**Reconstruction theorem.** Assume the finite simultaneous comparisons in §2, the numerical theorem of Henniart and the local converse theorem of Jacquet and Liu. Assume the finite matrix catalogue of §3 and availability of the local evaluations specified there. Then the procedure in §§3–6 calculates the correspondence in both directions on these classes. Under the segment and quotient rules it gives the full Frobenius-semisimple Weil–Deligne correspondence. All pair factors are preserved. With Ueda's Theorem A one can restrict the existence input to the rows and pairs specified in §7.

For field transport and the application of Theorem A the hypotheses are taken over all fields under discussion, including all finite tame extensions. This is a reduction with a proof of termination. Sections 8–9 identify the substantial global theorems that supply the existence input. The mathematics proving termination can use a global theorem even though the computation calls only local operations. I make no assertion that this supplies a new proof of that global theorem, priority for the construction, or a fast implementation.

I take finite inputs as in [Local computation, §1](Local-computation.md). An arbitrary unramified scalar is kept separately. On the matrix side I use inducing data and, in general, Langlands classification data. The output specifies an isomorphism class. There is no claim of extracting such data from an unspecified infinite-dimensional oracle.

## 2. The finite simultaneous comparison used in the proof

For every finite Galois $E/K$ put $D=\mathrm{Gal}(E/K)$. Regard representations of $D$ as Weil representations by inflation. Use the following statement, denoted by (F).

* There exists a choice $b_E(R)\in A_{\dim R}(K)$ for **all** $R\in\mathrm{Irr}(D)$ at once. It agrees with reciprocity in degree one and carries determinants to central characters. It commutes with duals and twists by characters of $D$.
* For every two entries the two pair factors $L$ and $\varepsilon$ agree, for every nontrivial additive character. The pairs include the two entries of the same degree and in particular $(R,R^\vee)$.

The choices are allowed to change when $E$ changes. This does not require field transport, surjectivity, an algorithm to find $b_E$, or even a preferred choice on one quotient. It is a strong theorem. In particular, applying it to larger and larger quotients is a classical way to prove existence of the correspondence. A separate choice just for each pair, possibly changing the image of $R$ with the test, would be insufficient here.

Two consequences will be used. First, $a(b_E(R))=a(R)$ by the test against $1$ with an additive character of conductor ideal $O_K$. Second, the map is injective. For instance the order of the pole at $s=0$ of $L(s,R\otimes S^\vee)$ is $\dim\mathrm{Hom}_D(S,R)$. This follows by diagonalizing Frobenius on inertia invariants. If two different irreducibles had the same image, the matrix pair against the dual of the first would have to have two different pole orders.

## 3. How to find the finite tests

Fix $n>1$ and suppose lower ranks have already been constructed. For a finite-image irreducible $R$ set $\omega=\det R$, interpreted on $K^\times$, and $c=a(R)$. Use the following local operations.

1. Construct a finite list $\mathcal C$ of genuine rank $n$ supercuspidal isomorphism classes of center $\omega$ containing **every** such class of conductor $c$. Remove duplicates. Extra conductors do no harm. See Research XVI.1, [Catalogue, §§1–2](inputs/Catalogue.md) and [Local computation](Local-computation.md). This step uses only the type and intertwining argument in the first two sections of the catalogue.
2. Enumerate finite-image Weil irreducibles $S$ of dimensions $1$ to $\lfloor n/2\rfloor$ fairly. One can enumerate finite separable splitting fields over a dense countable defining field, take their local Galois groups and run through their irreducibles. Krasner approximation reaches every finite Galois extension, including in equal characteristic. Repeated entries do no harm. There is no need for an a priori depth bound.
3. For such a test compute the already constructed $A(S)$ and the column of values
   $$g_S(\pi)=\gamma(s,\pi\times A(S),\psi)\qquad(\pi\in\mathcal C).$$
   Fix one $\psi$ of conductor ideal $O_K$. Compare exact functions of $q^{-s}$. All test ranks are unequal to $n$, so the supercuspidal Euler factors are $1$. Retain a column only if it separates some pair still tied after the previously retained columns. Stop once every class is distinguished.
4. Compare the retained columns with
   $$h_S(R)=\gamma(s,R\otimes S,\psi).$$
   Output the class on which all these values agree. If there is only one candidate there are no necessary columns.

**Termination of step 3.** The [local converse theorem, Jacquet–Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656#page=2) separates these classes with generic twists of ranks up to half. Supercuspidal tests suffice by multiplicativity on the generic constituent of an induction and the classification of generic representations. By the lower rank bijections, every supercuspidal twist is an unramified twist of some $A(S)$ in our enumeration. The justification for the finite-image normalization is in §5. An unramified twist just rescales the variable in a factor, so a distinguishing test remains distinguishing upon normalization. A discarded test is constant on each current block and remains so on every finer partition. Every pair is eventually separated. For $M>0$ classes at most $M-1$ columns are **retained** because the number of blocks increases. This is no bound on how many tests are tried, or on the cost of finding a column.

## 4. Why one candidate passes all the tests

I prove a stronger statement by induction. For every finite-image $R$ there exists a finite Galois $E_R/K$ through which $R$ factors such that for every finite Galois $L/K$ containing $E_R$, **every** choice in (F) for $L/K$ sends $R$ to the computed $A(R)$. I call this stability under enlargement. For a character this holds immediately by reciprocity.

Assume the assertion and the full correspondence on all smaller ranks. Complete step 3. Let $E_R$ be the compositum of a field through which $R$ factors and the finitely many fields $E_S$ for the **retained** tests. No computation of the choices in (F) is involved. For every $L$ as above, pick an arbitrary witness $b_L$ of (F). Then

$$
 b_L(S)=A(S)\quad\text{for all retained }S,
 \qquad b_L(R)\in\mathcal C.
$$

The first assertion is lower-rank stability. The second follows from center and conductor and proves nonemptiness even if initially no candidate is known. Now (F) gives $g_S(b_L(R))=h_S(R)$ simultaneously. The retained columns distinguish the list, so one and only one class passes. It is independent of $L$ and of the witness. This proves the assertion in rank $n$. The same proof works with any complete catalogue and any set of separating columns.

For any finite collection of already constructed finite-image entries, their stabilizing fields have a common finite Galois compositum. Taking a witness there proves simultaneous pair compatibility, including equal degrees. To prove compatibility with duality or finite-order twisting include the transformed entries and the twisting characters too. This also proves injectivity on finite-image classes. In particular, passing the finite selection tests is never used as a direct proof of the equal-rank identities.

## 5. From finite image to all irreducibles

Choose a uniformizer $t$. The inertia image of an irreducible smooth complex Weil representation $V$ is finite. A power of a Frobenius lift centralizes this finite image and thus acts by a scalar by Schur's lemma. Twist $V$ by an unramified character so its determinant on the reciprocity class of $t$ is $1$. The determinant on any Frobenius lift is then of finite order, so the scalar is of finite order. The twisted representation has finite image and factors through a finite Galois extension. Here one uses the usual identification of finite continuous quotients of the Weil group with finite Galois quotients, equivalently its profinite completion.

Write $V=R\chi$ with $R$ finite image and $\chi$ unramified. Set $A(V)=A(R)\chi$. The ratio of two such twists has finite order by comparing determinants. The preceding finite-order twist identity proves independence of the decomposition. An arbitrary smooth character is a product of a finite-order character and an unramified one. This gives all twist identities, and duality follows by inverting $\chi$. Center and determinant transform by $\chi^n$ and the local factor identities extend by the same unramified shift on both sides.

If $A(R)\chi=A(S)\eta$, equality of centers makes $(\eta/\chi)^n$ finite order. Thus $\eta/\chi$ has finite order, and finite-image injectivity gives $R=S(\eta/\chi)$ as classes. The resulting injection preserves Artin conductors by the rank-one test and commutes with unramified twists. [Henniart's numerical theorem, Théorème 1.2, printed p. 498](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3) says exactly that such an injection in each fixed degree is bijective. This use of counting avoids assuming coverage on the matrix side by global constructions.

Carry out the induction over all fields simultaneously. A field isomorphism transports the candidate representation, the determinant, the local factors and the lower-rank correspondences by the induction hypothesis. The transported and newly computed representations therefore give the same factors against all supercuspidal tests up to half rank for a common transported additive character. The local converse theorem identifies them. This proves field transport even if the orders, characters, lists and order of trials differed. The rank-one assertion is naturality of reciprocity. The same reasoning proves uniqueness rank by rank.

## 6. Inverse and general parameters

For a given matrix input normalize the center on $t$ to one. Enumerate finite-image $R$ of that determinant and rank until $A(R)$ is the given class. Equality can be decided by intertwining or by the finite columns on a catalogue containing both classes. Surjectivity and the finite-image normalization prove termination. Undo the twist. One may instead construct both finite lists at fixed conductor and determinant and use the same columns as a table in either direction. The proof by enumeration needs no bound on the size of a Galois extension.

For general parameters decompose the Frobenius-semisimple Weil–Deligne representation into $V_i\otimes\mathrm{Sp}(d_i)$ with the usual centered special representations. Replace a summand by the essentially square-integrable representation for the segment of $A(V_i)$ with twists from $-(d_i-1)/2$ to $(d_i-1)/2$ in steps of one. Take the Langlands quotient in standard order, absorbing real twists into the ordering. In reverse, read the unique multisegment in the same convention. With symbolic scalars the output can be an unordered multisegment. To order the standard module explicitly I require comparison of absolute values of the scalars, available for algebraic inputs. The segment and quotient rules for pair factors are those in [Ueda, Theorem A](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6). The theorem applies because §§4–5 establish PP1–PP3 over every tame extension for every $k$. This step includes nonzero monodromy. A supercuspidal calculation alone only treats irreducible Weil inputs.

## 7. A smaller existence hypothesis using Ueda

Here is one way to combine the procedure with [Ueda's bounded reduction, pp. 6–7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6). Replace (F) by the following data, separately for every field $K$, finite Galois quotient $D$ and $N=p^k$, $k\ge1$. Write $H=\lfloor N/2\rfloor$.

* Supply simultaneous supercuspidal images only for dimensions in $\{1,\ldots,H\}\cup\{N\}$. Give the central character and standard conductor, with reciprocity in rank one.
* Require equality of gamma factors for entries of dimensions $d,r$ in the list with $2r\le d$, for one fixed nontrivial additive character of conductor ideal $O_K$.
* For the **prime powers** $1,p,\ldots,N$ in the list require duality, twists by characters of $D$, and pair $L$ and epsilon compatibility with every additive character, including equal degrees.

There are no chosen maps between quotients or between fields. This hypothesis follows from (F) by restriction. The auxiliary degrees of non-prime-power dimension here are used in proving stability. They are not part of Ueda's hypotheses.

**Proof.** Start with reciprocity and the rank-one formulas. Theorem A with $k=0$ supplies the ranks $1\le d<p$ on all fields. Whenever Ueda supplies a range, run steps 1–4 of §3 in increasing order for its new ranks. The supplied correspondence gives a class with the required center and conductor and all the required comparisons with the already calculated lower ranks. Thus the procedure recovers that class. This invocation needs no algorithm for evaluating Ueda's construction.

Suppose all degrees $d<N$ have been obtained in this way or at earlier prime-power stages. For a row of degree $d\le H$, compute its retained tests via §3. Recursively include their retained tests down to degree one. All degrees in this finite recursion are in $[1,H]$. Include the fields of definition of these entries in one compositum. On any larger quotient any witness of the smaller hypothesis at stage $N$ must agree with the computed class for that row, by induction **up this finite recursion**, starting at rank one. Indeed the center and conductor put the entry in the right catalogue and the half-rank comparisons force its value. This proves stability at stage $N$ for all required lower test entries even if their original construction used Theorem A.

Run the same argument for a rank $N$ row. It gives existence, uniqueness and stability as in §4, using only the specified ranks. Since $p^{k-1}\le H$, taking a common enlargement gives every prime-power identity required in PP3 through $N$, including $N$ against $N$. The finite twists and duals needed in §5 are also available on these ranks. The numerical theorem and transport argument prove PP1 and PP2. For transport one must compare against an arbitrary additional test $S$ of rank at most $H$. Include the finite recursive test sets for both the target and $S$ in the same enlargement. Their images are forced there, so the half-rank identity holds also for this $S$. Unramified rescaling and the change of additive character formula using the common centers give all the tests needed for transport. This uses the already constructed **full** lower ranks as twists.

We did this over every local field, in particular over every finite tame extension of any given base. Theorem A now supplies all degrees less than $pN$, with full pair compatibility and the segment rule. It agrees in previously constructed ranks by the same lower-rank uniqueness argument. This completes the induction, including $p=2$, where the initial range consists just of rank one.

For example at $p=2,N=8$ the simultaneous lists in this argument use ranks $1,2,3,4,8$. The prime-power identities include $8$ against $8$. Theorem A then reaches $15$, with pairs such as $13$ against $15$. Rank $16$ requires a further input. With (F) available unrestrictedly, §§3–5 already reconstruct the supercuspidal correspondence in every rank. Ueda changes what one must supply to pass between powers. The global argument supplies existence at the powers themselves.

## 8. Source of (F) in characteristic zero

I use the fixed finite extension step of [Henniart, Inventiones 139 (2000), 439–455](https://doi.org/10.1007/s002220050012), as detailed in [Carayol, Bourbaki 857, §§4.3–4.6, Proposition 4.6](https://www.numdam.org/article/SB_1998-1999__41__191_0.pdf#page=20). The global ground field may still depend on $E/K$. I use the proposition before independence of that field.

1. Brauer induction expresses characters of $D$ as **integral** combinations of monomial characters induced from linear characters of subgroups. Include the required duals and twists.
2. Henniart globalizes these inductions over a **common** base with the prescribed completion, using extensions and characters for which the requisite global automorphic inductions are available. The induced Weil representations and automorphic representations correspond at the unramified good places. The target components on the matrix side have unitary supercuspidal support as specified in §4.4.
3. Global functional equations with auxiliary highly ramified twists isolate the local gamma factors of pairs. The inverse Euler polynomials have roots on the unit circle in $q^{-s}$, while the dual polynomials at $1-s$ have roots of absolute value $q^{-1}$. There is no cancellation. Constant coefficient one fixes the Euler polynomials, hence also the epsilon identities.
4. Replace each monomial by the formal sum of its target supercuspidal support, with multiplicities. Give the free abelian group on all supercuspidal isomorphism classes the scalar product with these basis vectors orthonormal. The scalar product of two such sums equals the pole order at zero of their pair factor with the second entry dualized, by multiplying the factors of the unitary constituents. The analogous pole order for monomials is their character inner product. Thus the two Gram matrices agree.
5. Any integral relation goes to a vector of norm zero, hence to zero. Each irreducible goes to an integral vector of squared norm one, a single basis vector up to sign. The sum weighted by ranks equals its positive dimension, so the sign is positive and the rank correct. Multiplicativity, allowing integer powers, gives the pair identities. Determinants, duals and twists through $D$ are respected on generators and hence on these classes, as in Proposition 4.6(iii). Rank one follows from the central character identity. Changing additive character gives every $\psi$ since both sides then have the same determinant and dimension.

The global construction and comparison in steps 2–3 are imported mathematics. Steps 4–5 explain why the virtual construction furnishes the simultaneous positive entries required in §2. This route uses a major part of an existing proof of local Langlands. Independence here concerns the absence of an assumed completed local bijection or an oracle for its values.

## 9. Source of (F) in characteristic $p$

See [Function fields, §§1–5](Function-fields.md). A retraction of Katz realizes the entire finite quotient over a rational function field. Lafforgue provides the automorphic objects with the right unramified parameters. Global functional equations and a deep twist at the second possible bad place compare gamma factors. A polynomial argument for the full supercuspidal support recovers the Euler factors and forces each component at the target place to be supercuspidal. The same globalization works for all entries of a given quotient. This uses global Langlands for function fields with its lower-rank inputs. It does not call the general local correspondence in Lafforgue's Chapter VII.

## 10. What would still be needed for a purely local proof

In §§4 and 7 the exact missing step upon removing the global theorems is **joint existence**. Even with equal cardinalities and pairwise distinct rows, a prescribed vector need not occur on the other side. For instance the two columns of values $(1,-1)$ and $(i,-i)$ each distinguish two objects and their ranges are disjoint. Counting and separation alone give no match.

A local substitute could show occurrence of every required comparison vector on the matrix list and prove the equal-degree identities, with twisting, duality and injectivity. It suffices to work on the finite sets in §7. An alternative would be to prove PP1, PP2 and unequal-degree PP3 in the full unbounded setting of [Ueda, Theorem B, p. 7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7). That theorem allows passage to arbitrary finite separable extensions and larger ranks. It gives no permission to omit the top equal-degree identity in the bounded reduction. Neither alternative follows from the tower calculations by varying their height.
