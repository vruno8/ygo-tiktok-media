"""Rotación aleatoria de la música, sin repetir hasta haber usado las 40 canciones.

Uso:
  python3 elegir_pista.py <n_laminas>            → elige al azar una canción no usada en esta vuelta y la deja reservada
                                                   en musica/rotacion.json ("proxima"). Imprime su id (p01…p40).
  python3 elegir_pista.py --confirmar "<post>"   → tras PUBLICAR: pasa la reservada a "usadas" y al historial.
  python3 elegir_pista.py --estado               → muestra cuántas quedan en la vuelta actual.

Reglas (acordadas con Bruno el 3/12/2026):
- Al azar entre las canciones que aún no se usaron en la vuelta actual.
- Solo canciones que duran al menos lo que el video (10 s por lámina), para no repetir en bucle.
- Al usar las 40 empieza una vuelta nueva; la primera de la vuelta nueva nunca es la última usada.
- Si un video no se publica, la reservada se mantiene y se usa en el siguiente.
"""
import sys, json, random, pathlib, datetime

MUS = pathlib.Path(__file__).parent.resolve() / "musica"
CAT = {p["id"]: p for p in json.load(open(MUS / "catalogo.json", encoding="utf-8"))}
ROT = MUS / "rotacion.json"

def cargar():
    if ROT.exists():
        r = json.load(open(ROT, encoding="utf-8"))
        if "usadas" in r:
            return r
    return {"vuelta": 1, "usadas": [], "proxima": None, "historial": []}

def guardar(r):
    json.dump(r, open(ROT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def nombre(pid):
    return f'{CAT[pid]["artista"]} - {CAT[pid]["titulo"]}'

def elegir(n_laminas):
    r = cargar(); total = 10 * n_laminas
    if r["proxima"] and CAT[r["proxima"]]["duracion_util"] >= total + 1:
        return r, r["proxima"]
    def candidatas(usadas):
        return [k for k, p in CAT.items() if k not in usadas and p["duracion_util"] >= total + 1]
    libres = candidatas(r["usadas"])
    if not libres:  # vuelta completa: empieza otra
        ultima = r["historial"][-1]["pista"] if r["historial"] else None
        r["vuelta"] += 1; r["usadas"] = []
        libres = [k for k in candidatas([]) if k != ultima] or candidatas([])
    r["proxima"] = random.SystemRandom().choice(libres)
    guardar(r)
    return r, r["proxima"]

if __name__ == "__main__":
    if sys.argv[1] == "--estado":
        r = cargar()
        print(f'vuelta {r["vuelta"]} · usadas {len(r["usadas"])} de {len(CAT)} · reservada: '
              f'{r["proxima"] and r["proxima"] + " (" + nombre(r["proxima"]) + ")"}')
    elif sys.argv[1] == "--confirmar":
        r = cargar(); pid = r["proxima"]
        if not pid:
            sys.exit("no hay pista reservada")
        r["usadas"].append(pid); r["proxima"] = None
        r["historial"].append({"fecha": datetime.date.today().isoformat(), "post": sys.argv[2], "pista": pid,
                               "nombre": nombre(pid), "vuelta": r["vuelta"]})
        guardar(r); print(f"confirmada {pid} ({nombre(pid)})")
    else:
        r, pid = elegir(int(sys.argv[1]))
        print(pid, "·", nombre(pid), f'· {CAT[pid]["duracion_util"]:.0f} s')
