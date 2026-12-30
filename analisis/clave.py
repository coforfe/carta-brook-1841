"""La clave del expediente: una frase con las letras numeradas. La «ch», la «rr» y la «ñ» son una sola casilla.
1 a 141: la tabla de la imagen 6 de PARES 1352533, número a número. 142 a 163: el final de la misma frase, «por el tío vivo y Zaraicejo», que está en la carta de la imagen 5, sin numerar; el número es la cuenta que sigue.
Uso: python3 -I analisis/clave.py . 14 23 24   (lee transcripcion/imgNN.txt y pone cada letra)"""
import re, sys
F1 = "l a s m a m a rr a ch a d a s y b e s t i a l i d a d e s d e l z a f i o d e t u c u ñ a d o m e h a n".split()   # 1-51
F2 = list("puestoalbordedelprecipicioysinomesacasdeesteapuronoseloquevaaserdelalmademiabuelagobernada")                  # 52-141
F3 = list("poreltiovivoyzaraicejo")                                                                                       # 142-163
assert (len(F1), len(F2), len(F3)) == (51, 90, 22)
CLAVE = {i + 1: c for i, c in enumerate(F1 + F2 + F3)}


def lee(t):
    """Un renglón: los números, por su letra; lo que va en claro queda entre paréntesis, sin tocar."""
    return re.sub(r"\([^)]*\)|\d+(?:\.\d+)*\.?", lambda m: m[0] if m[0][0] == "(" else "".join(CLAVE.get(int(x), f"<{x}>") for x in m[0].strip(".").split(".")), t)


if __name__ == "__main__":
    for n in sys.argv[2:]:
        print("== imagen", n)
        for l in open(f"{sys.argv[1]}/transcripcion/img{n}.txt", encoding="utf-8"):
            if l[0] != "#": print(lee(l.rstrip()))
