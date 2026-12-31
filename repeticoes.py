dedos = ["polegar", "indicador", "médio", "anelar", "mindinho"]
for dedo in dedos:
    print(dedo)

distancias = [0.9, 0.5, 0.1]
for distancia in distancias:
    if distancia > 0.7:
        print("Mão aberta")
    elif distancia > 0.3:
        print("Mão meio aberta")
    else:
        print("Punho fechado")