v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"

# Crear tabla vacía
dp = []

for i in range(len(v1)+1):
    fila = []
    for j in range(len(v2)+1):
        fila.append(0)
    dp.append(fila)

# Llenar la tabla
for i in range(1, len(v1)+1):
    for j in range(1, len(v2)+1):

        if v1[i-1] == v2[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])

i = len(v1)
j = len(v2)

resultado = ""

while i > 0 and j > 0:
    if v1[i-1] == v2[j-1]:
        resultado = v1[i-1] + resultado
        i -= 1
        j -= 1
    elif dp[i-1][j] > dp[i][j-1]:
        i -= 1
    else:
        j -= 1
print("Tabla Programacion Binaria:", dp)
print("Subsecuencia Común Más Larga, LCS:", resultado)
