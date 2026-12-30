"""Prueba de la clave con la carta n.º 1 (23 de agosto), que lleva encima de cada número la letra que puso una mano de la época. Uso: python3 -I analisis/probar_clave.py .   -> resultados/prueba_clave.txt"""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from clave import CLAVE
P = [(int(a), b) for l in open(R / "transcripcion/img18_19_con_letras.txt", encoding="utf-8") if l[0] != "#" for a, b in re.findall(r"(\d+)([^\W\d_]|·)", re.sub(r"\([^)]*\)", "", l))]
mal = [(a, b, CLAVE[a]) for a, b in P if b != CLAVE[a]]; ig = len(P) - len(mal)
S = [f"Números copiados con su letra: {len(P)}; valores distintos usados: {len({a for a, _ in P})} de 163", f"La clave da la misma letra: {ig} ({100 * ig / len(P):.1f} %)", "No coinciden (número, letra de la época, letra de la clave): " + "; ".join(f"{a} {b} {c}" for a, b, c in mal), "«·» es una letra que no se ve bien. «b» por «v» es ortografía: «escribiremos»."]
# control negativo: la misma cuenta, corriendo la frase
S.append("Si la frase se corre un puesto: " + ", ".join(f"{d:+d}, {100 * sum(CLAVE.get(a + d) == b for a, b in P) / len(P):.1f} %" for d in (-2, -1, 1, 2)))
(R / "resultados/prueba_clave.txt").write_text("\n".join(S) + "\n", encoding="utf-8"); print("\n".join(S))
