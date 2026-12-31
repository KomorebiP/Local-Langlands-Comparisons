"""Assemble the tower proof from the historical source and two new sections."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
s=(root.parent/'worklocal/Local.tex').read_text(encoding='utf8')

def change(a,b):
    global s
    if s.count(a)!=1:raise ValueError(a)
    s=s.replace(a,b)
old='Four probes and eleven line tests at Swan nine in binary rank eight'
assert s.count(old)==2
s=s.replace(old,'Inducing towers and local factors at Swan nine in binary rank eight')
change('Four probes at Swan nine','Inducing towers at Swan nine')
change(r"Quadratic induction gives six more, leaving at most $114$ comparisons after symmetry. We settle the remaining comparisons using Henniart's global comparison of induced characters. Two odd unramified inductions recover the factors from their $25$th and $49$th powers.",r"""Quadratic induction gives six more. We prove the last $114$ comparisons after symmetry by two inducing towers, using a parity constraint on the last ramification jump and transport over weak fields. This proof uses the equal-characteristic Fourier identities. We give a second proof using Henniart's global comparison of induced characters.""")
change(r"The proof over $\mathbf Q_2$ uses a global theorem from Henniart's proof without assuming the completed rank-eight correspondence.",r"""Our first proof over $\mathbf Q_2$ transfers the arithmetic calculation to equal characteristic. Our second uses a global theorem from Henniart's proof. Neither takes the completed rank-eight correspondence as an input.""")
change(r"""--\ref{sec:fixed-local} give the additional arithmetic comparison, including a shift lemma for high twists. The remaining line identities are listed separately from the full proof. We then use the global inputs of""",r"""--\ref{sec:products} give the additional arithmetic comparison, including a shift lemma for high twists. Theorem~\ref{thm:final-local} completes the first proof. The alternative uses the global inputs of""")
change(r'after Section~\ref{sec:fixed-local}',r'after Section~\ref{sec:products}')
a=s.index(r'\subsection{Why unramified')
b=s.index(r'\subsection{Four line quotients',a)
s=s[:a]+r'''\subsection{A translation obstruction for thirty-two labels}
The remaining $38$ labels split into two cases. For $32$ we have
$A=1+T^2+cT^4$. For the other six, $A=1+cT^4$ and $H(g_1)$ has exponent $4$ or $12$ modulo sixteen. These statements follow by reading the high coefficients and taking powers on $g_1$ in the complement of the two calculations.

\begin{lemma}
None of the first $32$ octics acquires a ramified quadratic self-twist after an unramified extension.
\end{lemma}
\begin{proof}
Such a character would have break one by the slope bound and integrality. Apply the unadjusted transport of Mixed with the enlarged residue field included in the auxiliary constants. This matches the restriction of the octic and the weak characters on the same quotient. As in Section~\ref{sec:translations}, over a finite residue extension $l$ the unit character of the transformed line would then be invariant under $\tau_d$ for some $d\ne0$. The correction in (M2) does not affect the following higher grades. The quotient of the translate of $1+zT^5$ by itself, modulo $T^{10}$, is
\[
          1+zdT^6+zd^2T^7+zd^3T^8.
\]
Its norm has character value $(-1)^{\operatorname{Tr}(zd^2)}$. This sign is nontrivial for some $z\in l$ by nondegeneracy of the trace pairing.
\end{proof}

\noindent\emph{Correction to the preceding draft.}
For the other six the exponent at $g_4$ is four times $4$ or $12$, hence zero modulo sixteen. It is $H(g_2)$ that is negative. The previous obstruction at grade four therefore does not apply. Section~\ref{sec:struct} uses the resulting translations.

'''+s[b:]
a=s.index('This proves existence of the tower for each remaining label.')
b=s.index(r'\section{Passing from the arithmetic',a)
s=s[:a]+'\n'.join((root/(k+'.tex')).read_text(encoding='utf8') for k in ('Structure','Products'))+'\n'+s[b:]
change(r'\section{Passing from the arithmetic reduction to global comparison}',r'\section{A second proof by global comparison}')
change(r'has $468$ public theorems in $34$ modules.',r'has $535$ public theorems in $38$ modules.')
change('These results do not formalize',r'''The $49$ further declarations in \file{Tower}, \file{Parity} and \file{Table} cover the abstract induction and odd descent identities, translation coefficients, the correction at $g_4$, the last-jump parity argument, the numerical alternatives and the target phases on the $114$ supplied rows. The $18$ results in \file{WeakFields} verify the coefficient recursion and its uniqueness, the Artin--Schreier identity and the Frobenius calculations for the weak fields. These results do not formalize''')
change('The global comparison settles that list independently.',r'Sections~\ref{sec:struct} and~\ref{sec:products} settle this list arithmetically. The global proof is independent.')
out=root/'Towers.tex'
if '--check' in sys.argv:
    if out.read_bytes()!=s.encode():raise ValueError("tower source differs")
    print("PASS reproducible integrated AMS source.")
else:out.write_bytes(s.encode())
