maos = 1
if maos > 0:
    print("Mão detectada")
else:
    print("Nenhuma mão")

distancia = 0.1
if distancia > 0.7:
    print("Mão aberta")
elif distancia > 0.3:
    print("Mão meio aberta")
else:
    print("Punho fechado")