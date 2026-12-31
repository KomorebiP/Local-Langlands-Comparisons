# A finite table with a fixed Swan bound

Research note · 30 December 2026

The search in [Reconstruction, §3](../companion/supplement/Reconstruction.md) stops when all candidates separate. Here I give a bound on the entire recursive set of possible tests, **in advance**. I also isolate a finite comparison statement which suffices in place of a compatible family of prime-power bijections. This version uses Ueda's separate half-rank theorem. It is useful to distinguish the proof that finite tables exist from the computation of their entries.

## 1. The table

Fix $F,t,\psi$ and the exact conventions of [Local computation](../companion/supplement/Local-computation.md). For an integer rank $d$ normalize the center or determinant to have value $1$ on $t$. All such irreducible Weil entries have finite image. For $d>1$ put $w=a-d$, the Swan conductor. For characters use $w=\max(0,a-1)$, so the trivial and tame characters are included at $w=0$. Use analogous standard conductors on the matrix side.

For integers $N\ge1,W\ge0$, on both sides take all normalized classes of rank $d\le N$ and $w\le W$. They are finite, by §§2 and 4 of the computation appendix. Split the lists by rank, exact $w$ and determinant or central character. On every ordered pair of ranks $d,r$ with $2r\le d$, record the same-side gamma factor as a rational function of $q^{-s}$ for the fixed $\psi$ of conductor ideal $O_F$. These are monomials, so the exponent and the value at $1/2$ suffice. No equal degrees occur.

Let $C_F(N,W)$ say that these two finite tables admit a bijection of their entries respecting the blocks and all the recorded values. One can test this by finite search over permutations, with rank-one entries fixed by the character labels. More efficiently, when possible, identify lower ranks first and use vectors of values. A literal finite test for this statement uses neither global objects nor knowledge of a local matching.

## 2. Why the tables exist with the global input

For this **one** table take a single Galois extension containing the splitting fields of all its normalized Weil entries. The finite simultaneous comparison (F) in [Reconstruction, §§2, 8–9](../companion/supplement/Reconstruction.md) supplies an injection preserving the blocks and every recorded value. No compatibility as $N$ or $W$ varies is used.

