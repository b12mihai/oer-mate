"""Restore mathematical notation from PDF text extraction as KaTeX/LaTeX for Docusaurus."""

from __future__ import annotations

import re

# PDF extraction often uses these glyphs for math symbols.
_PDF_CHAR_MAP = str.maketrans(
    {
        "\u0010": "-",
        "\u000e": "+",
        "\u000f": "-",
        "": "∈",
        "§": "(",
        "·": "·",
        "¨": "-",
        "©": ")",
        "¹": ")",
        "¸": ",",
        "³": "∫",
        "": "·",
        "®": "",
        "°": "",
        "̄": "",
        "­": "-",
    }
)


def normalize_pdf_chars(text: str) -> str:
    text = text.translate(_PDF_CHAR_MAP)
    text = re.sub(r"\(cid:\d+\)", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    # Limit notation from PDF (avoid replacing Romanian " o ")
    text = re.sub(r"\bx\s+o\s*0\b", r"x \\to 0", text)
    text = re.sub(r"\bo0\b", r"\\to 0", text)
    text = text.replace(" t ", " ≥ ")
    text = text.replace(" !0", " \\neq 0")
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    return text


def _split_math_segments(text: str) -> list[tuple[bool, str]]:
    parts = re.split(r"(\$\$.*?\$\$|\$[^$]+\$)", text, flags=re.S)
    segments: list[tuple[bool, str]] = []
    for part in parts:
        if not part:
            continue
        segments.append((part.startswith("$"), part))
    return segments


def _already_has_math(text: str) -> bool:
    return "$" in text or "\\(" in text


def apply_block_replacements(text: str) -> str:
    blocks = [
        (
            re.compile(
                r"2 Aplicație: deducerea formulei.*?(?:n t 2|n ≥ 2)\s*\.?",
                re.I | re.S,
            ),
            (
                "2 Aplicație: deducerea formulei\n\n"
                "$$\\frac{a^n-b^n}{a-b}=a^{n-1}+a^{n-2}b+\\cdots+b^{n-1},"
                "\\quad n\\in\\mathbb{N},\\ n\\geq 2$$"
            ),
        ),
        (
            re.compile(
                r"3 Se va evidenția interpretarea geometrică a rezolvării sistemelor de ecuații de forma.*?(?:Funcția putere|Sisteme care|Funcția putere)",
                re.I | re.S,
            ),
            (
                "3 Se va evidenția interpretarea geometrică a rezolvării sistemelor de ecuații de forma\n\n"
                "$$\\begin{cases} a_1 x + b_1 y + c_1 = 0 \\\\ y = a_2 x^2 + b_2 x + c_2 \\end{cases}$$\n\n"
            ),
        ),
        (
            re.compile(
                r"2 Se vor deduce formulele de tipul.*?(?:3 Se vor deduce|4 Se vor studia)",
                re.I | re.S,
            ),
            (
                "2 Se vor deduce formulele de tipul\n\n"
                "$$\\sin\\left(\\frac{\\pi}{2}-x\\right)=\\cos x,\\quad "
                "\\cos\\left(\\frac{\\pi}{2}-x\\right)=\\sin x,\\quad "
                "\\sin 2x=2\\sin x\\cos x,\\quad "
                "\\cos 2x=\\cos^2 x-\\sin^2 x=1-2\\sin^2 x=2\\cos^2 x-1,\\quad "
                "\\tg 2x=\\frac{2\\tg x}{1-\\tg^2 x},\\quad "
                "\\cos^2 x=\\frac{1}{1+\\tg^2 x},\\quad "
                "\\sin^2 x=\\frac{\\tg^2 x}{1+\\tg^2 x}$$\n\n"
            ),
        ),
        (
            re.compile(
                r"3 Se vor deduce formulele de forma sin\(.*?(?:4 Se vor studia)",
                re.I | re.S,
            ),
            (
                "3 Se vor deduce formulele de forma "
                "$\\sin(a\\pm b)$, $\\cos(a\\pm b)$, $\\tg(a\\pm b)$ și formulele rezultate din acestea "
                "(de exemplu, $\\sin 2x$, $\\cos 2x$, $\\tg 2x$, $\\sin\\frac{x}{2}$, $\\cos\\frac{x}{2}$)\n\n"
            ),
        ),
        (
            re.compile(
                r"4 Se vor studia următoarele tipuri de ecuații trigonometrice:.*?(?:Pentru reprezentarea|Geometrie|IX\.5)",
                re.I | re.S,
            ),
            (
                "4 Se vor studia următoarele tipuri de ecuații trigonometrice:\n"
                "$\\sin x=a$, $\\cos x=a$ ($a\\in[-1,1]$); $\\tg x=a$, $\\ctg x=a$ ($a\\in\\mathbb{R}$); "
                "$\\sin f(x)=\\sin g(x)$, $\\cos f(x)=\\cos g(x)$, $\\tg f(x)=\\tg g(x)$, "
                "$\\ctg f(x)=\\ctg g(x)$; $a\\sin x+b\\cos x=c$, unde $a,b,c$ sunt numere reale nenule, "
                "și ecuații reductibile la acestea.\n\n"
            ),
        ),
        (
            re.compile(
                r"- Formula de integrare prin părți.*?(?:- Primitivele funcțiilor raționale|XII\.6\.)",
                re.I | re.S,
            ),
            (
                "- Formula de integrare prin părți: "
                "$\\int f(x)\\,g'(x)\\,dx = f(x)g(x) - \\int f'(x)g(x)\\,dx$\n"
                "- Formula $\\int f(u(x))\\cdot u'(x)\\,dx = F(u(x)) + C$\n"
            ),
        ),
        (
            re.compile(
                r"fundamentale:.*?(?:Continuitatea unei funcții într-un punct:.*?fără demonstrație)",
                re.I | re.S,
            ),
            (
                "Limite fundamentale:\n\n"
                "$$\\lim_{x\\to 0}\\frac{\\sin x}{x}=1,\\quad "
                "\\lim_{x\\to 0}\\frac{\\ln(1+x)}{x}=1,\\quad "
                "\\lim_{x\\to 0}(1+x)^x=e,\\quad "
                "\\lim_{x\\to 0}\\frac{a^x-1}{x}=\\ln a\\ (a>0,\\ a\\neq 1),\\quad "
                "\\lim_{x\\to 0}\\frac{e^x-1}{x}=1,\\quad "
                "\\lim_{x\\to\\infty}\\left(1+\\frac{r}{x}\\right)^x=e^r\\ (r\\in\\mathbb{R})$$\n\n"
                "- Continuitatea unei funcții într-un punct: criteriul cu șiruri, continuitate laterală, "
                "puncte de discontinuitate; continuitatea unei funcții pe o mulțime; operații cu funcții continue\n"
                "- Proprietatea valorilor intermediare; semnul unei funcții continue pe un interval de "
                "numere reale, studiul existenței soluțiilor unor ecuații în $\\mathbb{R}$. "
                "Continuitatea inversei unei funcții bijective și continue (fără demonstrație)\n"
            ),
        ),
        (
            re.compile(
                r"x Continuitatea unei funcții într-un punct:.*?(?:Notă|XI\.6\.)",
                re.I | re.S,
            ),
            (
                "- Continuitatea unei funcții într-un punct: criteriul cu șiruri, continuitate laterală, "
                "puncte de discontinuitate; continuitatea unei funcții pe o mulțime; operații cu funcții continue\n"
                "- Proprietatea valorilor intermediare; semnul unei funcții continue pe un interval de "
                "numere reale, studiul existenței soluțiilor unor ecuații în $\\mathbb{R}$. "
                "Continuitatea inversei unei funcții bijective și continue (fără demonstrație)\n"
            ),
        ),
    ]
    for pattern, replacement in blocks:
        text = pattern.sub(lambda _m, rep=replacement: rep, text)
    return text


def apply_inline_replacements(text: str) -> str:
    segments = _split_math_segments(text)
    out: list[str] = []
    for is_math, part in segments:
        if is_math:
            out.append(part)
        else:
            out.append(_apply_inline_rules_plain(part))
    text = "".join(out)
    text = re.sub(r"  +", " ", text)
    return text


def _apply_inline_rules_plain(text: str) -> str:
    rules: list[tuple[str, str]] = [
        # Sets
        (r"\blui\s*,\s*intersecția", r"lui $\mathbb{R}$, intersecția"),
        (r"submulțimi ale lui\s*,", r"submulțimi ale lui $\mathbb{R}$,"),
        (r"submulțimi ale lui\s+(?=, intersecția)", r"submulțimi ale lui $\mathbb{R}$ "),
        (r"definite pe submulțimi ale lui\s+(?=,)", r"definite pe submulțimi ale lui $\mathbb{R}$"),
        (r"^- , intersecția", r"- $\mathbb{R}$, intersecția"),
        (r"mulțimea\s*,\s*sau pe", r"mulțimea $\mathbb{R}$, sau pe"),
        (r"studiate pe mulțimea\s+sau pe", r"studiate pe mulțimea $\mathbb{R}$, sau pe"),
        (r"coeficienți în\s*, respectiv în\s*,", r"coeficienți în $\mathbb{Q}$, respectiv în $\mathbb{Z}$,"),
        (r"coeficienți în\s*, respectiv în\s*Ecuații", r"coeficienți în $\mathbb{Q}$, respectiv în $\mathbb{Z}$. Ecuații"),
        (r"\bz a \+ bi\b", r"$z=a+bi$"),
        (r"mulțimea\s*,\s*intervale", r"mulțimea $\mathbb{R}$, intervale"),
        (r"ecuații în\s*\.(?!\$)", r"ecuații în $\mathbb{R}$."),
        (r"ecuații în\s*,", r"ecuații în $\mathbb{R}$,"),
        (r"coeficienți în\s*, respectiv în\s*\.", r"coeficienți în $\mathbb{Q}$, respectiv în $\mathbb{Z}$."),
        (r"pe mulțimea\s*,\s*intervale", r"pe mulțimea $\mathbb{R}$, intervale"),
        (r"pe mulțimea\s*,\s*sau", r"pe mulțimea $\mathbb{R}$, sau"),
        (r"pe \(cid:2\)", r"pe $\mathbb{Z}_n$"),
        (r"pe '\.", r"pe $\mathbb{Z}$."),
        (r"dedusă din cea de pe '\.", r"dedusă din cea de pe $\mathbb{Z}$."),
        # Functions and equations
        (r"\bf\s*\(\s*x\s*\)\s*=\s*m\b", r"$f(x)=m$"),
        (r"\bf\s*\(\s*x\s*\)\s*=\s*g\s*\(\s*x\s*\)", r"$f(x)=g(x)$"),
        (r"de forma f \( x \) m și f \( x\) g \( x\)", r"de forma $f(x)=m$ și $f(x)=g(x)$"),
        (r"de forma x m sau de forma y m,", r"de forma $x=m$ sau de forma $y=m$,"),
        (r"\bx m\b", r"$x=m$"),
        (r"\by m\b", r"$y=m$"),
        (r"ecuațiilor f\(x\)=m și f\(x\)=g\(x\)", r"ecuațiilor $f(x)=m$ și $f(x)=g(x)$"),
        (r"ecuațiilor f \( x \) m și f \( x\) g \( x\)", r"ecuațiilor $f(x)=m$ și $f(x)=g(x)$"),
        # Complex numbers
        (r"z a \+ bi , unde a, b ∈", r"$z=a+bi$, unde $a,b\in$"),
        (r"z a \+ bi , unde a, b ∈ și i 2 -1", r"$z=a+bi$, unde $a,b\in\mathbb{R}$ și $i^2=-1$"),
        (r"i 2 -1", r"$i^2=-1$"),
        (r"împărțirea cu X - a", r"împărțirea cu $X-a$"),
        # Combinatorics / arithmetic
        (r"pentru n ≥ 3", r"pentru $n\geq 3$"),
        (r"pentru n t 3", r"pentru $n\geq 3$"),
        (r", n ∈ , n ≥ 2", r", $n\in\mathbb{N}$, $n\geq 2$"),
        (r"n ∈ \*", r"$n\in\mathbb{N}^*$"),
        (r"(?<!\$)m ∈(?!\w)", r"$m\in\mathbb{R}$"),
        (r"a, b ∈", r"$a,b\in\mathbb{R}$"),
        (r"a≠0", r"$a\neq 0$"),
        (r"a!0", r"$a\neq 0$"),
        (r"a ∈ \[-1,1\]", r"$a\in[-1,1]$"),
        (r"(?<!\$)a ∈(?!\w)", r"$a\in\mathbb{R}$"),
        # Intervals / trig
        (r"intervalul \[0,2\\pi\)", r"intervalul $[0,2\pi)$"),
        (r"intervalul >0, 2S @", r"intervalul $[0,2\pi)$"),
        (r"intervalul >0, 2P @", r"intervalul $[0,2\pi)$"),
        (r"intervalul \(0, 2\\pi\)", r"intervalul $[0,2\pi)$"),
        (r"\[0,2\\pi\)", r"$[0,2\pi)$"),
        # Matrices
        (r"Determinant de ordin n , n ∈ \*", r"Determinant de ordin $n$, $n\in\mathbb{N}^*$"),
        (r"matrice pătratice din\s*, cu n ∈", r"matrice pătratice din $\mathcal{M}_n(\mathbb{C})$, cu $n\in$"),
        (r"Mulțimea n a claselor", r"Mulțimea $\mathbb{Z}_n$ a claselor"),
        (r"operațiile de adunare și înmulțire pe n", r"operațiile de adunare și înmulțire pe $\mathbb{Z}_n$"),
        (r"grupul aditiv n", r"grupul aditiv $(\mathbb{Z}_n,+)$"),
        (r"grupul multiplicativ\s*n", r"grupul multiplicativ $(\mathbb{Z}_n^*,\cdot)$"),
        (r"grupul multiplicativ p", r"grupul multiplicativ $(\mathbb{Z}_p^*,\cdot)$"),
        # Limits (inline fragments)
        (r"lim 1 \+ x x", r"$\lim_{x\to 0}(1+x)^x$"),
        (r"lim ax -1", r"$\lim_{x\to 0}\frac{a^x-1}{x}$"),
        (r"ln a ,", r"$\ln a$,"),
        # Misc
        (r"sin\( a r b \)", r"$\sin(a\pm b)$"),
        (r"cos\( a r b\)", r"$\cos(a\pm b)$"),
        (r"tg\( a r b\)", r"$\tg(a\pm b)$"),
        (r"matrice pătratice din n, cu n ∈,", r"matrice pătratice din $\mathcal{M}_n(\mathbb{C})$, cu $n\in\mathbb{N}^*$, "),
        (r"La n se va studia", r"La $\mathbb{Z}_n$ se va studia"),
        (r"pe \\to mulțime", r"pe o mulțime"),
        (r"ca \\to funcție", r"ca o funcție"),
        (r"descrie \\to funcție", r"descrie o funcție"),
        (r"dintr-o ecuație de gradul întâi și \\to ecuație", r"dintr-o ecuație de gradul întâi și o ecuație"),
        (r"pe \\to submulțime", r"pe o submulțime"),
        (r"Formula Leibniz Newton", r"formula Leibniz–Newton"),
        (r"Leibniz - Newton", r"Leibniz–Newton"),
        (r"nd4\.", r"$n\leq 4$."),
    ]

    for pattern, repl in rules:
        text = re.sub(pattern, lambda _m, r=repl: r, text, flags=re.I)
    return text


def restore_katex(text: str, *, use_blocks: bool = True) -> str:
    if not text or not text.strip():
        return text
    text = normalize_pdf_chars(text)
    if use_blocks:
        text = apply_block_replacements(text)
    text = apply_inline_replacements(text)
    text = re.sub(r"\)\s*lim\s*\\to\s*0\s*1,\s*lim\s*$", "", text)
    return text.strip()
