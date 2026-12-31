"""Integrate the arithmetic sign reduction while retaining the earlier global argument."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
def read(p):
    return p.read_text(encoding="utf8")

source=read(root.parent/'workodd'/'Complete.tex')
def change(a,b):
    global source
    if source.count(a)!=1:
        raise ValueError(a)
    source=source.replace(a,b)

title="Four probes and two odd inductions at Swan nine in binary rank eight"
assert source.count(title)==2
source=source.replace(title, "Four probes and eleven line tests at Swan nine in binary rank eight")
change("Over $\\mathbf Q_2$ we reduce the direct calculation to signs and settle them using Henniart's global comparison of induced characters.",r"""Over $\mathbf Q_2$ we prove the quartic correction, handle the wild higher tests, and reduce the direct sign calculation to eleven line tests per octic. Exact sums resolve these tests for $212$ of the $256$ unramified families. Quadratic induction gives six more, leaving at most $114$ comparisons after symmetry. We settle the remaining comparisons using Henniart's global comparison of induced characters.""")
change(r"After assembling the direct comparison, we use the global inputs of",r"""Sections~\ref{sec:oddquartic}--\ref{sec:fixed-local} give the additional arithmetic comparison, including a shift lemma for high twists. The remaining line identities are listed separately from the full proof. We then use the global inputs of""")
change(r"We first refine the direct argument in a quartic case. The subsequent global proof works independently of both that refinement and the square identity.",r"""We first settle the exceptional quartic, then treat higher wild tests and reduce the remaining signs to line tests. The global proof after Section~\ref{sec:fixed-local} is independent of the new reductions and of the preliminary square identity.""")
inserts = ['Quartic','Two','Deep','Four','Shift','Residual','Monomial','Fixed']
extra = '\n'.join(read(root/f'{n}.tex') for n in inserts)
extra = extra.replace('This is the match of the last four digits of a break-four line, not a transfer of that line as a representation below break four.', 'Only the last four digits of the high line are matched. The line itself has break exactly four.')
extra = extra.replace('odd unramified extension: conjugation','odd unramified extension. Indeed conjugation')
extra = extra.replace('itself: a centralizer','itself. A centralizer')
extra = extra.replace('this two-group: take','this two-group. Take')
extra = extra.replace(r'\section{Quartics of nonintegral level above the boundary}',r'\raggedbottom\section{Quartics of nonintegral level above the boundary}')
change(r'\subsection{Scope of the input}',r'''\renewcommand{\theequation}{L\arabic{equation}}
''' + extra + r'''
\section{Closing the comparison by global input}
\subsection{Scope of the input}''')
change(r'The full companion has $402$ public theorems in $29$ modules.',r'''The full companion has $468$ public theorems in $34$ modules. The first $56$ new declarations in \file{Translation}, \file{Breaks} and \file{Shift} cover the character calculation at the quartic boundary, the numerical ramification bounds and the stationary-class estimates. Five further declarations in \file{Monomial} check the phase arithmetic and family counts on the supplied data. Five in \file{Fixed} verify the digit calculation, endpoint inequalities, sign cancellation and updated coverage. These results do not formalize the derivation of the Tate sums or the reduction from actual Weil representations to those algebraic inputs.''')
change(r'It never evaluates $9{,}180$ arithmetic pairs.',r'The argument in Sections~\ref{sec:monomial-local}--\ref{sec:fixed-local} reduces the direct calculation to the list in \file{remaining.csv}. The global comparison settles that list independently.')
source=source.replace(r'\section{Closing the comparison by global input}'+'\n'+r'\subsection{Scope of the input}',r'\section{Passing from the arithmetic reduction to global comparison}')
out=root/'Local.tex'
if '--check' in sys.argv:
    if out.read_bytes()!=source.encode():
        raise ValueError('integrated source mismatch')
    print('PASS the integrated local paper is reproducible.')
else:
    out.write_bytes(source.encode())
