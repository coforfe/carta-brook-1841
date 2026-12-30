"""Edición de las dos cartas sin traducción de la época: texto de números decidido con las dos copias, lectura palabra a palabra y cuenta.
Uso: python3 -I analisis/edicion.py .   -> resultados/texto_unico.txt, edicion.txt y cuentas.json
LECTURA: una entrada por palabra en números, en orden. [x]: letra nuestra, el número da otra o falta. <x>: número de sobra. ⟨x⟩: número borroso que las dos copias leen distinto."""
import json, re, sys
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from clave import CLAVE
CARTAS = {"n.º 3": ["img14.txt"], "7 de octubre": ["img23.txt", "img24.txt"]}
# Cambios sobre la primera copia, vistos otra vez en el visor: (carta, renglón, antes, después, motivo)
CAMBIOS = [("n.º 3", 1, "110.50.89", "110.50.8.9", "hay un punto entre el 8 y el 9: «navarra»; la segunda copia lo leyó bien")]
SIGUE = {"n.º 3": [1, 2, 5, 7, 8, 12, 15, 16, 17], "7 de octubre": [5, 8, 11, 14, 21, 24]}      # renglones que acaban a media palabra
LECTURA = {
"n.º 3": """esto va veras navarra las provincias andalucia todo listo galicia adelanta tambien cada dia ganamos mas terreno distancias estrechando tanto podra detenerse rompimiento con ansia llegada durana habran enviado dinero
pedido tomado disposicion armas frontera navarra provincias necesitan sabemos pavia ha retrasado lo de cataluña aunque hay elementos no estan orga[n]izados leon vento ysturiz todos estamos de ac<c>uerdo todo venga dinero obraremos
no he r[e]cib[i]do ninguna carta""",
"7 de octubre": """la no conformidad entre los generales sobre el momento en que convenia obrar aqui ha hecho que se haya frustrado el golpe hasta ahora leon pezuela azpiroz querian obrar simultaneamente con las provincias concha y los demas
querian obrar luego que se conociese el movimiento de otras partes todos los generales estan ocultos pero en comunicacion entre si y con|nosotr[o]s trab[a]jamos por dar el golpe y se|hara tan pronto como podamos herrera y yo seguimos
en nuestras casas aunqu⟨e⟩ amenazados no desmaye[n] ustedes nosotros cada dia mas firmes broo(k) estan ya de acuerdo los generales y va a romperse"""}


def texto(c):
    """El texto único: renglones con los cambios y «_» donde la palabra sigue."""
    L = [l.rstrip() for f in CARTAS[c] for l in (R / "transcripcion" / f).read_text(encoding="utf-8").splitlines() if l.strip() and l[0] != "#"]
    for cc, n, a, b, _ in CAMBIOS:
        if cc == c: assert L[n - 1].count(a) == 1, (c, n, a); L[n - 1] = L[n - 1].replace(a, b)
    return [l.rstrip(" .") + "_" if i + 1 in SIGUE[c] else l for i, l in enumerate(L)]


def palabras(L):
    """Las palabras en números y lo que va en claro, en orden."""
    t = re.sub(r"_\s*", ".", " | ".join(L).replace("_ | ", "_")); return [x for x in re.findall(r"\([^)]*\)|\d+(?:\.\d+)*", t)]


def main():
    ed, tu, res = [], [], {}
    for c in CARTAS:
        L = texto(c); tu += [f"# {c}"] + L + [""]; W = palabras(L); lec = LECTURA[c].split(); k = 0; sal = []; r = dict(numeros=0, palabras=0, limpias=0, letras=0, letras_limpias=0, letras_dadas_por_la_clave=0); malas = []
        for w in W:
            if w[0] == "(":
                if w == "(k.)": continue
                sal.append(w); continue
            p = lec[k]; k += 1; ns = [int(x) for x in w.split(".")]; r["numeros"] += len(ns); it = iter(ns); ok = 0
            for m in re.finditer(r"\[(\w)\]|<(\w)>|⟨(\w)⟩|\((\w)\)|(rr|ch|\w)|\|", p):
                if m[4] or m[0] == "|": continue                                      # letra en claro o separación nuestra
                if m[1]: r["letras"] += 1; falta = {("n.º 3", "orga[n]izados"), ("7 de octubre", "con|nosotr[o]s")}; _ = None if (c, p) in falta else next(it); continue
                n = next(it); v = CLAVE[n]
                if m[2]: assert v == m[2], (p, n, v); continue
                assert v == (m[3] or m[5]) or {v, m[5]} == {"b", "v"}, (c, p, n, v, m[0]); r["letras"] += len(v)
                if m[5]: ok += len(v)
            assert next(it, None) is None, (c, p, ns)
            r["letras_dadas_por_la_clave"] += ok
            for q in p.split("|"):                                                    # dos palabras que el original escribe juntas
                r["palabras"] += 1
                if re.search(r"[\[<⟨]", q): malas.append(q)
                else: r["limpias"] += 1; r["letras_limpias"] += len(re.sub(r"\(\w\)", "", q))
            sal.append(p.replace("|", " "))
        assert k == len(lec), (c, k, len(lec)); r["por_ciento_letras_en_palabras_limpias"] = round(100 * r["letras_limpias"] / r["letras"], 1); r["por_ciento_palabras_limpias"] = round(100 * r["limpias"] / r["palabras"], 1)
        r["palabras_no_limpias"] = malas; res[c] = r; ed += [f"# {c}", " ".join(sal), ""]
    res["las dos"] = {k: sum(res[c][k] for c in CARTAS) for k in ("numeros", "palabras", "limpias", "letras", "letras_limpias", "letras_dadas_por_la_clave")}; q = res["las dos"]
    q["por_ciento_letras_en_palabras_limpias"] = round(100 * q["letras_limpias"] / q["letras"], 1); q["por_ciento_palabras_limpias"] = round(100 * q["limpias"] / q["palabras"], 1)
    (R / "resultados/texto_unico.txt").write_text("# Números de las dos cartas, decididos con las dos copias. «_»: la palabra sigue en el renglón siguiente. ( ): en claro.\n" + "\n".join(tu) + "\n# Cambios sobre la primera copia\n" + "\n".join(f"# {c}, renglón {n}: {a} -> {b}. {m}" for c, n, a, b, m in CAMBIOS) + "\n", encoding="utf-8")
    (R / "resultados/edicion.txt").write_text("# Lectura palabra a palabra (analisis/edicion.py). ( ): en claro en el original. [ ]: letra nuestra. < >: número de sobra. ⟨ ⟩: número borroso.\n" + "\n".join(ed), encoding="utf-8")
    (R / "resultados/cuentas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("\n".join(ed)); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__": main()
