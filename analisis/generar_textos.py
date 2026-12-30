"""Escribe en los README y las lecturas la clave y el texto, entre sus marcas <!-- … -->. Antes comprueba, letra a letra, que la lectura es la de resultados/edicion.txt. Uso: python3 -I analisis/generar_textos.py ."""
import re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from clave import CLAVE; from textos import C
pel = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha() or c in "[]")
ed = dict(re.findall(r"^# (n\.º 3|7 de octubre)\n(.+)$", (R / "resultados/edicion.txt").read_text(encoding="utf-8"), re.M))
for c, L in C.items():
    a = pel(re.sub(r"<\w>|\(\s*7\. 8bre \)", "", ed[c]).replace("⟨", "[").replace("⟩", "]")); b = pel(re.sub(r"\(¿donde\?\)|\(7 8bre\.\)|\*", "", " ".join(x for x, _ in L)))
    n = lambda s: s.replace("ysturiz", "isturiz").replace("ban", "van").replace("dade", "dade"); a, b = n(a), n(b); assert a == b, (c, next((a[i - 15:i + 15], b[i - 15:i + 15]) for i in range(min(len(a), len(b))) if a[i] != b[i])); print("coincide con la edición:", c)
T = {"es": dict(t={"n.º 3": "Carta n.º 3, sin fecha (entre el 28 de agosto y el 11 de septiembre de 1841)", "7 de octubre": "Carta del 7 de octubre de 1841"}, c="| Español | Inglés |"),
     "en": dict(t={"n.º 3": "Letter no. 3, undated (between 28 August and 11 September 1841)", "7 de octubre": "Letter of 7 October 1841"}, c="| Spanish | English |")}
tabla = lambda i: "\n".join(f"**{T[i]['t'][c]}**\n\n{T[i]['c']}\n|:---|:---|\n" + "\n".join(f"| {x} | {y} |" for x, y in L) + "\n" for c, L in C.items())
seguido = lambda i, k: "\n".join(f"### {T[i]['t'][c]}\n\n> " + " ".join(p[k] for p in L) + "\n" for c, L in C.items())
usados = {int(x) for l in (R / "resultados/texto_unico.txt").read_text(encoding="utf-8").splitlines() if l and l[0] != "#" for x in re.findall(r"\d+", re.sub(r"\([^)]*\)", "", l))}
def clave(e):
    g = {}
    for n, l in CLAVE.items(): g.setdefault(l, []).append(f"**{n}**" if n in usados else str(n))
    orden = sorted(g, key=lambda l: (unicodedata.normalize("NFD", l)[0], len(l), l == "ñ")); t = lambda x, y: x if e else y
    return f"| {t('Letra', 'Letter')} | {t('Números', 'Numbers')} |\n|:---:|:---|\n" + "\n".join(f"| **{l}** | {' · '.join(g[l])} |" for l in orden) + "\n\n" + t(f"*En negrita, los {len(usados)} números de 163 que salen en las dos cartas de esta página.*", f"*In bold, the {len(usados)} numbers out of 163 that appear in the two letters on this page.*")
for f, d in {"README.es.md": dict(clave=clave(True), texto=tabla("es")), "README.md": dict(clave=clave(False), texto=tabla("en")), "lectura_brook_1841.md": dict(texto=seguido("es", 0)), "lectura_brook_1841.en.md": dict(texto=seguido("en", 1))}.items():
    p = R / f
    if not p.exists(): print("falta", f); continue
    s = p.read_text(encoding="utf-8")
    for m, x in d.items(): i, j = f"<!-- {m} -->", f"<!-- /{m} -->"; assert s.count(i) == s.count(j) == 1, (f, m); s = s[:s.index(i) + len(i)] + "\n" + x.rstrip() + "\n" + s[s.index(j):]
    p.write_text(s, encoding="utf-8"); print(f, "escrito")
