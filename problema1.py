billetes = [50000, 20000, 10000, 5000, 1000, 500]

def retirar_dinero(cantidad):
    if cantidad <= 0:
        print("La cantidad debe ser mayor a cero.")
        return

    cajero = []

    for billete in billetes:
        while cantidad >= billete:
            cajero.append(billete)
            cantidad -= billete
            print(f"Retirando {billete}... Cantidad restante: {cantidad}")

    if cantidad > 0:
        print("No se puede retirar la cantidad solicitada.")
    else:
        print("Billetes retirados:", cajero)
        print("Total de billetes:", len(cajero))

retirar_dinero(87500)