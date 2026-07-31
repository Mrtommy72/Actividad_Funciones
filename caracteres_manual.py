def reemplazar_manual(texto, viejo, nuevo):
    resultado = ""
    contador = 0
    for caracter in texto:
        if caracter == viejo:
            resultado += nuevo
            contador += 1
        else:
            resultado += caracter
    return resultado, contador

texto = input("Ingrese un texto: ")
viejo = input("Carácter a reemplazar: ")
nuevo = input("Carácter nuevo: ")

texto_mod1, num = reemplazar_manual(texto, viejo, nuevo)
texto_mod2 = texto.replace(viejo, nuevo)

print("Texto modificado:", texto_mod1)
print("Número de reemplazos:", num)
if texto_mod1 == texto_mod2:
    print("Correcto: ambos métodos coinciden")