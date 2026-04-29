#  Problema 3 — Knapsack 0/1  (Programación Dinámica)
#  Contexto: Proyecto de inversión en startups
#  Presupuesto: $10M

# --- Datos del problema ---
proyectos = [
    {"nombre": "HealthTech", "roi": 7, "costo": 3},
    {"nombre": "AI Startup",  "roi": 9, "costo": 5},
    {"nombre": "GreenTech",  "roi": 4, "costo": 2},
    {"nombre": "Fintech",    "roi": 6, "costo": 4},
]

presupuesto = 10   # equivale a W (capacidad de la mochila)
n = len(proyectos)

#  1. Construir la tabla dp  (recurrencia del slide)
#
#  si costo[i] > w:
#      dp[i][w] = dp[i-1][w]
#  si no:
#      dp[i][w] = max(dp[i-1][w],  roi[i] + dp[i-1][w - costo[i]])

# Tabla (n+1) filas × (presupuesto+1) columnas, inicializada en 0
dp = [[0] * (presupuesto + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    roi_i   = proyectos[i - 1]["roi"]
    costo_i = proyectos[i - 1]["costo"]
    for w in range(presupuesto + 1):
        if costo_i > w:                          # no cabe → heredar fila anterior
            dp[i][w] = dp[i - 1][w]
        else:                                    # elegir el máximo
            dp[i][w] = max(
                dp[i - 1][w],                    # no incluir proyecto i
                roi_i + dp[i - 1][w - costo_i]  # incluir proyecto i
            )

#  2. Imprimir la tabla dp completa
print("=" * 60)
print("  TABLA DP  (filas = proyectos, columnas = presupuesto $0-$10M)")
print("=" * 60)

# Encabezado
encabezado = f"{'Item':>12}" + "".join(f"  {w:>2}" for w in range(presupuesto + 1))
print(encabezado)
print("-" * len(encabezado))

# Fila 0 (base)
fila0 = f"{'(base)':>12}" + "".join(f"  {dp[0][w]:>2}" for w in range(presupuesto + 1))
print(fila0)

# Filas de cada proyecto
for i in range(1, n + 1):
    nombre = proyectos[i - 1]["nombre"]
    fila   = f"{nombre:>12}" + "".join(f"  {dp[i][w]:>2}" for w in range(presupuesto + 1))
    print(fila)

print("-" * len(encabezado))
print(f"\n  ROI ÓPTIMO: ${dp[n][presupuesto]}M  con presupuesto de ${presupuesto}M")

#  3. Backtracking — reconstruir qué proyectos se eligieron
print("\n" + "=" * 60)
print("  BACKTRACKING — cartera de inversión óptima")
print("=" * 60)

elegidos = []
w = presupuesto

for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:   # el valor cambió → este proyecto fue incluido
        elegidos.append(proyectos[i - 1])
        w -= proyectos[i - 1]["costo"]

elegidos.reverse()   # orden original

print("\n  Proyectos seleccionados:")
total_roi   = 0
total_costo = 0
for p in elegidos:
    print(f"    ✔  {p['nombre']:12}  ROI: ${p['roi']}M   Costo: ${p['costo']}M")
    total_roi   += p["roi"]
    total_costo += p["costo"]

print(f"\n  Costo total invertido : ${total_costo}M  (presupuesto: ${presupuesto}M)")
print(f"  ROI total esperado    : ${total_roi}M")
print("=" * 60)