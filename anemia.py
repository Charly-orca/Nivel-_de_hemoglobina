def diagnosticar_anemia(edad, sexo, hemoglobina):
    # rango de referencia
    if 0 <= edad <= 1/12:  # 0 - 1 mes
        rango = (13, 26)
    elif 1/12 < edad <= 0.5:  
        rango = (10, 18)
    elif 0.5 < edad <= 6:  
        rango = (11, 15)
    elif 6 < edad <= 12:  
        rango = (11.5, 15)
    elif edad > 12:
        if sexo.lower() == "hombre":
            rango = (13, 17)
        elif sexo.lower() == "mujer":
            rango = (12, 16)
        else:
            return "Sexo no válido."
    else:
        return "Edad no válida."

    # Diagnóstico
    if hemoglobina < rango[0]:
        return "Resultado: POSITIVO (tiene anemia)"
    else:
        return "Resultado: NEGATIVO (no tiene anemia)"



print("=== Diagnóstico de Anemia ===")
edad = float(input("Ingrese la edad en años (ejemplo: 0.1 para 1 mes, 5 para 5 años): "))
sexo = input("Ingrese el sexo (Hombre/Mujer): ")
hemoglobina = float(input("Ingrese el nivel de hemoglobina (g/dl): "))

resultado = diagnosticar_anemia(edad, sexo, hemoglobina)
print(resultado)
