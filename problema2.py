import heapq

class Nodo:
    def __init__(self, simbolo, frecuencia):
        self.simbolo    = simbolo
        self.frecuencia = frecuencia
        self.izquierda  = None
        self.derecha    = None

    # heapq necesita comparar nodos → comparamos por frecuencia
    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia

class ArbolHuffman:
    def __init__(self):
        self.raiz   = None
        self.codigos = {}   # {"ERROR": "00", "INFO": "10", ...}

    # PASO 1 — Construir el árbol desde un dict {simbolo: frecuencia}
    def construir(self, frecuencias: dict):
        # 1a. Crear un nodo hoja por cada símbolo y meterlos en min-heap
        heap = [Nodo(simbolo, freq) for simbolo, freq in frecuencias.items()]
        heapq.heapify(heap)

        print("PASO 1: Nodos iniciales (min-heap por frecuencia)")
        for n in sorted(heap, key=lambda x: x.frecuencia):
            print(f"  {n.simbolo:>6} → {n.frecuencia}")

        paso = 2
        # 1b. Fusionar los dos nodos de menor frecuencia hasta quedar uno solo
        while len(heap) > 1:
            izq = heapq.heappop(heap)   # menor frecuencia
            der = heapq.heappop(heap)   # segunda menor

            padre = Nodo(None, izq.frecuencia + der.frecuencia)
            padre.izquierda = izq
            padre.derecha   = der

            print(f"\n=== PASO {paso}: Fusionar '{izq.simbolo}' ({izq.frecuencia}) "
                  f"+ '{der.simbolo}' ({der.frecuencia}) = nodo interno ({padre.frecuencia}) ===")
            paso += 1

            heapq.heappush(heap, padre)

        self.raiz = heap[0]
        print(f"\nÁrbol construido. Raíz con frecuencia total: {self.raiz.frecuencia}\n")

    # PASO 2 — Asignar códigos binarios recorriendo el árbol (izq=0, der=1)
    def _generar_codigos(self, nodo, codigo_actual=""):
        if nodo is None:
            return
        # Nodo hoja → tiene símbolo real
        if nodo.simbolo is not None:
            self.codigos[nodo.simbolo] = codigo_actual
            return
        self._generar_codigos(nodo.izquierda, codigo_actual + "0")
        self._generar_codigos(nodo.derecha,   codigo_actual + "1")

    def asignar_codigos(self):
        self._generar_codigos(self.raiz)
        print("=== PASO 2: Códigos Huffman asignados ===")
        for simbolo, codigo in sorted(self.codigos.items(), key=lambda x: len(x[1])):
            print(f"  {simbolo:>6} → {codigo}")

    # PASO 3 — Calcular bits sin y con compresión
    def calcular_bits(self, frecuencias: dict):
        total_simbolos = sum(frecuencias.values())
        num_simbolos   = len(frecuencias)

        # Sin compresión: cada símbolo necesita ⌈log2(n)⌉ bits fijos
        bits_fijos        = (num_simbolos - 1).bit_length()   # = ceil(log2(n))
        bits_sin_comprimir = total_simbolos * bits_fijos

        # Con Huffman: suma de (frecuencia × longitud_codigo)
        bits_con_huffman = sum(
            frecuencias[s] * len(self.codigos[s]) for s in frecuencias
        )

        ahorro = (1 - bits_con_huffman / bits_sin_comprimir) * 100

        print("\nPASO 3: Análisis de bits")
        print(f"  Total de símbolos emitidos : {total_simbolos}")
        print(f"  Símbolos distintos         : {num_simbolos}  → bits fijos necesarios: {bits_fijos}")
        print(f"\n  Bits SIN compresión        : {total_simbolos} × {bits_fijos} = {bits_sin_comprimir} bits")
        print(f"\n  Bits CON Huffman:")
        for s, freq in sorted(frecuencias.items(), key=lambda x: -x[1]):
            codigo = self.codigos[s]
            print(f"    {s:>6}: {freq:>3} × {len(codigo)} bits = {freq * len(codigo):>4} bits  [{codigo}]")
        print(f"  {'TOTAL':>6}:     = {bits_con_huffman} bits")

        print(f"\nPASO 4: Ahorro de espacio")
        print(f"  ({bits_sin_comprimir} - {bits_con_huffman}) / {bits_sin_comprimir} x 100")
        print(f"  ≈ {ahorro:.2f}% de espacio ahorrado")

        return bits_sin_comprimir, bits_con_huffman, ahorro


# ─── EJECUCIÓN ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    frecuencias = {
        "ERROR": 45,
        "INFO" : 120,
        "WARN" : 30,
        "DEBUG": 80,
        "TRACE": 15,
    }

    arbol = ArbolHuffman()
    arbol.construir(frecuencias)
    arbol.asignar_codigos()
    arbol.calcular_bits(frecuencias)