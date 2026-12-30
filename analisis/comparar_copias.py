"""Compara la primera copia (transcripcion/imgNN.txt) con la segunda, hecha a ciegas (transcripcion/copia2_ciega_*.txt), número a número.
Uso: python3 -I analisis/comparar_copias.py .   -> resultados/comparar_copias.txt"""
import difflib, re, sys
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from clave import CLAVE
def nums(*fs):
    """Todos los números, con su renglón; de una duda «17?[17|11]» se toma el primero."""
    out = []
    for f in fs:
        k = 0
        for l in (R / "transcripcion" / f).read_text(encoding="utf-8").splitlines():
            if not l.strip() or l[0] == "#": continue
            k += 1; t = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", l); out += [(int(x), k) for x in re.findall(r"\d+", t)]
    return out
S = []
for nom, a, b in (("carta n.º 3 (imagen 14)", ["img14.txt"], ["copia2_ciega_A.txt"]), ("carta del 7 de octubre (imágenes 23 y 24)", ["img23.txt", "img24.txt"], ["copia2_ciega_B.txt"])):
    A, B = nums(*a), nums(*b); x, y = [n for n, _ in A], [n for n, _ in B]; m = difflib.SequenceMatcher(None, x, y, autojunk=False); ig = sum(q.size for q in m.get_matching_blocks())
    S.append(f"## {nom}: primera copia, {len(x)} números; segunda, {len(y)}; iguales, {ig} ({100 * ig / max(len(x), len(y)):.1f} %)")
    for t, i, j, u, v in m.get_opcodes():
        if t != "equal": S.append(f"renglón {A[min(i, len(A) - 1)][1]}: primera {'.'.join(map(str, x[i:j])) or '—'} ({''.join(CLAVE.get(n, '?') for n in x[i:j])}) · segunda {'.'.join(map(str, y[u:v])) or '—'} ({''.join(CLAVE.get(n, '?') for n in y[u:v])})")
(R / "resultados/comparar_copias.txt").write_text("\n".join(S) + "\n", encoding="utf-8"); print("\n".join(S))
