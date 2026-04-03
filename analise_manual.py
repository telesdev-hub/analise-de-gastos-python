gastos = []

with open("gastos.csv", "r", encoding="utf-8") as arquivo:
    next(arquivo)

    for linha in arquivo:
        partes = linha.strip().split(",")
        categoria = partes[0]
        valor = float(partes[1])

        gastos.append((categoria, valor))

gastos_organizados = {}

for categoria, valor in gastos:
    if categoria not in gastos_organizados:
        gastos_organizados[categoria] = valor
    else:
        gastos_organizados[categoria] += valor

print("==== RELATÓRIO DE GASTOS ====")
for categoria, valor in sorted(gastos_organizados.items(), key=lambda x: x[1], reverse=True):
    print(f"{categoria}: R${valor:.2f}")