For completeness, total cardinalities agree in each rank and Swan conductor even before imposing a particular central character. By [Henniart's numerical theorem, 1.2](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3) there is a conductor-preserving unramified-twist-equivariant bijection in that rank. It identifies orbits with the same stabilizer. In an orbit of rank $d$ and stabilizer size $e$, exactly $d/e$ distinct classes have normalized determinant or center. In fact the possible twisting scalars satisfy one equation of degree $d$ in $\mathbf C^\times$, and twists equal as classes precisely modulo that stabilizer. Hence the counts agree after normalization. Rank one also follows from class field theory. Our block-preserving injection between the two finite lists is consequently onto, including within every block. This proves $C_F(N,W)$.

The argument needs only a simultaneous **injection** for these bounded lists with these comparisons. The full conclusion of (F) is stronger. There is still a large global input in obtaining even this injection by this method.

## 3. What the finite statements imply on their own

Assume $C_F(N,W)$ for all $N,W$, with **no** coherence assumption. I give a second route to the full correspondence under this premise.

For a fixed $N$ the finite sets of solutions at successive $W$ form a finitely branching tree under restriction. A solution restricts to a bijection because exact blocks are preserved. Adjoin a root and use the infinite path lemma. This gives a solution through all Swan conductors up to rank $N$. Equivalently, one can use the diagonal tables $C_F(j,j)$ to get all ranks at once. The infinite path argument proves existence. Section 4 removes the need to find the path algorithmically.

On normalized entries the resulting bijections commute with the remaining unramified twists. Indeed if $z^d=1$, then $R\nu_z$ stays normalized and has the same determinant as $R$, where $\nu_z(t)=z$. Its assigned matrix class and $A(R)\nu_z$ have the same factors against the normalized lower entries by rescaling the variable. Every lower supercuspidal is an unramified twist of such an entry since the lower normalized maps are onto. Thus the two classes agree by [Jacquet–Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656#page=2) and multiplicativity. Rank one is immediate. This permits extension to all unramified twists without ambiguity. The inverse has the same equivariance, so these are bijections and they preserve all half-rank gamma factors by rescaling.

For the diagonal construction, [Ueda, *Half-rank twists*, Theorems 1.1 and 7.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/Half_rank.pdf#page=2) now supplies twists, duals, all pair factors and the full Weil–Deligne extension. It requires bijections in **all ranks**, with the center condition and all comparisons in the stated half-rank range. I use it only after obtaining those hypotheses. The proof of uniqueness by induction on rank also gives transport by field isomorphisms when this argument is run over all fields, by the determinant formula for a change of additive character. At a fixed finite $N$ the half-rank separation argument below already works. I do not apply the all-ranks theorem at a truncated $N$.

## 4. Explicit finite bound and uniqueness of every finite table

Assume just the existence of the half-rank bijections through rank $N$ for all Swan conductors, as above. Let $R,R'$ be two distinct normalized Weil entries of the same rank $d>1$, determinant and Swan conductor $w$. Put $b=w/d$. For an irreducible $S$ of rank $r\le d/2$ write $u=\operatorname{Sw}(S)/r$.

If $u>2b$, then
$$
\gamma(s,R\otimes S,\psi)=\gamma(s,R'\otimes S,\psi).
$$
Indeed, take $V=S$ and the dimension-zero virtual representation $D=R-R'$ in [Deligne–Henniart, §§0.6, 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22). The former has no tame constituent, its smallest break is $u$, and the largest break of the latter is at most $b<u/2$. The determinant of $D$ is trivial. Their theorem gives epsilon ratio one at the central point. The two tensor products have the same single break $u$ because the higher ramification groups near $u$ act trivially on $R,R'$ and have no invariants on $S$ below that break. Their conductors coincide, so the epsilon identity holds as a function. The Euler factors are trivial by unequal ranks. The same calculation covers $b=0$ and $u>0$. It makes **no** claim at equality $u=2b$.

But $A(R)$ and $A(R')$ are distinct supercuspidals with the same center. Local converse gives a distinguishing supercuspidal test up to half rank. Normalize that test by an unramified twist, use surjectivity in its rank and transfer its factors by the half-rank identity. The preceding paragraph forces a distinguishing $S$ with
$$
1\le r\le\lfloor d/2\rfloor,\qquad
\operatorname{Sw}(S)\le \left\lfloor {2r w\over d}\right\rfloor\le w.
$$
The same bound separates any two matrix entries in a block by using their inverse images. No individual irreducible Weil or supercuspidal test above this depth, within these ranks, can help to separate this block.

Start at rank one and match each higher row against the vectors of just these lower tests. They have already been matched, since their rank is smaller and their Swan conductor never increases. Thus a solution for the single finite table is unique. It is the restriction of the all-depth solution and can be found without a search through larger tables. This proof uses existence over all depths to prove uniqueness at finite depth. Existence of an isolated finite table alone would not justify that inference.

Along a branch the rank at least halves at every step. A starting rank $n>1$ and standard conductor $c$ therefore require only the rectangle
$$
\boxed{1\le d\le n,\qquad 0\le w\le c-n.}
$$
There are at most $\lfloor\log_2 n\rfloor$ successive test steps. For a block of $M>0$ candidates one may retain at most $M-1$ distinguishing tests as in Reconstruction §3. The rectangle can be enormous. The computation of Whittaker functions and the search for nonzero integrals still use terminating searches with no resource estimate.

## 5. Consequences for Paper XI

For the rank-eight tower with $(h_1,h_2,h_3)=(1,3,5)$ the standard conductor is $68$, hence $w=60$. Before using the simple character, the four possible test ranks have Swan ceilings $15,30,45,60$. Once the full simple character and center have been fixed, [the tower calculation](../companion/supplement/Tower.md) gives one discriminating rank-four test of Swan $30$ with **pair** conductor $173$. These three numbers concern different objects. For a rank-eight Swan-one input the four ceilings are $0,0,0,1$.

A purely local proof of $C_F(N,W)$ for every rectangle would now suffice. This formulation requires neither a choice of compatible maps between rectangles nor equal-rank comparisons. Unlike Theorem A it tests all ranks, including the composite degrees between the powers. The proof of §2 supplies the finite statements by global means. No general proof of their existence solely by local enumeration is asserted here.
