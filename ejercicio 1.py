def clasificar_temperatura(temp):
    if temp < 0:
        return "Congelante"
    elif temp < 15:
        return "Frío"
    elif temp < 25:
        return "Templado"
    else:
        return "Caliente"


print(clasificar_temperatura(25))

