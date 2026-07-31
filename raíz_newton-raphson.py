import math

def raiz_newton(n, tolerancia=1e-7):
    if n < 0:
        raise ValueError("No se puede calcular la raíz de un número negativo")
    if n == 0:
        return 0
    x = n
    while True:
        nueva = 0.5 * (x + n / x)
        if abs(nueva - x) < tolerancia:
            break
        x = nueva
    return nueva

try:
    num = float(input("Ingrese un número: "))
    resultado = raiz_newton(num)
    resultado_math = math.sqrt(num)
    print(f"Raíz calculada: {resultado}")
    print(f"Raíz con math.sqrt: {resultado_math}")
    if abs(resultado - resultado_math) < 1e-5:
        print("Resultados coinciden")
except ValueError as e:
    print("Error:", e)