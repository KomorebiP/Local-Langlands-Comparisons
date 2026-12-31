"""Generate the proof sections for the AMS paper from the five companion notes."""
from pathlib import Path
import re
base=Path(__file__).resolve().parent
parts={"Arithmetic":"Fourier transformation in equal characteristic",
       "Split":"The minimal type and its lower tests",
       "Higher":"Higher tests and the quartic correction",
       "Mixed":"Mixed characteristic and the common quotient",
       "Signs":"Sign comparisons over the 2-adic numbers"}
def link(m):
    text,url=m.groups()
    if url.startswith("https:"):
        return r"\href{"+url+"}{"+text+"}"
    if url[:-3] in parts:
        return r"\hyperref[part"+url[:-3]+"]{"+text+"}"
    return text.replace("_",r"\_")
def prose(s):
    s=s.replace("§",r"\S").replace("–","--")
    s=re.sub(r"\*\*(.*?)\*\*",r"\\emph{\1}",s)
    s=re.sub(r"\*(.*?)\*",r"\\emph{\1}",s)
    return s.replace("§",r"\S")
def process(k):
    t=(base/(k+".md")).read_text(encoding="utf-8")
    t=re.sub(r"The copy used has SHA-256 [0-9a-f]{64}\.","The accompanying Split note records the checksum of the version used.",t)
    t=t[t.index("\n"):].strip()
    t=re.sub(r"\[([^\]\n]+)\]\(([^)]+)\)",link,t)
    t=t.replace("Č",r"\v{C}").replace("č",r"\v{c}")
    t=re.sub(r"^## \d+\. (.*)$",lambda m:"\n\\subsection{"+m[1]+"}",t,flags=re.M)
    t=re.sub(r"^### (.*)$",lambda m:"\n\\subsubsection{"+m[1]+"}",t,flags=re.M)
    t=re.sub(r"^(\* .*?\n)(?=\n|\Z)",lambda m:r"\begin{itemize}"+"\n"+re.sub(r"^\* ",r"\\item ",m[1],flags=re.M)+r"\end{itemize}"+"\n",t,flags=re.M|re.S)
    t=re.sub(r"\$\$(.*?)\$\$",lambda m:"\\begin{equation*}"+m[1]+"\\end{equation*}",t,flags=re.S)
    toks=re.split(r"(\$[^$]*?\$|\\begin\{equation\*\}.*?\\end\{equation\*\})",t,flags=re.S)
    t="".join(prose(x) if i%2==0 else x for i,x in enumerate(toks))
    return "\\section{"+k+". "+parts[k]+"}\\label{part"+k+"}\n"+t+"\n"
(base/"Proofs.tex").write_text("\n".join(map(process,parts)),encoding="utf8",newline="\n")
